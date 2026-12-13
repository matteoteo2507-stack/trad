//+------------------------------------------------------------------+
//| PonteMT5.mq5 - Motore Profitto (06/12/2026)                       |
//| Legge il file comune ponte_mt5.csv scritto dall'AddOn NinjaTrader |
//| PonteMT5 ed esegue i trade dei bot sul CFD:                       |
//|  - lotti calcolati dal rischio % di ogni bot (lotti frazionari)   |
//|  - stop e target alla STESSA DISTANZA in punti del futures        |
//|  - spostamenti dello stop / target e chiusure seguiti             |
//|  - news NFP (ordini SR): posizione netta con lotti fissi          |
//|  - guardiano: niente nuove entrate se la giornata e' a -x%        |
//| 08/12 (conto 2-Step 15k), impostazioni nuove, spente se a 0:      |
//|  - LimitePerditaGiorno ($, su TUTTO il conto, giorno del server): |
//|    un trade entra solo se perdita chiusa di oggi + rischio aperto |
//|    (perdita se scattano tutti gli stop) + il suo rischio <= limite|
//|    (se sfora riduce i lotti; sotto il minimo salta). Se il        |
//|    risultato di oggi (chiuso + aperto) arriva a -limite chiude    |
//|    e non apre piu' fino al giorno dopo. Posizioni senza stop:     |
//|    rischio non calcolabile -> nessuna nuova entrata.              |
//|  - ObiettivoPct + SaldoPartenza: a equity >= saldo x (1 + x%)     |
//|    chiude e si ferma (fase della prova passata).                  |
//| 13/12 (conto 2-Step 15k), spenta se a 0:                          |
//|  - PerditaMaxTotale ($, statica da SaldoPartenza): un trade entra |
//|    solo se saldo - rischio aperto - il suo rischio resta sopra    |
//|    SaldoPartenza - PerditaMaxTotale + MargineMaxTotale; se        |
//|    l'equity scende a quella soglia chiude e si ferma per sempre.  |
//+------------------------------------------------------------------+
#property copyright "Motore Profitto"
#property version   "1.00"
#property strict
#include <Trade\Trade.mqh>

input bool   Attivo              = true;
input string FileSegnali         = "ponte_mt5.csv";
input string MappaSimboli        = "MGC=XAUUSD,GC=XAUUSD,MNQ=NDX100,NQ=NDX100,MES=SPX500,ES=SPX500,MCL=USOIL,CL=USOIL";
input string RischiBot           = "OFG=0.5,OFF=0.5,OFP=0,OFS=0.75,NQG=0.75,IP3=0,IP6=0,IP7=0,IP8=0,IP1=0,IP4=0,LS=0.5";   // CHALLENGE (griglia 06/12). FINANZIATO: OFG=0.75,OFF=0.75,OFS=0.75,NQG=0.75
input double LottiNFP            = 0.10;   // 0 = news spente
input double GuardianoGiornoPct  = 2.5;    // niente nuove entrate se la giornata e' a -x% (0 = spento)
input double MaxLottiTrade       = 3.0;
input int    AttesaStopSec       = 5;      // aspetta lo stop dal futures al massimo x secondi
input int    MaxRitardoSec       = 20;     // ignora entrate arrivate con piu' di x secondi di ritardo
input long   Magic               = 990200;
input double LimitePerditaGiorno = 0;      // $: perdita di oggi + rischio aperto <= limite; a -limite chiude e si ferma fino a domani (0 = spento)
input bool   ChiudeTuttoIlConto  = true;   // al limite o all'obiettivo chiude TUTTE le posizioni del conto (false = solo quelle del ponte)
input double ObiettivoPct        = 0;      // chiude e si ferma quando l'equity arriva a SaldoPartenza x (1 + x%) (0 = spento)
input double SaldoPartenza       = 0;      // saldo iniziale del conto, base dell'obiettivo
input double PerditaMaxTotale    = 0;      // $ sotto SaldoPartenza (statica): non si scende sotto; a soglia chiude e si ferma (0 = spento)
input double MargineMaxTotale    = 100;    // $ di margine sopra la soglia della perdita massima (slittamenti)

struct Op
  {
   string   id;
   string   sim;
   int      lato;
   double   futEntrata, futStop, futTarget;
   int      contratti;
   datetime arrivo;
   bool     inAttesa, aperta;
   ulong    ticket;
   double   cfdEntrata, lotti;
  };

Op       ops[];
long     posFile = -1;
CTrade   trade;
datetime giornoCorrente = 0;
double   saldoInizioGiorno = 0;

//+------------------------------------------------------------------+
void Scrivi(string s)
  {
   Print("PonteMT5: ", s);
   int h = FileOpen("ponte_mt5_log.txt", FILE_READ | FILE_WRITE | FILE_TXT | FILE_ANSI | FILE_COMMON | FILE_SHARE_READ | FILE_SHARE_WRITE);
   if(h != INVALID_HANDLE) { FileSeek(h, 0, SEEK_END); FileWriteString(h, TimeToString(TimeLocal(), TIME_DATE | TIME_SECONDS) + " " + s + "\r\n"); FileClose(h); }
  }

string Valore(string elenco, string chiave)
  {
   string parti[]; int n = StringSplit(elenco, ',', parti);
   for(int i = 0; i < n; i++)
     {
      string kv[]; if(StringSplit(parti[i], '=', kv) != 2) continue;
      string k = kv[0]; StringTrimLeft(k); StringTrimRight(k);
      if(k == chiave) { string v = kv[1]; StringTrimLeft(v); StringTrimRight(v); return v; }
     }
   return "";
  }

double RischioDi(string id)
  {
   // prefisso: IP3_..., OFG12, OFF3, OFP2, OFS1, NQG4
   string p = StringSubstr(id, 0, 3);
   string v = Valore(RischiBot, p);
   if(v == "") v = Valore(RischiBot, StringSubstr(id, 0, 2));   // prefissi di 2 lettere (LS = OroLivelli)
   if(v == "") return 0.0;
   return StringToDouble(v);
  }

string SimboloDi(string sim) { return Valore(MappaSimboli, sim); }

int Trova(string id)
  {
   for(int i = 0; i < ArraySize(ops); i++) if(ops[i].id == id) return i;
   return -1;
  }

int Nuova(string id)
  {
   int i = Trova(id);
   if(i < 0) { i = ArraySize(ops); ArrayResize(ops, i + 1); }
   ops[i].id = id; ops[i].sim = ""; ops[i].lato = 0; ops[i].futEntrata = 0; ops[i].futStop = 0; ops[i].futTarget = 0;
   ops[i].contratti = 0; ops[i].arrivo = TimeCurrent(); ops[i].inAttesa = false; ops[i].aperta = false; ops[i].ticket = 0; ops[i].cfdEntrata = 0; ops[i].lotti = 0;
   return i;
  }

void Togli(int i)
  {
   int n = ArraySize(ops);
   if(i < 0 || i >= n) return;
   ops[i] = ops[n - 1]; ArrayResize(ops, n - 1);
  }

ulong PosizioneDi(string commento)
  {
   for(int k = PositionsTotal() - 1; k >= 0; k--)
     {
      ulong t = PositionGetTicket(k);
      if(t == 0) continue;
      if(PositionGetInteger(POSITION_MAGIC) == Magic && PositionGetString(POSITION_COMMENT) == commento) return t;
     }
   return 0;
  }

double Arrotonda(string sym, double px)
  {
   double ts = SymbolInfoDouble(sym, SYMBOL_TRADE_TICK_SIZE);
   if(ts > 0) px = MathRound(px / ts) * ts;
   return NormalizeDouble(px, (int)SymbolInfoInteger(sym, SYMBOL_DIGITS));
  }

bool GuardianoScattato()
  {
   if(GuardianoGiornoPct <= 0 || saldoInizioGiorno <= 0) return false;
   double eq = AccountInfoDouble(ACCOUNT_EQUITY);
   return (eq - saldoInizioGiorno) <= -GuardianoGiornoPct / 100.0 * saldoInizioGiorno;
  }

//+------------------------------------------------------------------+
//| 08/12 limite in dollari sul conto e obiettivo                     |
//+------------------------------------------------------------------+
datetime fermoGiorno = 0;        // giorno del server in cui il limite e' scattato (fermo fino al giorno dopo)
bool     obiettivoFatto = false;
bool     totaleFatto = false;    // 13/12: perdita massima totale raggiunta (fermo fino al riavvio, che la ricontrolla)

bool TotaleAttivo() { return PerditaMaxTotale > 0 && SaldoPartenza > 0; }
double SogliaTotale() { return SaldoPartenza - PerditaMaxTotale + MargineMaxTotale; }

datetime GiornoServer()
  {
   MqlDateTime d; TimeCurrent(d); d.hour = 0; d.min = 0; d.sec = 0;
   return StructToTime(d);
  }

// risultato CHIUSO di oggi su tutto il conto: profitto + commissioni + swap + fee dei deal di trading dalle 00:00 del server
double ChiusoOggi()
  {
   if(!HistorySelect(GiornoServer(), TimeCurrent() + 3600)) return 0.0;
   double s = 0.0;
   for(int k = HistoryDealsTotal() - 1; k >= 0; k--)
     {
      ulong d = HistoryDealGetTicket(k);
      if(d == 0) continue;
      long tipo = HistoryDealGetInteger(d, DEAL_TYPE);
      if(tipo != DEAL_TYPE_BUY && tipo != DEAL_TYPE_SELL) continue;   // esclude depositi, prelievi, rettifiche
      s += HistoryDealGetDouble(d, DEAL_PROFIT) + HistoryDealGetDouble(d, DEAL_COMMISSION)
           + HistoryDealGetDouble(d, DEAL_SWAP) + HistoryDealGetDouble(d, DEAL_FEE);
     }
   return s;
  }

// rischio aperto in $ su tutto il conto: per ogni posizione la perdita dal prezzo d'entrata allo stop (0 se lo stop e' in pari
// o in guadagno: il guadagno bloccato non crea spazio). false se una posizione non ha stop (rischio non calcolabile).
bool RischioAperto(double &rischio)
  {
   rischio = 0.0;
   for(int k = PositionsTotal() - 1; k >= 0; k--)
     {
      ulong t = PositionGetTicket(k);
      if(t == 0) continue;
      double sl = PositionGetDouble(POSITION_SL);
      if(sl <= 0) return false;
      string sym = PositionGetString(POSITION_SYMBOL);
      ENUM_ORDER_TYPE tipo = PositionGetInteger(POSITION_TYPE) == POSITION_TYPE_BUY ? ORDER_TYPE_BUY : ORDER_TYPE_SELL;
      double p = 0.0;
      if(!OrderCalcProfit(tipo, sym, PositionGetDouble(POSITION_VOLUME), PositionGetDouble(POSITION_PRICE_OPEN), sl, p)) return false;
      p += PositionGetDouble(POSITION_SWAP);
      if(p < 0) rischio += -p;
     }
   return true;
  }

// spazio di rischio in $ per un trade nuovo: limite - perdita chiusa di oggi - rischio aperto. -1 = non si entra.
// I guadagni chiusi di oggi non allargano lo spazio (vale anche: rischio aperto <= limite).
double SpazioRischio(string &perche)
  {
   perche = "";
   double aperto = 0.0;
   if(!RischioAperto(aperto)) { perche = "una posizione del conto non ha stop: rischio non calcolabile"; return -1.0; }
   double spazio = DBL_MAX;
   if(LimitePerditaGiorno > 0)
     {
      double perso = MathMax(0.0, -ChiusoOggi());
      spazio = LimitePerditaGiorno - perso - aperto;
      perche = StringFormat("limite %.0f - perso oggi %.0f - rischio aperto %.0f = spazio %.0f $", LimitePerditaGiorno, perso, aperto, spazio);
     }
   if(TotaleAttivo())
     {
      double saldo = AccountInfoDouble(ACCOUNT_BALANCE);
      double spazioTot = saldo - aperto - SogliaTotale();
      string pt = StringFormat("saldo %.0f - rischio aperto %.0f - soglia totale %.0f = spazio %.0f $", saldo, aperto, SogliaTotale(), spazioTot);
      perche = perche == "" ? pt : perche + "; " + pt;
      spazio = MathMin(spazio, spazioTot);
     }
   return spazio;
  }

void ChiudiPosizioni(string motivo)
  {
   trade.SetExpertMagicNumber(Magic);
   for(int k = PositionsTotal() - 1; k >= 0; k--)
     {
      ulong t = PositionGetTicket(k);
      if(t == 0) continue;
      if(!ChiudeTuttoIlConto && PositionGetInteger(POSITION_MAGIC) != Magic) continue;
      string sym = PositionGetString(POSITION_SYMBOL);
      if(trade.PositionClose(t)) Scrivi(StringFormat("%s: chiusa posizione %I64u %s", motivo, t, sym));
      else Scrivi(StringFormat("%s: chiusura FALLITA %I64u %s (%d %s)", motivo, t, sym, trade.ResultRetcode(), trade.ResultRetcodeDescription()));
     }
   ArrayResize(ops, 0);
  }

// true = si puo' aprire. Chiamata a ogni giro del timer: fa scattare limite e obiettivo.
bool LimitiOk()
  {
   if(obiettivoFatto || totaleFatto) return false;
   if(TotaleAttivo() && AccountInfoDouble(ACCOUNT_EQUITY) <= SogliaTotale())
     {
      totaleFatto = true;
      Scrivi(StringFormat("PERDITA MASSIMA: equity %.2f <= soglia %.0f (%.0f - %.0f + margine %.0f): chiudo e mi fermo", AccountInfoDouble(ACCOUNT_EQUITY), SogliaTotale(), SaldoPartenza, PerditaMaxTotale, MargineMaxTotale));
      ChiudiPosizioni("perdita massima");
      return false;
     }
   if(ObiettivoPct > 0 && SaldoPartenza > 0 && AccountInfoDouble(ACCOUNT_EQUITY) >= SaldoPartenza * (1.0 + ObiettivoPct / 100.0))
     {
      obiettivoFatto = true;
      Scrivi(StringFormat("OBIETTIVO +%.1f%% raggiunto (equity %.2f su %.2f): chiudo e mi fermo", ObiettivoPct, AccountInfoDouble(ACCOUNT_EQUITY), SaldoPartenza));
      ChiudiPosizioni("obiettivo");
      return false;
     }
   if(LimitePerditaGiorno <= 0) return true;
   datetime g = GiornoServer();
   if(fermoGiorno == g) return false;
   double oggi = ChiusoOggi() + AccountInfoDouble(ACCOUNT_EQUITY) - AccountInfoDouble(ACCOUNT_BALANCE);
   if(oggi <= -LimitePerditaGiorno)
     {
      fermoGiorno = g;
      Scrivi(StringFormat("LIMITE GIORNO: risultato di oggi %.2f $ <= -%.0f $: chiudo e mi fermo fino a domani", oggi, LimitePerditaGiorno));
      ChiudiPosizioni("limite giorno");
      return false;
     }
   return true;
  }

//+------------------------------------------------------------------+
void Apri(int i)
  {
   string sym = SimboloDi(ops[i].sim);
   double rischio = RischioDi(ops[i].id);
   if(rischio <= 0) { Scrivi(ops[i].id + " rischio 0 per questo bot: saltato"); Togli(i); return; }
   if(sym == "") { Scrivi(ops[i].id + " simbolo non mappato " + ops[i].sim + ": saltato"); Togli(i); return; }
   if(GuardianoGiornoPct > 0 && GuardianoScattato()) { Scrivi(ops[i].id + " guardiano giornaliero scattato: saltato"); Togli(i); return; }
   if(!SymbolSelect(sym, true)) { Scrivi(ops[i].id + " simbolo " + sym + " non disponibile"); Togli(i); return; }
   double dist = MathAbs(ops[i].futEntrata - ops[i].futStop);
   if(dist <= 0) { Scrivi(ops[i].id + " distanza stop nulla: saltato"); Togli(i); return; }
   MqlTick tk; if(!SymbolInfoTick(sym, tk)) { Scrivi(ops[i].id + " niente prezzo " + sym); Togli(i); return; }
   int lato = ops[i].lato;
   double px = lato > 0 ? tk.ask : tk.bid;
   double sl = Arrotonda(sym, px - lato * dist);
   double tp = ops[i].futTarget > 0 ? Arrotonda(sym, px + (ops[i].futTarget - ops[i].futEntrata)) : 0.0;
   double perdita1 = 0.0;
   if(!OrderCalcProfit(lato > 0 ? ORDER_TYPE_BUY : ORDER_TYPE_SELL, sym, 1.0, px, sl, perdita1) || perdita1 >= 0)
     { Scrivi(ops[i].id + " calcolo valore lotto fallito"); Togli(i); return; }
   double soldi = AccountInfoDouble(ACCOUNT_BALANCE) * rischio / 100.0;
   double lotti = soldi / (-perdita1);
   double passo = SymbolInfoDouble(sym, SYMBOL_VOLUME_STEP), vmin = SymbolInfoDouble(sym, SYMBOL_VOLUME_MIN), vmax = SymbolInfoDouble(sym, SYMBOL_VOLUME_MAX);
   double grezzo = lotti;
   lotti = MathFloor(lotti / passo + 1e-9) * passo;
   if(lotti < vmin) { if(grezzo >= 0.5 * vmin) lotti = vmin; else { Scrivi(ops[i].id + StringFormat(" lotti %.3f sotto il minimo: saltato", grezzo)); Togli(i); return; } }
   lotti = MathMin(lotti, MathMin(MaxLottiTrade, vmax));
   // 08/12: limite in dollari sul conto (perdita di oggi + rischio aperto + questo trade <= LimitePerditaGiorno)
   if(!LimitiOk()) { Scrivi(ops[i].id + " limite del giorno, perdita massima o obiettivo: fermo, saltato"); Togli(i); return; }
   if(LimitePerditaGiorno > 0 || TotaleAttivo())
     {
      string perche;
      double spazio = SpazioRischio(perche);
      double perLotto = -perdita1;
      double maxLotti = spazio > 0 ? MathFloor(spazio / perLotto / passo + 1e-9) * passo : 0.0;
      if(maxLotti < vmin) { Scrivi(StringFormat("%s nessuno spazio di rischio (%s; serve %.0f $ per %.2f lotti): saltato", ops[i].id, perche, perLotto * vmin, vmin)); Togli(i); return; }
      if(lotti > maxLotti)
        {
         Scrivi(StringFormat("%s lotti ridotti da %.2f a %.2f (%s)", ops[i].id, lotti, maxLotti, perche));
         lotti = maxLotti;
         soldi = lotti * perLotto;
        }
     }
   lotti = NormalizeDouble(lotti, 2);
   trade.SetExpertMagicNumber(Magic);
   bool ok = lato > 0 ? trade.Buy(lotti, sym, 0.0, sl, tp, ops[i].id) : trade.Sell(lotti, sym, 0.0, sl, tp, ops[i].id);
   if(!ok || (trade.ResultRetcode() != TRADE_RETCODE_DONE && trade.ResultRetcode() != TRADE_RETCODE_PLACED))
     { Scrivi(ops[i].id + StringFormat(" ordine RIFIUTATO %d %s (lotti %.2f sl %.2f tp %.2f)", trade.ResultRetcode(), trade.ResultRetcodeDescription(), lotti, sl, tp)); Togli(i); return; }
   ops[i].ticket = PosizioneDi(ops[i].id);
   ops[i].cfdEntrata = trade.ResultPrice() > 0 ? trade.ResultPrice() : px;
   ops[i].lotti = lotti; ops[i].aperta = true; ops[i].inAttesa = false;
   Scrivi(StringFormat("%s APERTO %s %s %.2f lotti a %.2f stop %.2f target %.2f (rischio %.2f%% = %.0f, distanza %.2f)",
                       ops[i].id, lato > 0 ? "BUY" : "SELL", sym, lotti, ops[i].cfdEntrata, sl, tp, rischio, soldi, dist));
  }

void Sposta(int i)
  {
   if(!ops[i].aperta) return;
   ulong t = ops[i].ticket > 0 ? ops[i].ticket : PosizioneDi(ops[i].id);
   if(t == 0 || !PositionSelectByTicket(t)) return;
   string sym = PositionGetString(POSITION_SYMBOL);
   double sl = ops[i].futStop > 0 ? Arrotonda(sym, ops[i].cfdEntrata + (ops[i].futStop - ops[i].futEntrata)) : PositionGetDouble(POSITION_SL);
   double tp = ops[i].futTarget > 0 ? Arrotonda(sym, ops[i].cfdEntrata + (ops[i].futTarget - ops[i].futEntrata)) : PositionGetDouble(POSITION_TP);
   if(MathAbs(sl - PositionGetDouble(POSITION_SL)) < 1e-9 && MathAbs(tp - PositionGetDouble(POSITION_TP)) < 1e-9) return;
   trade.SetExpertMagicNumber(Magic);
   if(trade.PositionModify(t, sl, tp)) Scrivi(StringFormat("%s stop %.2f target %.2f", ops[i].id, sl, tp));
   else Scrivi(StringFormat("%s modifica fallita %d %s", ops[i].id, trade.ResultRetcode(), trade.ResultRetcodeDescription()));
  }

void Chiudi(string id, int restanti)
  {
   int i = Trova(id);
   ulong t = (i >= 0 && ops[i].ticket > 0) ? ops[i].ticket : PosizioneDi(id);
   if(i >= 0 && ops[i].inAttesa && restanti == 0) { Scrivi(id + " chiuso sul futures prima dell'apertura: annullato"); Togli(i); return; }
   if(t == 0 || !PositionSelectByTicket(t)) { if(i >= 0 && restanti == 0) Togli(i); return; }
   trade.SetExpertMagicNumber(Magic);
   if(restanti <= 0 || i < 0 || ops[i].contratti <= 0)
     {
      if(trade.PositionClose(t)) Scrivi(id + " CHIUSO");
      else Scrivi(StringFormat("%s chiusura fallita %d %s", id, trade.ResultRetcode(), trade.ResultRetcodeDescription()));
      if(i >= 0) Togli(i);
      return;
     }
   // chiusura parziale: tieni la stessa frazione del futures
   string sym = PositionGetString(POSITION_SYMBOL);
   double vol = PositionGetDouble(POSITION_VOLUME);
   double tieni = ops[i].lotti * restanti / ops[i].contratti;
   double passo = SymbolInfoDouble(sym, SYMBOL_VOLUME_STEP);
   double via = MathFloor((vol - tieni) / passo + 1e-9) * passo;
   if(via >= SymbolInfoDouble(sym, SYMBOL_VOLUME_MIN) && via < vol)
     { if(trade.PositionClosePartial(t, NormalizeDouble(via, 2))) Scrivi(StringFormat("%s chiusi %.2f lotti (restano %d contratti sul futures)", id, via, restanti)); }
  }

void NewsNetta(string sim, int lato)
  {
   if(LottiNFP <= 0) return;
   string sym = SimboloDi(sim); if(sym == "") { Scrivi("news: simbolo non mappato " + sim); return; }
   SymbolSelect(sym, true);
   ulong t = PosizioneDi("SR");
   int attuale = 0;
   if(t > 0 && PositionSelectByTicket(t)) attuale = PositionGetInteger(POSITION_TYPE) == POSITION_TYPE_BUY ? 1 : -1;
   if(attuale == lato) return;
   trade.SetExpertMagicNumber(Magic);
   if(attuale != 0) { trade.PositionClose(t); Scrivi("news: chiusa posizione " + (attuale > 0 ? "BUY" : "SELL")); }
   if(lato == 0) return;
   if(GuardianoGiornoPct > 0 && GuardianoScattato()) { Scrivi("news: guardiano scattato, non apro"); return; }
   if(!LimitiOk()) { Scrivi("news: limite del giorno o obiettivo, non apro"); return; }
   if(LimitePerditaGiorno > 0 || TotaleAttivo()) { Scrivi("news: posizione senza stop, incompatibile con LimitePerditaGiorno / PerditaMaxTotale: non apro (LottiNFP = 0 su questo conto)"); return; }
   bool ok = lato > 0 ? trade.Buy(LottiNFP, sym, 0.0, 0.0, 0.0, "SR") : trade.Sell(LottiNFP, sym, 0.0, 0.0, 0.0, "SR");
   Scrivi(StringFormat("news: %s %.2f lotti %s %s", lato > 0 ? "BUY" : "SELL", LottiNFP, sym, ok ? "ok" : "RIFIUTATO " + trade.ResultRetcodeDescription()));
  }

//+------------------------------------------------------------------+
void Evento(string riga)
  {
   string c[]; if(StringSplit(riga, ';', c) < 8) return;
   string ev = c[2], id = c[3], sim = c[4];
   int lato = (int)StringToInteger(c[5]);
   double px = StringToDouble(c[6]);
   int q = (int)StringToInteger(c[7]);
   datetime quando = StringToTime(StringSubstr(c[1], 0, 19));
   long ritardo = (long)(TimeGMT() - quando);
   if(ev == "OPEN")
     {
      if(ritardo > MaxRitardoSec) { Scrivi(StringFormat("%s arrivato con %d s di ritardo: saltato", id, ritardo)); return; }
      int i = Trova(id);
      double stopGia = 0, tgtGia = 0;
      if(i >= 0 && !ops[i].aperta && !ops[i].inAttesa) { stopGia = ops[i].futStop; tgtGia = ops[i].futTarget; }   // stop/target arrivati prima dell'entrata
      i = Nuova(id);
      ops[i].sim = sim; ops[i].lato = lato; ops[i].futEntrata = px; ops[i].contratti = q; ops[i].inAttesa = true;
      ops[i].futStop = stopGia; ops[i].futTarget = tgtGia;
      return;
     }
   if(ev == "STOP" || ev == "TGT")
     {
      int i = Trova(id);
      if(i < 0) { i = Nuova(id); ops[i].sim = sim; }
      if(ev == "STOP") ops[i].futStop = px; else ops[i].futTarget = px;
      if(ops[i].aperta) Sposta(i);
      return;
     }
   if(ev == "CLOSE") { Chiudi(id, q); return; }
   if(ev == "NET")   { NewsNetta(sim, lato); return; }
  }

void LeggiFile()
  {
   int h = FileOpen(FileSegnali, FILE_READ | FILE_TXT | FILE_ANSI | FILE_COMMON | FILE_SHARE_READ | FILE_SHARE_WRITE);
   if(h == INVALID_HANDLE) return;
   long dim = (long)FileSize(h);
   if(posFile < 0 || dim < posFile) posFile = (posFile < 0) ? dim : 0;   // primo avvio: salta il vecchio; file ricreato: dall'inizio
   FileSeek(h, posFile, SEEK_SET);
   while(!FileIsEnding(h))
     {
      long inizio = (long)FileTell(h);
      string r = FileReadString(h);
      string c[];
      if(StringSplit(r, ';', c) < 8) { if(FileIsEnding(h)) { posFile = inizio; FileClose(h); return; } continue; }   // riga a meta': riprova dopo
      Evento(r);
     }
   posFile = (long)FileTell(h);
   FileClose(h);
  }

void Controlli()
  {
   MqlDateTime d; TimeCurrent(d); datetime oggi = StringToTime(StringFormat("%04d.%02d.%02d", d.year, d.mon, d.day));
   if(oggi != giornoCorrente) { giornoCorrente = oggi; saldoInizioGiorno = AccountInfoDouble(ACCOUNT_BALANCE); Scrivi(StringFormat("nuovo giorno, saldo %.2f", saldoInizioGiorno)); }
   LimitiOk();   // 08/12: fa scattare limite del giorno e obiettivo anche senza segnali nuovi (13/12: e perdita massima)
   for(int i = ArraySize(ops) - 1; i >= 0; i--)
     {
      if(i >= ArraySize(ops)) continue;   // 08/12: ChiudiPosizioni (limite scattato dentro Apri) puo' svuotare ops durante il giro
      if(ops[i].inAttesa)
        {
         if(ops[i].futStop > 0) Apri(i);
         else if(TimeCurrent() - ops[i].arrivo > AttesaStopSec) { Scrivi(ops[i].id + " nessuno stop dal futures: saltato"); Togli(i); }
        }
      else if(ops[i].aperta)
        {
         ulong t = ops[i].ticket > 0 ? ops[i].ticket : PosizioneDi(ops[i].id);
         if(t == 0 || !PositionSelectByTicket(t)) { Scrivi(ops[i].id + " chiuso su MT5 (stop/target CFD)"); Togli(i); }
        }
      else if(TimeCurrent() - ops[i].arrivo > 600) Togli(i);   // stop/target orfani
     }
  }

int OnInit()
  {
   trade.SetExpertMagicNumber(Magic);
   trade.SetDeviationInPoints(50);
   posFile = -1;
   LeggiFile();   // posiziona alla fine del file: i segnali vecchi non vengono eseguiti
   EventSetMillisecondTimer(200);
   Scrivi(StringFormat("avviato su conto %I64d (%s), rischi %s, NFP %.2f lotti, guardiano %.1f%%",
                       AccountInfoInteger(ACCOUNT_LOGIN), AccountInfoString(ACCOUNT_SERVER), RischiBot, LottiNFP, GuardianoGiornoPct));
   string perche = "";
   if(LimitePerditaGiorno > 0 || TotaleAttivo()) SpazioRischio(perche);
   Scrivi(StringFormat("limite giorno %s, perdita massima %s, obiettivo %s, alla chiusura %s",
                       LimitePerditaGiorno > 0 ? StringFormat("%.0f $", LimitePerditaGiorno) : "spento",
                       TotaleAttivo() ? StringFormat("%.0f $ statica, soglia equity %.0f (%s)", PerditaMaxTotale, SogliaTotale(), perche) : "spento",
                       ObiettivoPct > 0 && SaldoPartenza > 0 ? StringFormat("+%.1f%% su %.0f = %.0f", ObiettivoPct, SaldoPartenza, SaldoPartenza * (1.0 + ObiettivoPct / 100.0)) : "spento",
                       ChiudeTuttoIlConto ? "tutto il conto" : "solo il ponte"));
   if((LimitePerditaGiorno > 0 || TotaleAttivo()) && LottiNFP > 0) Scrivi("ATTENZIONE: LottiNFP > 0 con LimitePerditaGiorno / PerditaMaxTotale: le news (senza stop) non apriranno");
   return INIT_SUCCEEDED;
  }

void OnDeinit(const int reason) { EventKillTimer(); }

void OnTimer()
  {
   if(!Attivo) return;
   LeggiFile();
   Controlli();
  }
//+------------------------------------------------------------------+
