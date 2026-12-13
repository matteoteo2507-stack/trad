// 06/12/2026: aggiunta durata massima 30 minuti (richiesta utente: operazioni veloci), contratto MNQ 03-27. Test 1 anno: 145 trade, +0,14R netti MNQ, 61% vinti, meta' +0,14/+0,15.
// NqGrossiNT - Motore Profitto (19/11/2026). Scalp Nasdaq sugli SCAMBI GROSSI (trovato dalla fabbrica multi-mercato, 736 mln di varianti).
// PRIMA FASE: SOLO SUL CONTO SIMULATO Sim101, per misurare lo slittamento vero. NON usarla sul conto FundedNext finche' i soci non decidono.
// Da mettere su NQ (Nasdaq grande) 3 MINUTI, Tick Replay ACCESO, almeno 15 giorni caricati. Gli ordini vanno su MNQ (micro).
// Regole (come il test nq_grossi.py: 139 trade/anno, +0,20R, scelta +0,19 / giudizio +0,20, durata mediana 5 minuti):
//  - per ogni candela 3m: scambi grossi netti = volume comprato a mercato - venduto a mercato, contando solo gli scambi >= SogliaContratti (15)
//  - z = scambi grossi netti / deviazione delle ultime Finestra (1000) candele 3m della sessione 09:30-16:00 NY (solo passato)
//  - candela che inizia tra 09:30 e 12:00 NY (15:30-18:00 IT) con |z| >= SogliaZ (4) -> entra a mercato nel verso dello z
//  - stop = 1,5 x (entrata - estremo opposto della candela - 1 tick); target 1R; se non tocca nulla esce alle 16:00 NY (22:00 IT)
//  - un trade alla volta; pausa PausaMinuti (30) tra due entrate
// Rischio: Rischio% dell'equity (o del ContoVirtuale) per trade, contratti MNQ interi (sotto 1: 1 se almeno 0,5, altrimenti salta). Tetto MaxMicro.
// Guardiano: perdita del giorno oltre StopGiornoDollari -> chiude e si ferma fino a domani.
// Registro: Documenti\NinjaTrader 8\segnali_nq.csv con prezzo di riferimento (chiusura candela), prezzo eseguito, SLITTAMENTO in punti, uscita e risultato.
#region Using declarations
using System;
using System.Collections.Generic;
using System.ComponentModel;
using System.ComponentModel.DataAnnotations;
using System.Globalization;
using System.IO;
using System.Windows.Media;
using NinjaTrader.Cbi;
using NinjaTrader.Data;
using NinjaTrader.Gui;
using NinjaTrader.Gui.Chart;
using NinjaTrader.NinjaScript.DrawingTools;
#endregion

namespace NinjaTrader.NinjaScript.Strategies
{
	public class NqGrossiNT : Strategy
	{
		private class Trade
		{
			public string nome; public int lato, qty, chiesti, entrati; public double stop, target, rischio, rif, sommaEnt, pnl, z; public DateTime fineNy, segnale;
			public Order ent, st, tg, ex; public bool chiudi, finito, scritto; public string uscita = "";
		}
		private double ultimoAsk, ultimoBid, ultimoPrezzo, volPrecedente;
		private int ultimoLato = 1, conta;
		private double gbuy, gsell;
		private readonly List<double> storia = new List<double>();
		private DateTime ultimaEntrata = DateTime.MinValue;
		private TimeZoneInfo ny, ate;
		private readonly List<Trade> trades = new List<Trade>();
		private const int IDX = 1;
		private double virtBase = -1;
		private DateTime gsGiorno = DateTime.MinValue; private double gsRif; private bool gsFermo;

		protected override void OnStateChange()
		{
			if (State == State.SetDefaults)
			{
				Name = "NqGrossiNT";
				Description = "Scalp Nasdaq sugli scambi grossi: calcola su NQ 3 minuti con Tick Replay, opera su MNQ. Prima fase solo su Sim101.";
				Calculate = Calculate.OnEachTick;
				IsUnmanaged = true;
				IsExitOnSessionCloseStrategy = false;
				BarsRequiredToTrade = 0;
				StartBehavior = StartBehavior.ImmediatelySubmit;
				ContrattoOrdini = "MNQ 03-27"; MaxMinuti = 30;
				Rischio = 0.75; MaxMicro = 10; StopGiornoDollari = 300; ContoVirtuale = 25000;
				SogliaContratti = 15; SogliaZ = 4.0; Finestra = 1000; PausaMinuti = 30; MoltiplicaStop = 1.5; TargetR = 1.0;
				InizioNy = 930; FineSegnaliNy = 1200;
			}
			else if (State == State.Configure)
				AddDataSeries(ContrattoOrdini.Trim(), BarsPeriodType.Minute, 1);
			else if (State == State.DataLoaded)
			{
				ny = TimeZoneInfo.FindSystemTimeZoneById("Eastern Standard Time");
				ate = TimeZoneInfo.FindSystemTimeZoneById("GTB Standard Time");
			}
			else if (State == State.Realtime)
			{
				virtBase = Reale();
				Print(string.Format(CultureInfo.InvariantCulture, "NqGrossiNT avviato su conto {0}: rischio {1}% a trade, max {2} micro, stop giorno {3} $, conto virtuale {4} (vero {5:0.00}), storia {6} candele (servono almeno {7})",
					Account != null ? Account.Name : "?", Rischio, MaxMicro, StopGiornoDollari, ContoVirtuale, virtBase, storia.Count, Finestra / 3));
				if (Account != null && !Account.Name.StartsWith("Sim"))
					Print("NqGrossiNT ATTENZIONE: non sei su un conto Sim. La prima fase e' SOLO su Sim101.");
				if (BarsPeriod.BarsPeriodType != BarsPeriodType.Minute || BarsPeriod.Value != 3)
					Print("NqGrossiNT ATTENZIONE: il grafico deve essere NQ a 3 MINUTI.");
			}
		}

		// ------------------------------------------------------------------ conto
		private double Reale()
		{
			if (Account == null) return 0;
			double nl = Account.Get(AccountItem.NetLiquidation, Currency.UsDollar);
			return nl > 0 ? nl : Account.Get(AccountItem.CashValue, Currency.UsDollar);
		}
		private double Equity()
		{
			double r = Reale();
			return (ContoVirtuale > 0 && virtBase > 0) ? ContoVirtuale + (r - virtBase) : r;
		}
		private bool Guardiano()
		{
			if (State != State.Realtime) return false;
			DateTime g = TimeZoneInfo.ConvertTimeFromUtc(DateTime.UtcNow, ate).Date;
			double eq = Equity();
			if (g != gsGiorno) { gsGiorno = g; gsRif = eq; gsFermo = false; }
			if (gsFermo) return false;
			if (StopGiornoDollari > 0 && eq <= gsRif - StopGiornoDollari)
			{
				gsFermo = true;
				foreach (Trade t in trades) if (!t.finito) Chiudi(t);
				Print(string.Format("NqGrossiNT GUARDIANO: perdita del giorno oltre {0} $ (equity {1:0.00}, inizio {2:0.00}): chiuso, fermo fino a domani", StopGiornoDollari, eq, gsRif));
				return false;
			}
			return true;
		}
		private bool InPosizione()
		{
			foreach (Trade t in trades) if (!t.finito) return true;
			return false;
		}

		// ------------------------------------------------------------------ dati
		protected override void OnMarketData(MarketDataEventArgs e)
		{
			if (e.Instrument.FullName != Instrument.FullName) return;
			if (e.MarketDataType == MarketDataType.Last) { if (e.Ask > e.Bid && e.Bid > 0) { ultimoAsk = e.Ask; ultimoBid = e.Bid; } }
			else if (e.MarketDataType == MarketDataType.Ask) ultimoAsk = e.Price;
			else if (e.MarketDataType == MarketDataType.Bid) ultimoBid = e.Price;
		}

		protected override void OnBarUpdate()
		{
			if (BarsInProgress == IDX)
			{
				if (State == State.Realtime) UsciteATempo();
				return;
			}
			if (CurrentBars[0] == 0 && !Bars.IsTickReplay)
				Draw.TextFixed(this, "nqAvviso", "NqGrossiNT: accendi Tick Replay sul grafico NQ (serve il lato di ogni scambio)", TextPosition.TopLeft);
			if (State == State.Historical && !Bars.IsTickReplay) return;
			if (IsFirstTickOfBar)
			{
				if (CurrentBar > 0) BarraChiusa();
				gbuy = gsell = 0; volPrecedente = 0;
			}
			double v = Volume[0] - volPrecedente; volPrecedente = Volume[0];
			if (v <= 0) return;
			double p = Close[0]; int lato;
			if (ultimoAsk > 0 && p >= ultimoAsk) lato = 1;
			else if (ultimoBid > 0 && p <= ultimoBid) lato = -1;
			else lato = p > ultimoPrezzo ? 1 : p < ultimoPrezzo ? -1 : ultimoLato;
			ultimoPrezzo = p; ultimoLato = lato;
			if (v >= SogliaContratti) { if (lato > 0) gbuy += v; else gsell += v; }
		}

		private void BarraChiusa()
		{
			DateTime fineNy = TimeZoneInfo.ConvertTime(Time[1], TimeZoneInfo.Local, ny);
			DateTime inizioNy = fineNy.AddMinutes(-BarsPeriod.Value);
			int m = inizioNy.Hour * 100 + inizioNy.Minute;
			if (m < 930 || m >= 1600) return;               // la deviazione usa solo le candele della sessione 09:30-16:00 NY
			double gnet = gbuy - gsell;
			if (storia.Count >= Finestra / 3 && m >= InizioNy && m < FineSegnaliNy)
			{
				double media = 0; foreach (double x in storia) media += x; media /= storia.Count;
				double var = 0; foreach (double x in storia) var += (x - media) * (x - media);
				double sd = Math.Sqrt(var / (storia.Count - 1));
				if (sd > 0)
				{
					double z = gnet / sd;
					if (Math.Abs(z) >= SogliaZ)
					{
						int dir = Math.Sign(z);
						double ext = dir > 0 ? Low[1] - TickSize : High[1] + TickSize;
						Segnale(dir, ext, z, inizioNy, fineNy);
					}
				}
			}
			storia.Add(gnet);
			if (storia.Count > Finestra) storia.RemoveAt(0);
		}

		private void Segnale(int dir, double ext, double z, DateTime inizioNy, DateTime fineNy)
		{
			Brush col = dir > 0 ? Brushes.LimeGreen : Brushes.OrangeRed;
			if (dir > 0) Draw.ArrowUp(this, "nq" + CurrentBar, false, 1, Low[1] - 8 * TickSize, col);
			else Draw.ArrowDown(this, "nq" + CurrentBar, false, 1, High[1] + 8 * TickSize, col);
			if (State != State.Realtime) return;
			if (InPosizione()) { Print(string.Format(CultureInfo.InvariantCulture, "NqGrossiNT: segnale z {0:0.0} ma un trade e' gia' aperto, salto", z)); return; }
			if ((inizioNy - ultimaEntrata).TotalMinutes < PausaMinuti) { Print("NqGrossiNT: segnale in pausa, salto"); return; }
			if (!Guardiano()) return;
			MasterInstrument mi = Instruments[IDX].MasterInstrument;
			double rif = Close[1];                                           // prezzo di riferimento del test (chiusura della candela)
			double px = dir > 0 ? GetCurrentAsk(IDX) : GetCurrentBid(IDX);
			if (px <= 0) px = Closes[IDX][0];
			double d0 = (px - ext) * dir;
			if (d0 <= 2 * mi.TickSize) { Print("NqGrossiNT: prezzo gia' oltre l'estremo della candela, salto"); return; }
			double rk = Math.Max(d0 * MoltiplicaStop, 3 * mi.TickSize);
			double stop = mi.RoundToTickSize(px - dir * rk);
			double target = mi.RoundToTickSize(px + dir * TargetR * rk);
			double grezzo = Rischio / 100.0 * Equity() / (rk * mi.PointValue);
			int q = (int)Math.Floor(grezzo + 1e-9);
			if (q < 1) q = grezzo >= 0.5 ? 1 : 0;
			q = Math.Min(q, MaxMicro);
			if (q < 1) { Print(string.Format(CultureInfo.InvariantCulture, "NqGrossiNT: rischio {0:0.0} punti troppo grande per 1 MNQ, salto", rk)); return; }
			Trade t = new Trade();
			conta++;
			t.nome = "NQG" + conta; t.lato = dir; t.chiesti = q; t.stop = stop; t.target = target; t.rischio = rk; t.rif = rif; t.z = z;
			t.fineNy = inizioNy.Date.AddHours(16); if (MaxMinuti > 0 && fineNy.AddMinutes(MaxMinuti) < t.fineNy) t.fineNy = fineNy.AddMinutes(MaxMinuti); t.segnale = Time[1];   // 06/12: operazione al massimo MaxMinuti (test: +0,14R, 61% vinti)
			trades.Add(t); ultimaEntrata = inizioNy;
			t.ent = SubmitOrderUnmanaged(IDX, dir > 0 ? OrderAction.Buy : OrderAction.SellShort, OrderType.Market, q, 0, 0, "", t.nome);
			Print(string.Format(CultureInfo.InvariantCulture, "NqGrossiNT {0}: {1} {2} MNQ, z {3:0.0}, riferimento {4}, prezzo {5}, stop {6}, target {7} (rischio {8:0.0} punti)",
				t.nome, dir > 0 ? "LONG" : "SHORT", q, z, rif, px, stop, target, rk));
		}

		// ------------------------------------------------------------------ ordini
		private void UsciteATempo()
		{
			DateTime adessoNy = TimeZoneInfo.ConvertTimeFromUtc(DateTime.UtcNow, ny);
			Guardiano();
			foreach (Trade t in trades)
				if (!t.finito && !t.chiudi && adessoNy >= t.fineNy) { Print("NqGrossiNT " + t.nome + ": tempo massimo raggiunto, esco"); t.uscita = "fine tempo"; Chiudi(t); }
		}
		private static bool Attivo(Order o)
		{
			return o != null && o.OrderState != OrderState.Filled && o.OrderState != OrderState.Cancelled && o.OrderState != OrderState.Rejected && o.OrderState != OrderState.Unknown;
		}
		private void Chiudi(Trade t)
		{
			if (t.finito || t.chiudi) return;
			t.chiudi = true;
			if (Attivo(t.ent)) CancelOrder(t.ent);
			if (Attivo(t.st)) { CancelOrder(t.st); if (Attivo(t.tg)) CancelOrder(t.tg); return; }
			Esci(t);
		}
		private void Esci(Trade t)
		{
			if (t.qty <= 0) { if (!Attivo(t.ent)) t.finito = true; return; }
			if (Attivo(t.ex)) return;
			t.ex = SubmitOrderUnmanaged(IDX, t.lato > 0 ? OrderAction.Sell : OrderAction.BuyToCover, OrderType.Market, t.qty, 0, 0, "", t.nome + "_X");
		}
		private Trade Trova(string nome)
		{
			foreach (Trade t in trades) if (nome == t.nome || nome == t.nome + "_S" || nome == t.nome + "_T" || nome == t.nome + "_X") return t;
			return null;
		}
		protected override void OnOrderUpdate(Order order, double limitPrice, double stopPrice, int quantity, int filled, double averageFillPrice,
			OrderState orderState, DateTime time, ErrorCode error, string comment)
		{
			Trade t = Trova(order.Name);
			if (t == null) return;
			if (order.Name == t.nome) t.ent = order; else if (order.Name == t.nome + "_S") t.st = order; else if (order.Name == t.nome + "_T") t.tg = order; else t.ex = order;
			if (orderState == OrderState.Rejected) Print(string.Format("NqGrossiNT: ordine {0} RIFIUTATO ({1} {2})", order.Name, error, comment));
			if (order == t.st && (orderState == OrderState.Cancelled || orderState == OrderState.Rejected) && t.qty > 0)
			{
				if (orderState == OrderState.Rejected) t.chiudi = true;
				if (t.chiudi) { if (Attivo(t.tg)) CancelOrder(t.tg); Esci(t); }
			}
			if (order == t.ent && (orderState == OrderState.Cancelled || orderState == OrderState.Rejected) && t.qty == 0) t.finito = true;
		}
		protected override void OnExecutionUpdate(Execution execution, string executionId, double price, int quantity, MarketPosition marketPosition, string orderId, DateTime time)
		{
			Order o = execution.Order;
			if (o == null) return;
			Trade t = Trova(o.Name);
			if (t == null) return;
			if (o.Name == t.nome)
			{
				t.qty += quantity; t.entrati += quantity; t.sommaEnt += price * quantity;
				if (t.chiudi) { Esci(t); return; }
				if ((t.lato > 0 && price <= t.stop) || (t.lato < 0 && price >= t.stop)) { t.chiudi = true; t.uscita = "eseguito oltre lo stop"; Esci(t); return; }
				string oco = "OCO_" + t.nome + "_" + t.qty;
				if (Attivo(t.st)) { ChangeOrder(t.st, t.qty, 0, t.stop); if (Attivo(t.tg)) ChangeOrder(t.tg, t.qty, t.target, 0); return; }
				t.st = SubmitOrderUnmanaged(IDX, t.lato > 0 ? OrderAction.Sell : OrderAction.BuyToCover, OrderType.StopMarket, t.qty, 0, t.stop, oco, t.nome + "_S");
				t.tg = SubmitOrderUnmanaged(IDX, t.lato > 0 ? OrderAction.Sell : OrderAction.BuyToCover, OrderType.Limit, t.qty, t.target, 0, oco, t.nome + "_T");
				Print(string.Format(CultureInfo.InvariantCulture, "NqGrossiNT {0}: entrato {1} a {2} (slittamento {3:+0.00;-0.00} punti, {4:0.0} s dopo la candela), stop {5}, target {6}",
					t.nome, t.qty, price, (price - t.rif) * t.lato, (DateTime.Now - t.segnale).TotalSeconds, t.stop, t.target));
			}
			else
			{
				t.qty -= quantity;
				if (t.entrati > 0) t.pnl += (price - t.sommaEnt / t.entrati) * t.lato * quantity;
				if (t.qty <= 0)
				{
					t.qty = 0; t.finito = true;
					if (Attivo(t.st)) CancelOrder(t.st);
					if (Attivo(t.tg)) CancelOrder(t.tg);
					if (Attivo(t.ex)) CancelOrder(t.ex);
					string come = o.Name.EndsWith("_T") ? "target" : o.Name.EndsWith("_S") ? "stop" : (t.uscita != "" ? t.uscita : "uscita");
					Print(string.Format(CultureInfo.InvariantCulture, "NqGrossiNT {0}: chiuso a {1} ({2}), risultato {3:0.00} punti x contratti", t.nome, price, come, t.pnl));
					Scrivi(t, price, come);
				}
			}
		}
		private void Scrivi(Trade t, double uscita, string come)
		{
			if (t.scritto || t.entrati == 0) return;
			t.scritto = true;
			double ent = t.sommaEnt / t.entrati;
			string riga = string.Format(CultureInfo.InvariantCulture, "{0:yyyy-MM-dd HH:mm:ss};{1};{2};{3:0.0};{4};{5};{6:0.00};{7};{8};{9:0.00};{10};{11};{12:0.00};{13:0.000}",
				t.segnale, t.lato > 0 ? "LONG" : "SHORT", t.entrati, t.z, t.rif, ent, (ent - t.rif) * t.lato, t.stop, t.target, t.rischio, uscita, come,
				(uscita - ent) * t.lato, (uscita - ent) * t.lato / t.rischio);
			try
			{
				string f = Path.Combine(NinjaTrader.Core.Globals.UserDataDir, "segnali_nq.csv");
				if (!File.Exists(f)) File.WriteAllText(f, "candela;lato;contratti;z;riferimento;entrata;slittamento_punti;stop;target;rischio_punti;uscita;come;punti;R" + Environment.NewLine);
				File.AppendAllText(f, riga + Environment.NewLine);
			}
			catch (Exception ex) { Print("NqGrossiNT: errore scrittura " + ex.Message); }
		}

		#region Properties
		[NinjaScriptProperty][Display(Name = "Contratto per gli ordini", Description = "MNQ della stessa scadenza del grafico NQ", Order = 0, GroupName = "1 Ordini")]
		public string ContrattoOrdini { get; set; }
		[NinjaScriptProperty][Range(0.01, 5)][Display(Name = "Rischio % a trade", Description = "Test prop: 0,75", Order = 1, GroupName = "1 Ordini")]
		public double Rischio { get; set; }
		[NinjaScriptProperty][Range(1, 100)][Display(Name = "Massimo contratti MNQ", Order = 2, GroupName = "1 Ordini")]
		public int MaxMicro { get; set; }
		[NinjaScriptProperty][Range(0, 1000000)][Display(Name = "Stop giorno in $ (0 = spento)", Order = 3, GroupName = "1 Ordini")]
		public double StopGiornoDollari { get; set; }
		[NinjaScriptProperty][Range(0, 10000000)][Display(Name = "Conto virtuale $ (0 = usa il conto vero)", Description = "Su Sim101: 25000 (come la prop)", Order = 4, GroupName = "1 Ordini")]
		public double ContoVirtuale { get; set; }
		[NinjaScriptProperty][Range(1, 1000)][Display(Name = "Contratti per scambio grosso", Description = "NQ: 15", Order = 0, GroupName = "2 Segnali")]
		public int SogliaContratti { get; set; }
		[NinjaScriptProperty][Range(0.5, 20.0)][Display(Name = "Soglia z scambi grossi", Description = "4", Order = 1, GroupName = "2 Segnali")]
		public double SogliaZ { get; set; }
		[NinjaScriptProperty][Range(100, 10000)][Display(Name = "Candele 3m per la deviazione", Description = "1000 (sessione 09:30-16:00 NY)", Order = 2, GroupName = "2 Segnali")]
		public int Finestra { get; set; }
		[NinjaScriptProperty][Range(0, 600)][Display(Name = "Pausa tra entrate (min)", Description = "30", Order = 3, GroupName = "2 Segnali")]
		public int PausaMinuti { get; set; }
		[NinjaScriptProperty][Range(0.5, 5.0)][Display(Name = "Stop = N x distanza dall'estremo candela", Description = "1,5", Order = 4, GroupName = "2 Segnali")]
		public double MoltiplicaStop { get; set; }
		[NinjaScriptProperty][Range(0.5, 5.0)][Display(Name = "Target in R", Description = "1", Order = 5, GroupName = "2 Segnali")]
		public double TargetR { get; set; }
		[NinjaScriptProperty][Range(0, 2359)][Display(Name = "Segnali dalle (hhmm NY)", Description = "930", Order = 6, GroupName = "2 Segnali")]
		public int InizioNy { get; set; }
		[NinjaScriptProperty][Range(0, 2359)][Display(Name = "Segnali fino alle (hhmm NY)", Description = "1200", Order = 7, GroupName = "2 Segnali")]
		public int FineSegnaliNy { get; set; }
		[NinjaScriptProperty][Range(0, 400)][Display(Name = "Durata massima operazione (minuti, 0 = fino alle 16:00)", Description = "06/12: 30", Order = 20, GroupName = "2 Segnali")]
		public int MaxMinuti { get; set; }
		#endregion
	}
}
