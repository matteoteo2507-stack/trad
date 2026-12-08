// PonteMT5 - Motore Profitto (06/12/2026)
// Componente aggiuntivo NinjaTrader: legge gli ordini dei NOSTRI bot (OroOrderFlowNT, OroSpintaNT, NqGrossiNT, PortafoglioIntradayNT)
// sui conti scelti e scrive ogni evento in una riga del file comune MT5:
//   %APPDATA%\MetaQuotes\Terminal\Common\Files\ponte_mt5.csv
// L'EA PonteMT5.mq5 su MT5 legge il file ed esegue sul CFD (rischio % per bot, stop/target alla stessa distanza del futures).
// NON apre e NON modifica ordini in NinjaTrader: solo lettura.
// Riga: seq;utc;evento;id;strumento;lato;prezzo;quantita'
//   OPEN  = entrata eseguita (nome ordine senza _S/_T/_X), prezzo medio, contratti
//   STOP  = ordine stop del trade (nome id_S) inviato o spostato, prezzo stop
//   TGT   = ordine target (id_T) inviato o spostato, prezzo target
//   CLOSE = uscita eseguita (id_S, id_T o id_X), quantita' = contratti ancora aperti dopo l'uscita (0 = chiuso tutto)
//   NET   = news NFP stop-and-reverse (ordini SR*): id "SR", lato = posizione netta (+1 / -1 / 0)
// Conti da leggere: file ponte_conti.txt, una riga per conto (es. Sim101), in D:\motore_profitto\ponte\ se quella cartella
// esiste, altrimenti in Documenti\NinjaTrader 8\. Se il file manca: nessun conto (avviso nell'Output e nel log).
#region Using declarations
using System;
using System.Collections.Generic;
using System.Globalization;
using System.IO;
using System.Linq;
using NinjaTrader.Cbi;
#endregion

namespace NinjaTrader.NinjaScript.AddOns
{
	public class PonteMT5 : AddOnBase
	{
		private static readonly string FileOut = Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.ApplicationData), @"MetaQuotes\Terminal\Common\Files\ponte_mt5.csv");
		// 08/12 (conto 15k): se la cartella D:\motore_profitto\ponte non esiste (PC senza disco D:) conti e log stanno in
		// Documenti\NinjaTrader 8\ (ponte_conti.txt, ponte_nt.log). Prima il ponte, senza D:, non seguiva nessun conto e taceva.
		private const string CartellaSoci = @"D:\motore_profitto\ponte";
		private static readonly string Cartella = Directory.Exists(CartellaSoci) ? CartellaSoci : NinjaTrader.Core.Globals.UserDataDir;
		private static readonly string FileConti = Path.Combine(Cartella, "ponte_conti.txt");
		private static readonly string FileLog = Path.Combine(Cartella, "ponte_nt.log");
		private bool avvisatoConti;

		private readonly object blocco = new object();
		private readonly HashSet<Account> seguiti = new HashSet<Account>();
		private readonly Dictionary<string, int> aperti = new Dictionary<string, int>();      // conto|id -> contratti aperti
		private readonly Dictionary<string, double> ultimoPrezzo = new Dictionary<string, double>();   // conto|id_S/_T -> ultimo prezzo scritto
		private readonly Dictionary<string, int> netSR = new Dictionary<string, int>();        // conto -> posizione netta news
		private System.Threading.Timer timer;
		private long seq;

		protected override void OnStateChange()
		{
			if (State == State.SetDefaults)
			{
				Name = "PonteMT5";
				Description = "Scrive gli ordini dei bot Motore Profitto in un file letto dall'EA PonteMT5 su MT5 (solo lettura)";
			}
			else if (State == State.Active)
			{
				seq = DateTime.UtcNow.Ticks / 10000;   // sempre crescente anche dopo un riavvio
				Log("avviato, file " + FileOut + ", conti da " + FileConti);
				timer = new System.Threading.Timer(Aggancia, null, 5000, 30000);
			}
			else if (State == State.Terminated)
			{
				if (timer != null) timer.Dispose();
				lock (blocco)
					foreach (Account a in seguiti) { a.ExecutionUpdate -= SuEsecuzione; a.OrderUpdate -= SuOrdine; }
			}
		}

		private HashSet<string> Conti()
		{
			var s = new HashSet<string>(StringComparer.OrdinalIgnoreCase);
			try { if (File.Exists(FileConti)) foreach (string r in File.ReadAllLines(FileConti)) { string x = r.Trim(); if (x.Length > 0 && !x.StartsWith("#")) s.Add(x); } }
			catch (Exception e) { Log("errore lettura conti: " + e.Message); }
			if (s.Count == 0 && !avvisatoConti)
			{
				avvisatoConti = true;
				string msg = "PonteMT5: NESSUN CONTO da seguire. Crea " + FileConti + " con una riga: Sim101";
				Log(msg); Print(msg);
			}
			if (s.Count > 0) avvisatoConti = false;
			return s;
		}

		// ogni 30 s: aggancia i conti elencati (anche se si connettono dopo)
		private void Aggancia(object o)
		{
			try
			{
				HashSet<string> voluti = Conti();
				List<Account> tutti;
				lock (Account.All) tutti = Account.All.ToList();
				lock (blocco)
				{
					foreach (Account a in tutti)
					{
						bool vuole = voluti.Contains(a.Name);
						if (vuole && !seguiti.Contains(a)) { a.ExecutionUpdate += SuEsecuzione; a.OrderUpdate += SuOrdine; seguiti.Add(a); Log("seguo il conto " + a.Name); }
						else if (!vuole && seguiti.Contains(a)) { a.ExecutionUpdate -= SuEsecuzione; a.OrderUpdate -= SuOrdine; seguiti.Remove(a); Log("smetto di seguire " + a.Name); }
					}
				}
			}
			catch (Exception e) { Log("errore aggancio: " + e.Message); }
		}

		private static string Base(string nome, out string suff)
		{
			suff = "";
			if (nome.Length > 2 && nome[nome.Length - 2] == '_')
			{
				char c = nome[nome.Length - 1];
				if (c == 'S' || c == 'T' || c == 'X') { suff = c.ToString(); return nome.Substring(0, nome.Length - 2); }
			}
			return nome;
		}

		private static bool Nostro(string id)
		{
			return id.StartsWith("OF") || id.StartsWith("NQG") || id.StartsWith("IP") || id.StartsWith("SR") || id.StartsWith("LS");   // LS = OroLivelliStopRunNT (06/12)
		}

		private void SuOrdine(object sender, OrderEventArgs e)
		{
			try
			{
				Order o = e.Order; if (o == null || string.IsNullOrEmpty(o.Name)) return;
				string suff; string id = Base(o.Name, out suff);
				if (!Nostro(id) || id.StartsWith("SR")) return;
				if (suff != "S" && suff != "T") return;
				if (e.OrderState != OrderState.Accepted && e.OrderState != OrderState.Working) return;
				double px = suff == "S" ? o.StopPrice : o.LimitPrice; if (px <= 0) return;
				string k = o.Account.Name + "|" + o.Name;
				lock (blocco)
				{
					double p0;
					if (ultimoPrezzo.TryGetValue(k, out p0) && Math.Abs(p0 - px) < 1e-9) return;
					ultimoPrezzo[k] = px;
				}
				Scrivi(suff == "S" ? "STOP" : "TGT", id, o.Instrument.MasterInstrument.Name, 0, px, 0);
			}
			catch (Exception ex) { Log("errore ordine: " + ex.Message); }
		}

		private void SuEsecuzione(object sender, ExecutionEventArgs e)
		{
			try
			{
				Execution x = e.Execution; if (x == null || x.Order == null || string.IsNullOrEmpty(x.Order.Name)) return;
				string suff; string id = Base(x.Order.Name, out suff);
				if (!Nostro(id)) return;
				string conto = x.Account.Name; string sim = x.Instrument.MasterInstrument.Name;
				int q = x.Quantity; bool compra = x.Order.OrderAction == OrderAction.Buy || x.Order.OrderAction == OrderAction.BuyToCover;
				if (id.StartsWith("SR"))
				{
					int n;
					lock (blocco) { netSR.TryGetValue(conto, out n); n += compra ? q : -q; netSR[conto] = n; }
					Scrivi("NET", "SR", sim, Math.Sign(n), x.Price, Math.Abs(n));
					return;
				}
				string k = conto + "|" + id; int ap;
				if (suff == "")
				{
					bool primo;
					lock (blocco) { aperti.TryGetValue(k, out ap); primo = ap == 0; aperti[k] = ap + q; }
					if (primo) Scrivi("OPEN", id, sim, compra ? 1 : -1, x.Price, q);
				}
				else
				{
					lock (blocco) { aperti.TryGetValue(k, out ap); ap = Math.Max(0, ap - q); if (ap == 0) aperti.Remove(k); else aperti[k] = ap; }
					Scrivi("CLOSE", id, sim, 0, x.Price, ap);
				}
			}
			catch (Exception ex) { Log("errore esecuzione: " + ex.Message); }
		}

		private void Scrivi(string ev, string id, string sim, int lato, double px, int q)
		{
			string riga;
			lock (blocco)
			{
				seq++;
				riga = string.Format(CultureInfo.InvariantCulture, "{0};{1:yyyy.MM.dd HH:mm:ss.fff};{2};{3};{4};{5};{6};{7}", seq, DateTime.UtcNow, ev, id, sim, lato, px, q);
				for (int t = 0; t < 5; t++)
				{
					try { File.AppendAllText(FileOut, riga + "\r\n"); break; }
					catch (IOException) { System.Threading.Thread.Sleep(20); }
				}
			}
			Log(riga);
		}

		private void Log(string s)
		{
			try { lock (FileLog) File.AppendAllText(FileLog, DateTime.Now.ToString("yyyy-MM-dd HH:mm:ss.fff") + " " + s + "\r\n"); } catch { }
		}
	}
}
