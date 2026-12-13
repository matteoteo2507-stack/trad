// OroLivelliStopRunNT - 06/12/2026
// Strategia "V2" del socio (rifiuto di uno stop run vicino a un livello di liquidita'), provata sull'oro:
// tick NinjaTrader nov 2025 - nov 2026, 56 trade, +0,40R, PF 1,98, entrambe le meta' positive, scorrelata da GROSSI/FADE/SPINTA (corr -0,06).
// FASE DI PROVA: usarla sul conto Sim101 (conto virtuale 25.000) finche' non ha almeno 30 trade dal vivo.
// Grafico: GC 1 minuto con TICK REPLAY acceso. Ordini su MGC (Contratto per gli ordini).
// Regole (identiche al test D:\motore_profitto\fonti\soci_0312\tre_strategie.py):
//  - stop run: scambi consecutivi dello stesso lato (bid/ask, altrimenti regola del tick) entro 1000 ms, prezzo che non torna indietro,
//    >= 4 tick, >= 20 scambi, >= 60 contratti, che rompe il massimo/minimo delle 20 candele precedenti;
//    RIFIUTO = entro 60 s il prezzo torna oltre il punto di partenza della raffica.
//  - livelli (RTH oro 08:20-13:30 New York): massimo/minimo di ieri, massimo/minimo della notte (18:00 -> 08:20), VAH/VAL di ieri (70%),
//    massimo/minimo dell'initial balance (prima ora) dopo le 09:20.
//  - LONG: rifiuto rialzista nella candela appena chiusa e minimo delle ultime 5 candele entro 1 ATR14 (1 min) da un livello basso
//    (min ieri, min notte, VAL ieri, min IB). SHORT simmetrico. Solo eventi nuovi (la candela prima non aveva lo stesso segnale).
//  - candele chiuse tra 08:35 e 13:00 NY; entrata a mercato; stop 2 ATR; target 1,5R; uscita a 13:28 NY; una posizione alla volta.
#region Using declarations
using System;
using System.Collections.Generic;
using System.ComponentModel;
using System.ComponentModel.DataAnnotations;
using System.Globalization;
using System.IO;
using System.Windows.Media;
using System.Xml.Serialization;
using NinjaTrader.Cbi;
using NinjaTrader.Data;
using NinjaTrader.Gui;
using NinjaTrader.NinjaScript;
using NinjaTrader.NinjaScript.DrawingTools;
#endregion

namespace NinjaTrader.NinjaScript.Strategies
{
	public class OroLivelliStopRunNT : Strategy
	{
		private class Trade
		{
			public string nome; public int lato, chiesti, qty, entrati; public double stop, target, sommaEnt, pnl;
			public bool finito, chiudi, contato; public Order ent, st, tg, ex; public DateTime fineNy;
		}
		private const int IDX = 1;
		private TimeZoneInfo ny, ate;
		private readonly List<Trade> trades = new List<Trade>();
		private int conta;
		// nastro
		private double bid, ask, pPrev; private int latoPrev = 1;
		// stop run
		private int runSide, runTrades; private long runVol; private double runStart, runLast; private DateTime runTime; private bool runFlagged;
		private int watchSide; private double watchStart; private DateTime watchUntil;
		private int segnaleBarra, segnalePrec;            // +2 rifiuto rialzista, -2 ribassista nella candela in corso / precedente
		// livelli
		private DateTime giornoNy = DateTime.MinValue;
		private double rthH, rthL, onH, onL, ibH, ibL;      // di oggi (in costruzione)
		private double pdh = double.NaN, pdl = double.NaN, onhOggi = double.NaN, onlOggi = double.NaN, vah = double.NaN, val = double.NaN;
		private Dictionary<long, double> profilo = new Dictionary<long, double>();
		private bool ibFatto;
		// conto
		private double virtBase = -1; private DateTime gsGiorno = DateTime.MinValue; private double gsRif; private bool gsFermo;

		protected override void OnStateChange()
		{
			if (State == State.SetDefaults)
			{
				Name = "OroLivelliStopRunNT";
				Description = "V2 del socio sull'oro: rifiuto di uno stop run vicino a un livello (ieri, notte, value area, IB). Calcola su GC 1 min con Tick Replay, opera su MGC. IN PROVA: usare su Sim101.";
				Calculate = Calculate.OnEachTick;
				IsUnmanaged = true;
				IsExitOnSessionCloseStrategy = false;
				BarsRequiredToTrade = 0;
				StartBehavior = StartBehavior.ImmediatelySubmit;
				ContrattoOrdini = "MGC 02-27";
				Rischio = 0.5; MaxMicro = 5; StopGiornoDollari = 400; ContoVirtuale = 25000; UsaCuscinetto = false;
				Tolleranza = 1.0; StopAtr = 2.0; TargetR = 1.5;
				FinestraMs = 1000; TickMinimi = 4; ScambiMinimi = 20; VolumeMinimo = 60; CandeleEstremi = 20; SecondiRecupero = 60;
			}
			else if (State == State.Configure) AddDataSeries(ContrattoOrdini.Trim(), BarsPeriodType.Minute, 1);
			else if (State == State.DataLoaded)
			{
				ny = TimeZoneInfo.FindSystemTimeZoneById("Eastern Standard Time");
				ate = TimeZoneInfo.FindSystemTimeZoneById("GTB Standard Time");
			}
			else if (State == State.Realtime)
			{
				virtBase = Reale();
				Print(string.Format(CultureInfo.InvariantCulture, "OroLivelliStopRunNT avviato su {0}: rischio {1}% (conto virtuale {2}, vero {3:0.00}), stop {4} ATR, target {5}R, tolleranza {6} ATR",
					Account != null ? Account.Name : "?", Rischio, ContoVirtuale, virtBase, StopAtr, TargetR, Tolleranza));
				Print(string.Format(CultureInfo.InvariantCulture, "OroLivelliStopRunNT livelli: ieri {0}/{1}, notte {2}/{3}, VA ieri {4}/{5}", pdh, pdl, onhOggi, onlOggi, vah, val));
				if (Account != null && !Account.Name.StartsWith("Sim")) Print("OroLivelliStopRunNT ATTENZIONE: non sei su un conto Sim. La strategia e' in prova.");
			}
		}

		private DateTime ANy(DateTime locale) { return TimeZoneInfo.ConvertTime(locale, TimeZoneInfo.Local, ny); }
		private static string Hm(DateTime t) { return t.ToString("HH:mm", CultureInfo.InvariantCulture); }

		// ------------------------------------------------------------------ nastro + stop run + profilo (tick)
		protected override void OnMarketData(MarketDataEventArgs e)
		{
			if (e.Instrument.FullName != Instrument.FullName) return;
			if (e.MarketDataType == MarketDataType.Bid) { bid = e.Price; return; }
			if (e.MarketDataType == MarketDataType.Ask) { ask = e.Price; return; }
			if (e.MarketDataType != MarketDataType.Last) return;
			double b = e.Bid > 0 ? e.Bid : bid, a = e.Ask > 0 ? e.Ask : ask, p = e.Price;
			bool ok = a > b && b > 0; int s;
			if (ok && p >= a) s = 1; else if (ok && p <= b) s = -1; else if (pPrev > 0 && p > pPrev) s = 1; else if (pPrev > 0 && p < pPrev) s = -1; else s = latoPrev;
			latoPrev = s; pPrev = p;
			// profilo RTH di oggi (per VAH/VAL di domani)
			DateTime tn = ANy(e.Time); string hm = Hm(tn);
			if (string.CompareOrdinal(hm, "08:20") >= 0 && string.CompareOrdinal(hm, "13:30") < 0)
			{
				long k = (long)Math.Round(p / TickSize); double v; profilo.TryGetValue(k, out v); profilo[k] = v + e.Volume;
			}
			StopRun(e.Time, p, s, e.Volume);
		}

		private void StopRun(DateTime t, double p, int s, long vol)
		{
			bool cont = runSide != 0 && s == runSide && (t - runTime).TotalMilliseconds <= FinestraMs && (runSide > 0 ? p >= runLast : p <= runLast);
			if (!cont) { runSide = s; runStart = p; runTime = t; runTrades = 0; runVol = 0; runFlagged = false; }
			runTrades++; runVol += vol; runLast = p;
			double moved = Math.Abs(runLast - runStart) / TickSize;
			if (!runFlagged && moved >= TickMinimi - 1e-9 && runTrades >= ScambiMinimi && runVol >= VolumeMinimo && CurrentBars[0] > CandeleEstremi)
			{
				double ext = runSide > 0 ? double.MinValue : double.MaxValue;
				for (int i = 1; i <= CandeleEstremi; i++) ext = runSide > 0 ? Math.Max(ext, Highs[0][i]) : Math.Min(ext, Lows[0][i]);
				bool ok = runSide > 0 ? runLast > ext && runStart <= ext + TickSize : runLast < ext && runStart >= ext - TickSize;
				if (ok) { runFlagged = true; watchSide = runSide; watchStart = runStart; watchUntil = t.AddSeconds(SecondiRecupero); }
			}
			if (watchSide != 0)
			{
				if (t > watchUntil) watchSide = 0;
				else if (watchSide > 0 ? p < watchStart : p > watchStart) { segnaleBarra = watchSide > 0 ? -2 : 2; watchSide = 0; }
			}
		}

		// ------------------------------------------------------------------ candele
		protected override void OnBarUpdate()
		{
			if (BarsInProgress == IDX)
			{
				if (State == State.Realtime) { UsciteATempo(); if (UsaCuscinetto) NinjaTrader.NinjaScript.AddOns.CuscinettoMP.Aggiorna(Account); }
				return;
			}
			if (CurrentBars[0] == 0 && !Bars.IsTickReplay)
				Draw.TextFixed(this, "lsAvviso", "OroLivelliStopRunNT: accendi Tick Replay sul grafico GC 1 minuto", TextPosition.TopLeft);
			if (!IsFirstTickOfBar || CurrentBars[0] < 30) return;
			// la candela appena chiusa e' [1]; il segnale accumulato appartiene a lei
			int sig = segnaleBarra; segnaleBarra = 0;
			BarraChiusa(sig);
			segnalePrec = sig;
		}

		private void BarraChiusa(int sig)
		{
			DateTime fine = ANy(Times[0][1]); string hm = Hm(fine); DateTime g = fine.Date;
			double h = Highs[0][1], l = Lows[0][1];
			// --- livelli: nuova giornata RTH alle 08:21 (prima candela chiusa dopo l'apertura)
			if (g != giornoNy && string.CompareOrdinal(hm, "08:21") >= 0)
			{
				if (giornoNy != DateTime.MinValue && rthH > 0) { pdh = rthH; pdl = rthL; CalcolaVA(); }
				onhOggi = onH > 0 ? onH : double.NaN; onlOggi = onL > 0 ? onL : double.NaN;
				giornoNy = g; rthH = 0; rthL = double.MaxValue; ibH = 0; ibL = double.MaxValue; ibFatto = false; onH = 0; onL = double.MaxValue;
			}
			bool rth = string.CompareOrdinal(hm, "08:21") >= 0 && string.CompareOrdinal(hm, "13:30") <= 0;
			if (rth) { rthH = Math.Max(rthH, h); rthL = Math.Min(rthL, l); }
			if (rth && string.CompareOrdinal(hm, "09:20") <= 0) { ibH = Math.Max(ibH, h); ibL = Math.Min(ibL, l); }
			if (string.CompareOrdinal(hm, "09:20") > 0) ibFatto = ibH > 0;
			if (string.CompareOrdinal(hm, "18:01") >= 0 || string.CompareOrdinal(hm, "08:20") <= 0) { onH = Math.Max(onH, h); onL = Math.Min(onL, l); }
			// --- segnale
			if (sig == 0 || sig == segnalePrec) return;
			if (string.CompareOrdinal(hm, "08:35") < 0 || string.CompareOrdinal(hm, "13:00") >= 0) return;
			double atr = 0; for (int i = 1; i <= 14; i++) atr += Math.Max(Highs[0][i] - Lows[0][i], Math.Max(Math.Abs(Highs[0][i] - Closes[0][i + 1]), Math.Abs(Lows[0][i] - Closes[0][i + 1]))); atr /= 14;
			if (atr <= 0) return;
			double m5 = double.MaxValue, M5 = double.MinValue;
			for (int i = 1; i <= 5; i++) { m5 = Math.Min(m5, Lows[0][i]); M5 = Math.Max(M5, Highs[0][i]); }
			int dir = 0; string liv = "";
			if (sig > 0)
			{
				double[] lv = { pdl, onlOggi, val, ibFatto ? ibL : double.NaN }; string[] nm = { "min ieri", "min notte", "VAL ieri", "min IB" };
				for (int k = 0; k < lv.Length; k++) if (!double.IsNaN(lv[k]) && Math.Abs(m5 - lv[k]) <= Tolleranza * atr) { dir = 1; liv = nm[k] + " " + lv[k].ToString(CultureInfo.InvariantCulture); break; }
			}
			else
			{
				double[] lv = { pdh, onhOggi, vah, ibFatto ? ibH : double.NaN }; string[] nm = { "max ieri", "max notte", "VAH ieri", "max IB" };
				for (int k = 0; k < lv.Length; k++) if (!double.IsNaN(lv[k]) && Math.Abs(M5 - lv[k]) <= Tolleranza * atr) { dir = -1; liv = nm[k] + " " + lv[k].ToString(CultureInfo.InvariantCulture); break; }
			}
			if (dir == 0) return;
			Brush col = dir > 0 ? Brushes.LimeGreen : Brushes.OrangeRed;
			if (dir > 0) Draw.TriangleUp(this, "ls" + CurrentBar, false, 1, Lows[0][1] - 3 * TickSize, col); else Draw.TriangleDown(this, "ls" + CurrentBar, false, 1, Highs[0][1] + 3 * TickSize, col);
			if (State != State.Realtime) return;
			Apri(dir, atr, g.Add(new TimeSpan(13, 28, 0)), liv);
		}

		private void CalcolaVA()
		{
			if (profilo.Count == 0) { vah = val = double.NaN; return; }
			List<long> ks = new List<long>(profilo.Keys); ks.Sort();
			double[] v = new double[ks.Count]; double tot = 0; int im = 0;
			for (int i = 0; i < ks.Count; i++) { v[i] = profilo[ks[i]]; tot += v[i]; if (v[i] > v[im]) im = i; }
			int a = im, b = im; double s = v[im];
			while (s < 0.7 * tot && (a > 0 || b < v.Length - 1))
			{
				double su = b + 1 < v.Length ? v[b + 1] + (b + 2 < v.Length ? v[b + 2] : 0) : -1;
				double gi = a > 0 ? v[a - 1] + (a - 2 >= 0 ? v[a - 2] : 0) : -1;
				if (su >= gi) { b = Math.Min(v.Length - 1, b + 1); s += v[b]; } else { a = Math.Max(0, a - 1); s += v[a]; }
			}
			vah = ks[b] * TickSize; val = ks[a] * TickSize; profilo = new Dictionary<long, double>();
		}

		// ------------------------------------------------------------------ conto e ordini
		private double Reale()
		{
			if (Account == null) return 0;
			double nl = Account.Get(AccountItem.NetLiquidation, Currency.UsDollar);
			return nl > 0 ? nl : Account.Get(AccountItem.CashValue, Currency.UsDollar);
		}
		private double Equity() { double r = Reale(); return ContoVirtuale > 0 && virtBase > 0 ? ContoVirtuale + (r - virtBase) : r; }
		private bool Guardiano()
		{
			if (State != State.Realtime) return false;
			DateTime g = TimeZoneInfo.ConvertTimeFromUtc(DateTime.UtcNow, ate).Date; double eq = Equity();
			if (g != gsGiorno) { gsGiorno = g; gsRif = eq; gsFermo = false; }
			if (gsFermo) return false;
			if (StopGiornoDollari > 0 && eq <= gsRif - StopGiornoDollari)
			{
				gsFermo = true; foreach (Trade t in trades) if (!t.finito) Chiudi(t);
				Pr(string.Format("OroLivelliStopRunNT GUARDIANO: perdita del giorno oltre {0} $: chiuso, fermo fino a domani", StopGiornoDollari)); return false;
			}
			return true;
		}
		private bool Occupato() { foreach (Trade t in trades) if (!t.finito) return true; return false; }

		private void Apri(int dir, double atr, DateTime fineNy, string liv)
		{
			if (!Guardiano()) return;
			if (Occupato()) { Print("OroLivelliStopRunNT: segnale " + (dir > 0 ? "LONG" : "SHORT") + " ma una posizione e' gia' aperta, salto"); return; }
			MasterInstrument mi = Instruments[IDX].MasterInstrument;
			double px = dir > 0 ? GetCurrentAsk(IDX) : GetCurrentBid(IDX); if (px <= 0) px = Closes[IDX][0];
			double stop = mi.RoundToTickSize(px - dir * StopAtr * atr), rk = (px - stop) * dir;
			if (rk <= 2 * mi.TickSize) return;
			double rp = Rischio; string nota = "";
			if (UsaCuscinetto) { string ic; rp *= NinjaTrader.NinjaScript.AddOns.CuscinettoMP.Moltiplicatore(Account, out ic); nota = ", " + ic; }
			double grezzo = rp / 100.0 * Equity() / (rk * mi.PointValue);
			int q = (int)Math.Floor(grezzo + 1e-9); if (q < 1) q = grezzo >= 0.5 ? 1 : 0; q = Math.Min(q, MaxMicro);
			if (q < 1) { Print(string.Format(CultureInfo.InvariantCulture, "OroLivelliStopRunNT: rischio {0:0.0} punti troppo grande per 1 contratto, salto", rk)); return; }
			Trade t = new Trade(); conta++;
			t.nome = "LS" + conta; t.lato = dir; t.chiesti = q; t.stop = stop; t.target = mi.RoundToTickSize(px + dir * TargetR * rk); t.fineNy = fineNy;
			trades.Add(t);
			t.ent = SubmitOrderUnmanaged(IDX, dir > 0 ? OrderAction.Buy : OrderAction.SellShort, OrderType.Market, q, 0, 0, "", t.nome);
			string riga = string.Format(CultureInfo.InvariantCulture, "{0:yyyy-MM-dd HH:mm:ss};{1};{2};{3};{4};{5};{6};{7}{8}", Time[0], Instruments[IDX].FullName, dir > 0 ? "LONG" : "SHORT", px, stop, t.target, q, liv, nota);
			Pr("OroLivelliStopRunNT ORDINE " + riga);
			try
			{
				string f = Path.Combine(NinjaTrader.Core.Globals.UserDataDir, "segnali_livelli_stoprun.csv");
				if (!File.Exists(f)) File.WriteAllText(f, "ora;strumento;lato;entrata;stop;target;contratti;livello" + Environment.NewLine);
				File.AppendAllText(f, riga + Environment.NewLine);
			}
			catch (Exception ex) { Print("OroLivelliStopRunNT: errore scrittura " + ex.Message); }
		}
		private void Evento(string s)
		{
			if (State != State.Realtime) return;
			try { File.AppendAllText(Path.Combine(NinjaTrader.Core.Globals.UserDataDir, "eventi_bot.txt"), DateTime.Now.ToString("yyyy-MM-dd HH:mm:ss") + "|" + Name + "|" + s + Environment.NewLine); } catch { }
		}
		private void Pr(string s) { Print(s); Evento(s); }
		private void UsciteATempo()
		{
			DateTime adesso = TimeZoneInfo.ConvertTimeFromUtc(DateTime.UtcNow, ny); Guardiano();
			foreach (Trade t in trades) if (!t.finito && !t.chiudi && adesso >= t.fineNy) { Pr("OroLivelliStopRunNT " + t.nome + ": fine tempo, esco"); Chiudi(t); }
		}
		private static bool Attivo(Order o) { return o != null && o.OrderState != OrderState.Filled && o.OrderState != OrderState.Cancelled && o.OrderState != OrderState.Rejected && o.OrderState != OrderState.Unknown; }
		private void Chiudi(Trade t)
		{
			if (t.finito || t.chiudi) return; t.chiudi = true;
			if (Attivo(t.ent) && t.ent.OrderState != OrderState.Filled) CancelOrder(t.ent);
			if (Attivo(t.st)) { CancelOrder(t.st); if (Attivo(t.tg)) CancelOrder(t.tg); return; }
			Esci(t);
		}
		private void Esci(Trade t)
		{
			if (t.qty <= 0) { if (!Attivo(t.ent)) t.finito = true; return; }
			if (Attivo(t.ex)) return;
			t.ex = SubmitOrderUnmanaged(IDX, t.lato > 0 ? OrderAction.Sell : OrderAction.BuyToCover, OrderType.Market, t.qty, 0, 0, "", t.nome + "_X");
		}
		private Trade Trova(string n) { foreach (Trade t in trades) if (n == t.nome || n == t.nome + "_S" || n == t.nome + "_T" || n == t.nome + "_X") return t; return null; }

		protected override void OnOrderUpdate(Order order, double limitPrice, double stopPrice, int quantity, int filled, double averageFillPrice, OrderState orderState, DateTime time, ErrorCode error, string comment)
		{
			Trade t = Trova(order.Name); if (t == null) return;
			if (order.Name == t.nome) t.ent = order; else if (order.Name == t.nome + "_S") t.st = order; else if (order.Name == t.nome + "_T") t.tg = order; else t.ex = order;
			if (orderState == OrderState.Rejected) Pr(string.Format("OroLivelliStopRunNT: ordine {0} RIFIUTATO ({1} {2})", order.Name, error, comment));
			if (order == t.st && (orderState == OrderState.Cancelled || orderState == OrderState.Rejected) && t.qty > 0)
			{ if (orderState == OrderState.Rejected) t.chiudi = true; if (t.chiudi) { if (Attivo(t.tg)) CancelOrder(t.tg); Esci(t); } }
			if (order == t.ent && (orderState == OrderState.Cancelled || orderState == OrderState.Rejected) && t.qty == 0) t.finito = true;
		}

		protected override void OnExecutionUpdate(Execution execution, string executionId, double price, int quantity, MarketPosition marketPosition, string orderId, DateTime time)
		{
			Order o = execution.Order; if (o == null) return;
			Trade t = Trova(o.Name); if (t == null) return;
			if (o.Name == t.nome)
			{
				t.qty += quantity; t.entrati += quantity; t.sommaEnt += price * quantity;
				if (t.chiudi) { Esci(t); return; }
				if ((t.lato > 0 && price <= t.stop) || (t.lato < 0 && price >= t.stop)) { t.chiudi = true; Esci(t); return; }
				string oco = "OCO_" + t.nome + "_" + t.qty;
				if (Attivo(t.st)) { ChangeOrder(t.st, t.qty, 0, t.stop); if (Attivo(t.tg)) ChangeOrder(t.tg, t.qty, t.target, 0); return; }
				t.st = SubmitOrderUnmanaged(IDX, t.lato > 0 ? OrderAction.Sell : OrderAction.BuyToCover, OrderType.StopMarket, t.qty, 0, t.stop, oco, t.nome + "_S");
				t.tg = SubmitOrderUnmanaged(IDX, t.lato > 0 ? OrderAction.Sell : OrderAction.BuyToCover, OrderType.Limit, t.qty, t.target, 0, oco, t.nome + "_T");
				Pr(string.Format(CultureInfo.InvariantCulture, "OroLivelliStopRunNT {0}: entrato {1} a {2}, stop {3}, target {4}", t.nome, t.qty, price, t.stop, t.target));
			}
			else
			{
				t.qty -= quantity; if (t.entrati > 0) t.pnl += (price - t.sommaEnt / t.entrati) * t.lato * quantity;
				if (t.qty <= 0)
				{
					t.qty = 0; t.finito = true;
					if (Attivo(t.st)) CancelOrder(t.st); if (Attivo(t.tg)) CancelOrder(t.tg); if (Attivo(t.ex)) CancelOrder(t.ex);
					Pr(string.Format(CultureInfo.InvariantCulture, "OroLivelliStopRunNT {0}: chiuso a {1} ({2}), risultato {3:0.00} punti x contratti", t.nome, price, o.Name.EndsWith("_T") ? "target" : o.Name.EndsWith("_S") ? "stop" : "uscita", t.pnl));
				}
			}
		}

		#region Properties
		[NinjaScriptProperty][Display(Name = "Contratto per gli ordini", Description = "MGC della stessa scadenza del grafico GC", Order = 0, GroupName = "1 Ordini")]
		public string ContrattoOrdini { get; set; }
		[NinjaScriptProperty][Range(0.01, 5)][Display(Name = "Rischio % a trade", Order = 1, GroupName = "1 Ordini")]
		public double Rischio { get; set; }
		[NinjaScriptProperty][Range(1, 50)][Display(Name = "Massimo contratti", Order = 2, GroupName = "1 Ordini")]
		public int MaxMicro { get; set; }
		[NinjaScriptProperty][Range(0, 100000)][Display(Name = "Stop giorno $ (0 = spento)", Order = 3, GroupName = "1 Ordini")]
		public double StopGiornoDollari { get; set; }
		[NinjaScriptProperty][Range(0, 10000000)][Display(Name = "Conto virtuale $ (0 = conto vero)", Description = "Su Sim101: 25000 per lavorare come sul Rapid Daily 25k", Order = 4, GroupName = "1 Ordini")]
		public double ContoVirtuale { get; set; }
		[NinjaScriptProperty][Display(Name = "Usa cuscinetto FundedNext", Description = "Solo sul conto FundedNext vero; su Sim101 lasciare spento", Order = 5, GroupName = "1 Ordini")]
		public bool UsaCuscinetto { get; set; }
		[NinjaScriptProperty][Range(0.1, 10)][Display(Name = "Tolleranza dal livello (ATR)", Order = 0, GroupName = "2 Regole")]
		public double Tolleranza { get; set; }
		[NinjaScriptProperty][Range(0.5, 10)][Display(Name = "Stop (ATR 1 min)", Order = 1, GroupName = "2 Regole")]
		public double StopAtr { get; set; }
		[NinjaScriptProperty][Range(0.5, 10)][Display(Name = "Target (R)", Order = 2, GroupName = "2 Regole")]
		public double TargetR { get; set; }
		[NinjaScriptProperty][Range(50, 60000)][Display(Name = "Stop run: finestra ms", Order = 0, GroupName = "3 Stop run")]
		public int FinestraMs { get; set; }
		[NinjaScriptProperty][Range(1, 200)][Display(Name = "Stop run: tick minimi", Order = 1, GroupName = "3 Stop run")]
		public int TickMinimi { get; set; }
		[NinjaScriptProperty][Range(1, 10000)][Display(Name = "Stop run: scambi minimi", Order = 2, GroupName = "3 Stop run")]
		public int ScambiMinimi { get; set; }
		[NinjaScriptProperty][Range(1, 100000)][Display(Name = "Stop run: volume minimo", Order = 3, GroupName = "3 Stop run")]
		public int VolumeMinimo { get; set; }
		[NinjaScriptProperty][Range(1, 500)][Display(Name = "Stop run: candele per massimo/minimo", Order = 4, GroupName = "3 Stop run")]
		public int CandeleEstremi { get; set; }
		[NinjaScriptProperty][Range(1, 3600)][Display(Name = "Stop run: secondi per il recupero", Order = 5, GroupName = "3 Stop run")]
		public int SecondiRecupero { get; set; }
		#endregion
	}
}
