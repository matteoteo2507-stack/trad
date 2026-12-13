# motore_profitto — strategie dei soci in esercizio sulle prop

Strategie che i soci hanno testato e tengono accese sui conti prop. Entrate in `esercizio/` il 23/11 (DECISIONS
2026-11-23); dall'08/12 la configurazione è quella dei soci del 07/12 (ponte NinjaTrader → MT5), adattata al conto
2-Step 15k di Matteo (DECISIONS 2026-12-08).

⚠️ **Il verdetto è dei soci, non di `trad`.** I test e le probabilità di passare la prova scritti nel LEGGIMI sono stime
dei soci su circa un anno di dati: `trad` non li ha verificati e non c'è nessun nullo di confronto. Per la divisione dei
ruoli del 09/11, `trad` fa la teoria e i soci fanno i test. Lo stato vero di un conto si legge in MT5 o su NinjaTrader
(regola 1 di [`esercizio/README.md`](../README.md)), non qui.

## Come funziona (dal 07/12)

```
NinjaTrader, conto simulato Sim101          AddOn PonteMT5.cs              MT5, conto CFD
tick veri dei futures GC / NQ   ──trade──►  scrive ogni evento in    ──►   EA PonteMT5.mq5 apre, sposta e chiude
5 bot aprono trade simulati      simulati   ponte_mt5.csv (cartella        il trade sul CFD: lotti dal rischio %
                                            comune di MT5)                 del bot, stop e target alla stessa distanza
```

I bot **non** fanno trade veri sui futures: il futures serve solo a leggere il flusso degli ordini. Su un conto che non
ammette EA, al posto dell'EA si usa `guardiano_telegram/avvisi_manuali.py`, che manda su Telegram cosa aprire a mano.
Il conto di Matteo ammette gli EA: lì gira l'EA.

## Cosa c'è

| Percorso | Cosa fa | Dove gira |
|---|---|---|
| `ninjatrader/Strategies/OroOrderFlowNT.cs` | oro, GROSSI (scambi grossi netti, filtro POC, 2R) + FADE del range delle 09:30 NY (filtro delta e volatilità) | GC 5 min, Tick Replay, Sim101 |
| `ninjatrader/Strategies/OroSpintaNT.cs` | oro, SPINTA: scambi grossi ≥ 20, z 2,5, stop a metà candela, target 5R, uscita a 60 min, 1 al giorno | stesso grafico GC 5 min |
| `ninjatrader/Strategies/NqGrossiNT.cs` | Nasdaq, scalp sugli scambi grossi (z 4, target 1R, durata massima 30 min) | NQ 3 min, Tick Replay |
| `ninjatrader/Strategies/OroLivelliStopRunNT.cs` | oro, rifiuto di uno stop run vicino a un livello (ieri, notte, value area, IB); **in prova dai soci** | GC 1 min, Tick Replay |
| `ninjatrader/Strategies/PortafoglioIntradayNT.cs` | regole intraday + news NFP; sul CFD le regole sono spente e la NFP è spenta: **non serve caricarla** | — |
| `ninjatrader/AddOns/PonteMT5.cs` | legge gli ordini dei bot sui conti di `ponte_conti.txt` e li scrive in `ponte_mt5.csv`. Solo lettura | NinjaTrader |
| `ninjatrader/AddOns/CuscinettoMP.cs` | rischio ridotto vicino al limite del conto futures Rapid 25k; su Sim101 **spento** ("Usa cuscinetto" NO), ma va compilato perché i bot lo citano | NinjaTrader |
| `ninjatrader/Indicators/*.cs` | solo grafica, nessun ordine | facoltativi |
| `mt5/Experts/PonteMT5.mq5` | esegue sul CFD gli eventi del ponte; dall'08/12 anche limite in dollari e obiettivo (sotto) | MT5 |
| `mt5/Presets/PonteMT5_FN15K.set` | **conto di Matteo** (sotto) | MT5 |
| `mt5/Presets/PonteMT5_CHALLENGE.set`, `_FINANZIATO.set` | preset dei soci (25k, guardiano 2,5%, limite in dollari spento) | — |
| `guardiano_telegram/avvisi_manuali.py` | modo manuale: segnali con lotti, stop e TP su Telegram, nessun ordine | solo senza EA |
| `guardiano_telegram/guardiano_nt.py`, `telegram.py` | avvisi Telegram su NinjaTrader (eventi dei bot, connessione); nessun token incluso | facoltativo |
| `news_eventi.csv` | calendario news (NFP, CPI, FOMC), orari di Atene, **fino al 09/12/2026**; serve solo con la NFP accesa | — |
| `LEGGIMI_pacchetto_2026-12-07.txt` | istruzioni dei soci del 07/12 (rischi, grafici, simulazione) | — |

**Non tenuti** (08/12): l'`.ex5` (si compila da `mt5/Experts/`); la copia di `PortafoglioIntradayNT.cs` del 07/12, che
ha di nuovo i predefiniti di prima del 18/11 (regola 4 accesa, news `"124"`, stop 400): resta la versione del 20/11.
**Tolti** (08/12): l'EA `PortafoglioIntraday.mq5` e i suoi cinque preset (le regole intraday sul CFD sono spente, e
Matteo spegne l'EA sul conto), il LEGGIMI del 22/11 e quello di NinjaTrader del 20/11. Restano nella storia di git
(commit `f1ba08e`).

## Conto 2-Step 15k (MT5)

Dati letti dal terminale il 23/11, in sola lettura: ora del server UTC+2 (Atene), conto hedging, leva effettiva circa
1:25 su oro e indici, simboli `XAUUSD`, `NDX100`, `SPX500`, `GER30`, `USOUSD`.

Il preset `PonteMT5_FN15K` è il CHALLENGE dei soci con queste differenze:

| Parametro | CHALLENGE soci | FN15K | Perché |
|---|---|---|---|
| `RischiBot` | GROSSI e FADE 0,5%, SPINTA e Nasdaq 0,75%, Livelli 0,5% | uguale | % del saldo: su 15k fanno 75 $ e 112,5 $ a trade |
| `LimitePerditaGiorno` | 0 (spento) | **400** | regola di Matteo (sotto) |
| `ChiudeTuttoIlConto` | — | true | il limite vale per tutto il conto |
| `GuardianoGiornoPct` | 2,5 | 0 | sostituito dal limite in dollari: una regola sola |
| `LottiNFP` | 0,10 | 0 | la news non ha stop, quindi non sta nel limite; la NFP oggi è comunque spenta |
| `ObiettivoPct`, `SaldoPartenza` | — | 8, 15000 | chiude e si ferma a fase passata (16.200 $); **8 anche sul conto di fase 2** (1.200 $, Matteo 13/12), 0 sul finanziato |
| `PerditaMaxTotale`, `MargineMaxTotale` | — (0, spento) | 1500, 100 | perdita massima statica della firm, 13.500 $; il ponte si ferma a 13.600 (sotto) |
| `MappaSimboli` petrolio | `USOIL` | `USOUSD` | nome del server FundedNext; il petrolio oggi non opera |

**Regola dei 400 $** (Matteo, 08/12): perdita chiusa di oggi + rischio aperto ≤ 400 $, su tutto il conto, giorno del
server (dalla mezzanotte di Atene).
- *Rischio aperto*: per ogni posizione, la perdita se scatta il suo stop, dal prezzo d'entrata. Uno stop già in pari o
  in guadagno conta 0; il guadagno bloccato non crea spazio, e nemmeno i guadagni chiusi di oggi.
- Un trade nuovo entra con i lotti del suo rischio %; se sfora lo spazio rimasto i lotti si **riducono**, sotto il
  lotto minimo il trade **salta**.
- Se il risultato di oggi (chiuso + aperto) arriva a −400 $, l'EA **chiude tutte le posizioni** e non apre fino al
  giorno dopo. Con gli stop rispettati succede solo per slittamento o salto di prezzo: è la rete di sicurezza.
- Una posizione senza stop sul conto (per esempio aperta a mano) blocca le entrate nuove: il suo rischio non si calcola.

**Perdita massima totale** (13/12; regole del conto lette da Matteo, `esercizio/prop/PROP_FIRM_CRITERIA.md` §3ter):
la firm chiude il conto sotto 13.500 $ (15.000 − 1.500, statica). Il limite dei 400 $ al giorno non basta: quattro
giorni a −400 fanno −1.600.
- Un trade nuovo entra solo se *saldo − rischio aperto − il suo rischio ≥ 13.600 $* (soglia + 100 $ di margine); se
  sfora, i lotti si riducono come per il limite del giorno. Vale il più stretto dei due spazi.
- Se l'equity scende a 13.600 $, l'EA chiude tutte le posizioni e **non apre più**. Al riavvio rifà il controllo:
  sotto la soglia resta fermo.
- I preset dei soci non hanno i due parametri: restano a 0, cioè spenti.
- Dopo l'aggiornamento: ricompilare `PonteMT5.mq5` in MetaEditor, ricaricare il preset `PonteMT5_FN15K` e controllare
  nel log la riga `perdita massima 1500 $ statica, soglia equity 13600`.

## Installazione sul PC di Matteo

NinjaTrader e MT5 devono girare **sullo stesso PC**: il file passa dalla cartella comune di MT5. Niente VPS
MetaQuotes. Il PC resta acceso nelle ore dei bot (08:20-16:00 New York, 14:20-22:00 in Italia).

1. **MT5, prima di tutto:** togliere l'EA `PortafoglioIntraday` dal grafico (decisione dell'08/12).
2. **NinjaTrader:** copiare `Strategies/` e `AddOns/` (e, se servono, `Indicators/`) in
   `Documenti\NinjaTrader 8\bin\Custom\`, poi NinjaScript Editor → F5.
3. Creare `Documenti\NinjaTrader 8\ponte_conti.txt` con una riga: `Sim101`. Se il conto Sim101 non compare: Strumenti →
   Opzioni → Generale → "Multi-fornitore", riavviare, aggiungere la connessione del data feed.
4. Grafici con Tick Replay e strategie sul conto Sim101, "Usa cuscinetto" NO:
   `OroOrderFlowNT` e `OroSpintaNT` su GC 5 min (15 giorni); `NqGrossiNT` su NQ 3 min (15 giorni);
   `OroLivelliStopRunNT` su GC 1 min. **Contratto degli ordini** alla scadenza in corso (MGC 02-27, MNQ 03-27).
5. **MT5:** `PonteMT5.mq5` in `MQL5\Experts\MotoreProfitto`, compilare (F7); `PonteMT5_FN15K.set` in `MQL5\Presets`.
   Trascinare PonteMT5 su **un solo** grafico, Inputs → Carica → `PonteMT5_FN15K`, Algo Trading verde.
6. **Controllo:** nella scheda Esperti di MT5 `PonteMT5: avviato su conto ...` e
   `limite giorno 400 $ (limite 400 - perso oggi 0 - rischio aperto 0 = spazio 400 $), obiettivo +8.0% su 15000 = 16200,
   alla chiusura tutto il conto`; in `Documenti\NinjaTrader 8\ponte_nt.log` la riga `seguo il conto Sim101`.

## Regole

1. **Una sola versione per file.** Un aggiornamento dei soci sostituisce il file qui dopo un `diff`; quello che cambia
   si scrive in `## Aggiornamenti`.
2. **Le strategie non si toccano senza accordo fra i soci** (LEGGIMI). Le impostazioni di un conto stanno in un preset
   con il nome del conto. Eccezione dell'08/12, decisa da Matteo: limite in dollari e obiettivo nell'EA del ponte e
   percorso di riserva nell'AddOn. Non toccano i segnali; nell'EA sono **spenti a 0**, quindi con i preset dei soci
   l'EA fa quello che faceva. Da comunicare ai soci.
3. **Repo pubblico**: niente nomi, numeri di conto, token o percorsi personali, nemmeno nei LEGGIMI.
4. **Magic number** dell'EA: 990200. Con `ChiudeTuttoIlConto` = true, il limite chiude anche le posizioni di altri EA o
   aperte a mano.

## Come si rompe

- **`ponte_conti.txt` mancante o in un'altra cartella**: l'AddOn non segue nessun conto e MT5 non riceve niente. Dall'08/12
  lo dice nell'Output di NinjaTrader e nel log (`NESSUN CONTO da seguire`). La cartella è `D:\motore_profitto\ponte\`
  se esiste, altrimenti `Documenti\NinjaTrader 8\`.
- **NinjaTrader chiuso o disconnesso con un trade aperto**: sul CFD restano stop e target, ma non arrivano le uscite a
  tempo dei bot (13:30 NY, 60 o 30 minuti) né le chiusure. La posizione resta aperta finché tocca stop o target.
- **MT5 chiuso mentre i bot lavorano**: gli eventi persi non tornano. Le entrate arrivate con più di 20 s di ritardo si
  saltano; alla riapertura l'EA riparte dalla fine del file.
- **Prezzi diversi fra futures e CFD**: stop e target stanno alla stessa distanza, ma il CFD può toccare lo stop quando
  il futures non lo tocca, e viceversa. Lo spread di `XAUUSD` su FundedNext è più largo (mediana 0,38 $, misurata
  02-04/12) di quello dei test dei soci.
- **Lo stato di Sim101 filtra i segnali**: dopo due perdite di fila (anche di SPINTA) i bot dell'oro dimezzano, dopo due
  perdite nel giorno si fermano, e il loro guardiano (400-490 $) misura l'equity di Sim101. Il conto CFD riceve i
  segnali filtrati dalla storia del conto simulato.
- **Il limite di 400 $ non è garantito al centesimo**: lo slittamento sugli stop e le commissioni di chiusura non sono
  nel rischio aperto.
- **Scadenza dei futures**: grafico e "Contratto per gli ordini" vanno aggiornati a ogni rollover.
- **`news_eventi.csv`** finisce il 09/12/2026: serve solo se si riaccende la NFP.

## Aggiornamenti

| Data | Cosa | Da dove |
|---|---|---|
| 2026-11-23 | ingresso: EA MT5 del 20/11, bot NinjaTrader del 20/11, preset `BIL_FN15K` | pacchetti dei soci del 20/11 e del 22/11 |
| 2026-12-08 | configurazione del 07/12: ponte NinjaTrader → MT5 (`PonteMT5.cs`, `PonteMT5.mq5`, preset dei soci), bot nuovi `NqGrossiNT` e `OroLivelliStopRunNT`, `avvisi_manuali.py`; `OroSpintaNT` con z 2,5 (era 2,75) e target 5R (era 4R); `CuscinettoMP` con riferimento 1.250 $ (era 1.000) e minimo 25% (era 35%); `OroOrderFlowNT` e `telegram.py` identici. Adattamento al 15k: preset `PonteMT5_FN15K`, limite di 400 $ e obiettivo nell'EA, percorso di riserva nell'AddOn. EA `PortafoglioIntraday` tolto | pacchetto dei soci del 07/12 (`decisioni/Da distillare/Soci2/`) |
