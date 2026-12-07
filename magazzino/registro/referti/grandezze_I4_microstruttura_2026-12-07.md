---
titolo: "I4 Microstruttura: classe, grandezze, dati e potenza (passo 1)"
data: 2026-12-07
tipo: controllo
stato: quarantena
---

# I4 — classe prima dei candidati, "stessa grandezza = stessa famiglia", dati e potenza

Passo 1 della riga I4 del [backlog §I](../../../decisioni/BACKLOG_RICERCA.md), sul modello del
[controllo di I3](grandezze_I3_struttura_2026-11-21.md) (procedura di [LIFECYCLE §8ter](../../../motore/metodo/STRATEGY_LIFECYCLE.md)).
Letti prima: le voci di DECISIONS dal 2026-11-29 (6) al 2026-12-05; il contatore e la vista `--spazio`
(`python -m motore.core.trial_ledger`, aggiornato 2026-12-05); il modulo 09 §1-§5; il modulo 10 §2; LIFECYCLE §3 e
§8ter; il [README dei dati](../../../motore/data/README.md); il [catalogo del 27/11](catalogo_risorse_2026-11-27.md).

**Cosa si e' calcolato sui dati: solo struttura** (conteggi, orari, identita' fra colonne, §5). Nessun rendimento,
nessuna statistica di prezzo, nessuna relazione fra volume o flusso e un bersaglio: **0 trial**, nessun dato gia' visto
in piu' per nessuna famiglia. I numeri della potenza (§7) dipendono solo dai conteggi.

## 1. La classe prima dei candidati (modulo 09 §4)

"Microstruttura" non e' una proprieta': e' un insieme di dati. Le proprieta' che i dati in casa permettono di leggere
sono quattro. Per ognuna: cosa misura, classe e chi paga, perche' persisterebbe, benchmark senza parametri.

| proprieta' | cosa misura | classe e chi paga (09 §1-§2) | perche' persiste (limite all'arbitraggio) | benchmark senza parametri |
|---|---|---|---|---|
| **volume** (contratti scambiati) | attivita' | **nessuna**: misura di attivita', come la volatilita' e' una misura di rischio (10 §2 riga 3) | — | volume dello stesso minuto della sessione precedente (persistenza) |
| **volume aggressivo** (acquisti e vendite a mercato, separati) | chi chiede immediatezza | **2-3**: chi compra o vende a mercato paga lo spread a chi fornisce liquidita' (lo stesso "chi paga" del modulo 10 §2 riga 2) | chi fornisce liquidita' porta rischio di inventario e **selezione avversa**; per incassare il compenso servono ordini limite, cioe' coda e latenza (modulo 02 §4) | per il rendimento futuro: **zero** (martingala); per il segno: moneta |
| **delta** (acquisti − vendite aggressive) | pressione netta dal lato di chi chiede liquidita' | due meccanismi opposti. **Pressione che rientra**: come sopra, 2-3, chi chiede immediatezza paga. **Flusso informato che continua**: 4 (paga chi e' meno informato) o 5 (chi arriva dopo) | per la 4-5: chi segue il flusso gareggia sulla velocita'; "per un retail quasi sempre perse in partenza" (09 §2) | zero (martingala) |
| **sbilanciamento** (delta / volume) | come il delta, scalato per l'attivita' | come il delta | come il delta | come il delta |

Lo **sbilanciamento del book** (OFI di Cont-Kukanov-Stoikov 2014, code del book di Gould-Bonart) e l'**assorbimento**
(volume aggressivo senza movimento contro ordini fermi) richiedono il book: con queste barre non si leggono (§3, riga 8).

**La domanda 1 del modulo 09 ha una risposta solo per il flusso firmato** (volume aggressivo, delta,
sbilanciamento), e ha due rami: il compenso di chi fornisce liquidita' (classe 2-3) e il flusso informato (classe 4-5).
Il volume senza segno, come la volatilita', e' una misura senza "chi paga".

## 2. Le due letture e una divergenza

Regola: LIFECYCLE §3 ("Come si legge stessa grandezza"), ingresso e bersaglio, entrambe prima di aprire una famiglia.

**Divergenza 1: il delta sta nella grandezza "volume".** Il modulo 10 §2 (riga 4) mette il delta fra gli indicatori di
**volume**, insieme a OBV, VWAP e Volume Profile, e nel contatore `volume` e' una grandezza di `livelli` (CLOSED). Per
**ingresso**, quindi, ogni lavoro sul delta condividerebbe la grandezza di `livelli` e sarebbe una riapertura o una
famiglia parente. Per **bersaglio** no: `livelli` misura la reazione del prezzo a una **zona di prezzo** (POC, VAH, VAL,
VWAP, con il solo volume senza segno, come volume di tick); il delta non definisce zone. E sui CFD il lato
dell'aggressore non esiste: nessuna famiglia ha mai letto un flusso firmato (§4). Le due letture **divergono**, quindi
**decide Matteo** (D2).

**Divergenza 2: stessa teoria, grandezza nuova.** Il ramo "pressione che rientra" ha lo stesso meccanismo della
grandezza `spostamento_media` (modulo 10 §2 riga 2: "il ritorno di breve e' il compenso per chi fornisce liquidita'";
famiglie `meanrev_vol`, `meanrev_kichev`, `mr_indici_rsi2`, tutte CLOSED). La regola "stessa teoria = stessa famiglia"
(LIFECYCLE §3, DECISIONS 2026-10-25 (8)) e "stessa grandezza = stessa famiglia" danno esiti diversi: e' il caso del
"contrasto con la grandezza", che **decide Matteo caso per caso** in DECISIONS (primo caso il GEX, 2026-11-24 (7)). Il
divieto di `mr_indici_rsi2` ("un altro oscillatore di spostamento dalla media sugli stessi indici") riguarda gli
oscillatori sul prezzo: il delta non lo e', ma il bersaglio (il rientro del prezzo) e' lo stesso.

## 3. Candidato per candidato

| # | candidato | ingresso | bersaglio | esito |
|---|---|---|---|---|
| 1 | volume (o flusso) come previsore della varianza realizzata (relazione volume-volatilita', modelli a miscela di distribuzioni) | volume | **varianza** | **`volatilita`**, per bersaglio (§3, grandezze composte: cambia la parte di varianza). La famiglia e' **ferma** (DECISIONS 2026-11-29 (2)), e l'anno di futures e' riservato alla volatilita' come conferma su strumenti nuovi (DECISIONS 2026-11-11). Fuori da I4 |
| 2 | Volume Profile (POC, VAH, VAL, HVN, LVN), VWAP e VWAP ancorato sui futures | volume per prezzo | reazione del prezzo a una zona | **`livelli`**, riapertura (§7a). Il low volume node coi futures e' gia' una condizione di riapertura con `dati: ["G10"]` (DECISIONS 2026-12-05), con i divieti `non_riaprono`; prima del 2027-Q1 non si pre-registra. Fuori da I4 |
| 3 | flusso nell'ultima mezz'ora (coperture di gamma) | tempo, flusso | rendimento dell'ultima mezz'ora | **`momentum_ultima_mezzora`**, riapertura, con le sue condizioni (motivo dichiarato prima per cui il CFD nasconde l'effetto; solo i mesi dopo il 2026-10-09). Potenza al §7: fuori scala. Fuori da I4 |
| 4 | delta o sbilanciamento → rendimento futuro, **rientro** | flusso firmato | rendimento (direzione) | **previsione di rendimento: una strategia**, come l'anticipo fra asset di I3 (riga 10), sul binario `strategie` nel contatore unico. Entra solo con una fonte da `_INTAKE.md` o dall'hub con la scheda d'ingresso (LIFECYCLE §8); quota esterne 2026-Q4 piena (contatore letto il 07/12: 3 di 2-3). Famiglia: divergenze 1 e 2, D2-D3 |
| 5 | delta o sbilanciamento → rendimento futuro, **continuazione** (flusso informato) | flusso firmato | rendimento (direzione) | come 4; per bersaglio parente di `tendenza`. Classe 4-5: a orizzonti di minuti e' la gara sulla velocita' che il modulo 09 §3 (riga 5) da' "fuori portata" |
| 6 | impatto di prezzo e liquidita' (lambda di Kyle dal delta, illiquidita' di Amihud) come proprieta' di uno strumento | flusso firmato, volume | costo d'esecuzione | **candidato di strumento, ma composto**: l'impatto si muove con σ/volume, quindi prevederlo e' in gran parte prevedere varianza e volume. Con la regola delle grandezze composte servirebbe un ingresso fisso di varianza: e' la costruzione su cui I3 si e' fermata (N1 RIFIUTA: il bersaglio standardizzato con l'EWMA non separa la parte nuova dall'errore dell'EWMA, DECISIONS 2026-11-29 (7)). In piu' i dati non hanno bid e ask: il costo che pagano i soci (spread e commissioni) non si misura qui |
| 7 | previsione del volume intraday (per eseguire a VWAP) | volume | volume | **candidato di strumento** su una grandezza misurabile: bersaglio nuovo, ingresso `volume` (divergenza come la 1). Classe nessuna. La forma a U del volume e la sua persistenza sono fatti noti (Checklist 5: conoscenza da memoria, poca informazione nuova); serve a chi esegue ordini grandi, non a ordini da pochi contratti. La ricerca e' generale (DECISIONS 2026-11-10), quindi questo non la esclude; pesa sul valore dell'informazione |
| 8 | OFI, code del book, assorbimento, spoofing, muri di ordini | book | vari | **non leggibile**: serve il book, riga **G7**, da comprare coi payout. Resta bloccata la parte "book" della riga D1 del backlog |
| 9 | grandi ordini (`grandi_ordini_*`) | ? | ? | **non falsificabile finche' non si sa cosa sono**: oggi e' verificato solo che sono un **sottoinsieme** del volume aggressivo (§5); soglia e unita' da chiarire coi soci (README dei dati). In barre a 1 minuto non si distingue un blocco da una raffica di ordini piccoli |
| 10 | volume di tick del CFD come proxy del volume vero | volume di tick, volume | volume | **controllo di dati, non una famiglia**: nessuna previsione, nessun rendimento. Direbbe quanto valgono le avvertenze di `livelli` v2 (volume di tick, DECISIONS 2026-07-07) e del gate del B3 (§8.1). D4 |

**Fuori da I4 anche:** il volume che si muove insieme fra asset (I3 lo aveva girato a I4: e' la riga 1 o la 7 su piu'
contratti, senza grandezza propria); OBV e MFI (volume con il segno del prezzo, non dell'aggressore: grandezza `volume`
per ingresso e direzione per bersaglio, come la riga 4).

## 4. Cosa esiste gia' sulla stessa grandezza

**Misure gia' calcolate** (dati gia' visti, da elencare in una pre-registrazione):

| misura | dati | dove |
|---|---|---|
| reazione del prezzo a POC, VAH, VAL, VWAP, VWAP ancorato: 0 celle su 48 | volume di tick, 16 asset | DECISIONS 2026-07-07, `LEVEL_RESEARCH_PREREGISTRATION.md` |
| correlazione fra volume e rendimento assoluto (gate di usabilita'): 10 strumenti su 27 sotto 0,15 | Dukascopy D1, volume di tick e volumi dei CFD | [B3 §8.1](../documenti/B3_EXTENSION_STRUCTURE_PROTOCOL.md), DECISIONS 2026-09-21 (3) |
| identita' `volume` = acquisti + vendite aggressive e `delta` = acquisti − vendite (100% delle barre), precisione dei prezzi, scalini ai cambi di contratto | futures 1m, l'anno intero | README dei dati, controlli dell'11/11 |

La seconda e' la relazione della riga 1 (volume e volatilita') su un altro dato. **Sul flusso firmato non esiste nessuna
misura**: la tabella non ha righe con il lato dell'aggressore.

**Usi senza proprieta' misurata:** il volume di tick come colonna `volume` dei CSV di MT5 (`LEVEL_RESEARCH_PREREGISTRATION.md`,
`magazzino/registro/codice/data/README.md`); il modulo 02 §3 come teoria degli strumenti di order flow, da fonti
YouTube senza misura; fra i 12 video del funnel Chart Fanatics "non testabili con i nostri dati" ci sono quelli che poggiano sull'order flow
(tick e book; gli altri sulle small cap USA, DECISIONS 2026-08-22).

## 5. Dati: verifica del 07/12

Script di sola struttura (nessun rendimento), lanciato sugli otto file di `motore/data/prezzi/futures_1m/`. Risultati,
con data 07/12:

| controllo | esito |
|---|---|
| **fuso** | ora di New York con i cambi d'ora: la pausa delle 17:00-17:59 e' assente in tutti i cinque periodi fra i cambi d'ora USA (08/03, 01/11) ed europei (29/03, 25/10), senza spostarsi |
| **etichetta della barra** | **ora d'inizio**: esiste la barra delle 18:00 e non quella delle 17:00, quindi la barra 16:59 copre 16:59-17:00 |
| **sessioni** | 254-257 sessioni CME per file (sessione che inizia alle 18:00 del giorno prima); domenica dalle 18:00, venerdi' fino alle 16:59 |
| **minuti senza scambi** | **non hanno la barra** (volume minimo 1, nessuno zero): salti di 2-5 minuti da 12 (ES) a 8.305 (SI). Un loader deve reindicizzare a minuti completi con volume zero, non interpolare |
| **unita'** | volumi interi in tutte le colonne (contratti, **dedotto**: il file non lo scrive) |
| **identita'** | `volume` = acquisti + vendite aggressive e `delta` = acquisti − vendite nel 100% delle barre (come l'11/11) |
| **grandi ordini** | `grandi_ordini_acquisto` ≤ acquisti aggressivi e `grandi_ordini_vendita` ≤ vendite aggressive nel 100% delle barre: un sottoinsieme del volume aggressivo; zero nel 56% (ES) - 91% (SI, 6E) delle barre |
| **finestra** | 2025-11-13/14 → 2026-11-09/11; **dopo il 2026-10-09** (fine della finestra vista da `momentum_ultima_mezzora`): **21-23 sessioni** |

Restano dal README dell'11/11: serie **non aggiustate** ai cambi di contratto (il rendimento a cavallo si toglie nel
loader, una volta sola); prezzi di **6E inutilizzabili** (il flusso no); settembre e CL, SI, YM, RTY non verificati
sui cambi di contratto. Non risolvibile dai file: **come** e' classificato l'aggressore (regola del tick o lato
dichiarato dalla borsa). Cambia il significato del delta, ed e' da chiedere ai soci con la fonte.

## 6. Licenze

Fonte e licenza dei file sono **da chiarire con i soci** (README, DECISIONS 2026-12-05 punto 1). Il testo CME alla
lettera ([catalogo](catalogo_risorse_2026-11-27.md), sezione finale, Comet 28/11, in quarantena) dice:
- per un abbonato non professionale l'uso e' "solely for the Subscriber's personal or private use" (Schedule 5 §8.2);
- niente ridistribuzione fuori dal Subscriber Group (§3.2);
- unita' di conto il dispositivo (Information Policies §1.1);
- l'avviso sul sito vieta l'uso con machine learning e IA (§7.1(c)). Se valga anche per il feed e' la domanda (4)
  ancora aperta alla CME.

**Lettura** (in quarantena, non e' un parere legale). Se i file vengono dall'abbonamento non professionale di un
socio, l'uso da parte di Matteo (un'altra persona), l'analisi fatta da Claude e la pubblicazione di risultati derivati
nel repo pubblico possono non essere coperti. E' la conclusione prudente del catalogo: ogni socio studia sul proprio
abbonamento, e lo storico condiviso si compra da un fornitore con licenza propria. I controlli dell'11/11 e di oggi
hanno lo stesso uso. **Prima del passo 2 serve la risposta** (D1). Lo storico da comprare (G10) dovrebbe portare il
**lato dell'aggressore** per il flusso firmato: barre OHLCV senza lato non bastano. Il catalogo nomina gli schemi di
Databento "da OHLCV a MBO": quale schema porta il lato e con che licenza e' da verificare alla cassa.

## 7. Potenza prima di raccogliere

MDE con fattore 2,80 (bilaterale al 5%, potenza 80%, [[feedback_potenza_prima_di_raccogliere]]) su osservazioni
indipendenti, da conteggi soli: **255 sessioni** per contratto (§5). Per una correlazione fra un previsore e il
bersaglio dell'intervallo dopo:

| orizzonte | n per contratto in un anno | MDE di ρ |
|---|---|---|
| giornaliero | 255 | **0,175** |
| orario | ≈ 5.865 | 0,037 |
| 5 minuti | ≈ 70.000 | 0,011 |
| 1 minuto | ≈ 345.000 | 0,005 |

Gli otto contratti non sono otto campioni: ES, NQ, YM e RTY sono quasi un indice solo, e GC e SI si muovono insieme
(quanto, non e' misurato: sarebbe un dato visto). Mettere insieme i contratti abbassa l'MDE di **meno** di √8.

**Lettura per ramo:**
- **Orizzonte giornaliero (classi 2-4, flusso → rendimento del giorno dopo):** un anno da' MDE ρ ≈ 0,18 per contratto,
  cioe' Sharpe annuo di **2,80** per una regola giornaliera. Il modulo 09 (domanda 7) chiede la potenza sull'effetto
  pubblicato e sulla sua meta': **nessun effetto pubblicato sui futures CME** e' stato trovato ("repliche di OFI e
  squilibrio delle code su futures CME" fra i non trovati del catalogo del 27/11). **Fuori scala** con un anno; servono
  anni di flusso firmato (G10 con il lato dell'aggressore).
- **Orizzonti intraday (classe 4-5):** la statistica c'e' (ρ di 0,005-0,04 visibili), ma un effetto visibile non e'
  un effetto ottenibile. Per una regola serve ρ·σ_h ≥ costo per operazione, cioe' ρ ≥ c/σ_h. Su ES il costo minimo e'
  di un tick fra entrata e uscita a mercato, piu' le commissioni. σ_h non e' misurato qui: sull'anno dei futures
  sarebbe un dato della volatilita', che lo riserva (riga 1 del §3); al passo 2 andrebbe preso dallo sviluppo dei
  CFD. A questi orizzonti la classe e' la 5 (gara sulla velocita'), che il modulo 09 §3 da' fuori portata. I fill a
  barre da un minuto non sono ottenibili per un ordine limite (modulo 02 §4).
- **Riapertura di `momentum_ultima_mezzora` (riga 3):** nuove solo **21-23 sessioni** (dopo il 2026-10-09): MDE di ρ
  0,61, Sharpe annuo MDE ≈ **9,7**. Lo Sharpe pubblicato sui futures azionari e' 1,73 (Baltussen et al. 2021, Tab. 6,
  [modulo 10 §2](../../fondamenti_tecnici/10_indicatori_tecnici/principles.md)): servono **≈ 2,6 anni** di dati nuovi
  per vederlo intero, **≈ 10,5** per la meta'. Con l'anno in casa questa riapertura e' **fuori scala**. E' una nota
  per la sua pre-registrazione, non una scelta di I4.
- **Strumenti delle righe 6-7 (impatto, previsione del volume):** l'MDE si scrive sulla perdita del passo 2, che non
  c'e' ancora. Con decine di migliaia di intervalli per contratto la potenza statistica non e' il collo di bottiglia;
  lo sono la separazione dalla varianza (riga 6) e il valore dell'informazione (riga 7).

## 8. Esito proposto

**Sul binario strumenti, I4 non ha una famiglia pronta da aprire con i dati in casa.** Si chiude il passo 1 **a 0 trial**
come I2, con lo smistamento sotto. **Non e' un verdetto sulla microstruttura**: nessuna proprieta' e' stata misurata.
- righe 1, 2, 3 → famiglie esistenti (`volatilita` ferma, `livelli` e `momentum_ultima_mezzora` con le condizioni di
  riapertura gia' scritte); per la 3 l'anno in casa e' fuori scala (§7);
- righe 4-5 (flusso firmato → rendimento) → **strategie**, non strumenti; l'unica proprieta' con un "chi paga" scritto,
  ma fuori scala a orizzonte giornaliero con un anno, e classe 5 a orizzonte intraday. Entrano solo con una fonte e una
  quota (2027-Q1 al piu' presto) e con il lato dell'aggressore su piu' anni;
- riga 6 (impatto) → **parcheggiata**: la parte nuova non si separa dalla varianza senza la costruzione che ha fermato
  I3; serve un disegno che la separi, scritto prima;
- riga 7 (previsione del volume) → **candidato di strumento possibile**, l'unico misurabile oggi con potenza; poco
  valore d'informazione (fatto noto) e nessun "chi paga". **Si apre solo se Matteo la vuole** (D3);
- righe 8-9 → bloccate dai dati (book, G7) o dalla definizione (grandi ordini);
- riga 10 → controllo di dati da fare, se Matteo lo vuole (D4).

Che cosa riaprirebbe I4 sul binario strumenti: il book (G7) per OFI e code; il flusso firmato su piu' anni (G10 con il
lato dell'aggressore); un disegno che separi l'impatto dalla varianza.

## 9. Decisioni per Matteo

- **D1 — Licenza prima del passo 2.** Chiedere ai soci da dove vengono i file e con quale abbonamento. Se e' un
  abbonamento non professionale personale, nessun calcolo oltre la qualita' fino a una licenza che copra Matteo (o un
  acquisto G10). I risultati derivati non vanno nel repo pubblico finche' la domanda e' aperta.
- **D2 — Grandezza del flusso firmato.** Due proposte:
  (a) separare nel contatore `flusso` (volume aggressivo, delta, sbilanciamento) da `volume` (senza segno), perche'
  le due letture divergono (§2, divergenza 1);
  (b) lasciarlo in `volume`: allora ogni lavoro sul delta e' parente o riapertura di `livelli`.
  E' un cambio del codice del contatore (`GRANDEZZE`) e del modulo 10 §2: **si fa solo quando una famiglia lo usa**,
  non ora.
- **D3 — Chiusura del passo 1 a 0 trial** come proposto al §8, oppure apertura della **previsione del volume
  intraday** (riga 7) come strumento, sapendo che misura un fatto noto. Il contrasto teoria-grandezza del ramo
  "rientro" (§2, divergenza 2) si decide solo se una fonte lo porta all'intake.
- **D4 — Controllo del volume di tick** (riga 10): volume di tick dei CFD contro il volume dei futures sugli stessi
  minuti, per SPX500 e oro. 0 trial, nessun rendimento; dopo D1. L'uso si dichiara prima: aggiorna le avvertenze di
  `livelli` v2 e del B3, e **non riapre ne' chiude nulla**.

## 10. Debito di protocollo emerso

1. Il modulo 10 §2 mette il delta nella grandezza `volume` senza distinguere il segno dell'aggressore (D2).
2. La regola del confine per le grandezze composte (LIFECYCLE §3) e' scritta per un prodotto (covarianza = ρ·σ·σ).
   L'impatto e' un rapporto con la varianza e con il volume: la regola non dice come si fissa un ingresso quando la
   parte da tenere ferma e' un denominatore.
3. Nessuna regola dice cosa fare quando la licenza di un dato in casa non e' chiarita: il README lo segna, ma nessun
   gate ferma un calcolo.
