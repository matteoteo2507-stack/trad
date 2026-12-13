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
| **volume aggressivo** (acquisti e vendite a mercato, separati) | chi chiede immediatezza | e' una **misura**, non una proprieta' prevista: la classe sta nel bersaglio che le si attacca (righe sotto) | — | — (si sceglie col bersaglio) |
| **delta** (acquisti − vendite aggressive) → rendimento futuro | pressione netta dal lato di chi chiede liquidita' | due meccanismi opposti. **Pressione che rientra**: 2-3, chi compra o vende a mercato paga lo spread e il rientro a chi fornisce liquidita' (lo stesso "chi paga" del modulo 10 §2 riga 2); chi la fornisce porta rischio di inventario e **selezione avversa**, e per incassare servono ordini limite, cioe' coda e latenza (modulo 02 §4). **Flusso informato che continua**: 4 (paga chi e' meno informato) o 5 (chi arriva dopo) | per la 4-5: chi segue il flusso gareggia sulla velocita'; "per un retail quasi sempre perse in partenza" (09 §2) | zero (martingala) |
| **sbilanciamento** (delta / volume) | come il delta, scalato per l'attivita' | come il delta | come il delta | come il delta |

Lo **sbilanciamento del book** (OFI di Cont-Kukanov-Stoikov 2014, code del book di Gould-Bonart) e l'**assorbimento**
(volume aggressivo senza movimento contro ordini fermi) richiedono il book: con queste barre non si leggono (§3, riga 8).

**La domanda 1 del modulo 09 ha una risposta solo per il flusso firmato** (volume aggressivo, delta,
sbilanciamento), e ha due rami: il compenso di chi fornisce liquidita' (classe 2-3) e il flusso informato (classe 4-5).
Il volume senza segno, come la volatilita', e' una misura senza "chi paga".

**Domande 4-6 e 8 del modulo 09 §4, solo per il flusso firmato.** Dove si vede (4): sui futures, dove esiste il lato
dell'aggressore; sui CFD no. Forma (5): a orizzonti di minuti molti piccoli esiti, dominati dal costo per operazione.
Accessibilita' (6): **sui futures si'** (i soci lo leggono e lo operano su MGC con NinjaTrader e Tick Replay, §4);
**sui CFD no** (solo volume di tick, senza lato). Dove muore (8): se il flusso non anticipa il prezzo oltre il costo di
un tick, il ramo della continuazione non c'e'; se dopo uno sbilanciamento il prezzo non rientra, non c'e' quello del
rientro. Per una chiusura al passo 1 basta; per un'apertura andrebbero scritte per intero.

## 2. Le due letture e una divergenza

Regola: LIFECYCLE §3 ("Come si legge stessa grandezza"), ingresso e bersaglio, entrambe prima di aprire una famiglia.

**Divergenza 1: il delta sta nella grandezza "volume".** Il modulo 10 §2 (riga 4) mette il delta fra gli indicatori di
**volume**, insieme a OBV, VWAP e Volume Profile, e nel contatore `volume` e' una grandezza di `livelli` (CLOSED). Per
**ingresso**, quindi, ogni lavoro sul delta condividerebbe la grandezza di `livelli` e sarebbe una riapertura o una
famiglia parente. Per **bersaglio** no: `livelli` misura la reazione del prezzo a una **zona di prezzo** (POC, VAH, VAL,
VWAP, con il solo volume senza segno, come volume di tick); il delta non definisce zone. E sui CFD il lato
dell'aggressore non esiste: nessuna famiglia ha mai letto un flusso firmato (§4). Le due letture **divergono**, quindi
**decide Matteo** (D2).

**Divergenza 2: ingresso nuovo, teoria e bersaglio di `spostamento_media`.** Il ramo "pressione che rientra" ha lo
stesso meccanismo (modulo 10 §2 riga 2: "il ritorno di breve e' il compenso per chi fornisce liquidita'"; famiglie
`meanrev_vol`, `meanrev_kichev`, `mr_indici_rsi2`, tutte CLOSED) e lo **stesso bersaglio**, il rientro del prezzo. Per
teoria (DECISIONS 2026-10-25 (8)) e per bersaglio porta a `spostamento_media`; diverge solo l'**ingresso** (flusso
firmato, non un oscillatore sul prezzo). Non e' quindi il "contrasto con la grandezza" del §3 (stessa teoria,
proprieta' prevista **diversa**, primo caso il GEX, 2026-11-24 (7)), ma il caso ingresso contro bersaglio. L'unico precedente, l'ADX del 21/11, e' andato **per ingresso**: e' rimasto nella
tendenza perche' la regola dell'08/10 lo nomina nella grandezza 1, come scelta prudente di non aprire una famiglia
nuova (opzione A, [controllo di I2](grandezze_I2_regimi_2026-11-20.md) D1, DECISIONS 2026-11-21). Qui la lettura
prudente non e' univoca: per ingresso il caso porta a `volume` (cioe' a `livelli`) o a una grandezza nuova (D2), per
teoria e bersaglio a `spostamento_media`. Le letture divergono e **decide Matteo** (D2). Il divieto di
`mr_indici_rsi2` ("un altro oscillatore di spostamento dalla media sugli stessi indici") riguarda gli oscillatori sul
prezzo: alla lettera non copre il delta.

**Divergenza 3: flusso come filtro.** Un filtro di flusso o di volume su una regola esistente non e' una famiglia
nuova (§3, riga 11): per LIFECYCLE §3 ("aggiunta di un filtro") e DECISIONS 2026-11-24 (7) un filtro su una famiglia
CLOSED e' una **riapertura** di quella famiglia, sul binario strategie. Vale qualunque cosa si decida in D2: una grandezza
`flusso` separata non rende "ORB + delta" una famiglia nuova.

## 3. Candidato per candidato

| # | candidato | ingresso | bersaglio | esito |
|---|---|---|---|---|
| 1 | volume (o flusso) come previsore della varianza realizzata (relazione volume-volatilita', modelli a miscela di distribuzioni) | volume | **varianza** | le letture **divergono**: per ingresso `volume` (grandezza di `livelli`), per bersaglio `volatilita`. Fuori da I4 in entrambi i casi; per bersaglio va in **`volatilita`**, che e' **ferma** (DECISIONS 2026-11-29 (2)). L'anno di futures sta **per intero dentro il blocco di holdout sigillato** di `volatilita` (DECISIONS 2026-11-11): e' un **sigillo**, cioe' una regola di protezione (P6 del §8ter), non una scelta; nessuna grandezza di varianza si calcola su quell'anno, ne' in I4 ne' nei controlli D3-D4 |
| 2 | Volume Profile (POC, VAH, VAL, HVN, LVN), VWAP e VWAP ancorato sui futures | volume per prezzo | reazione del prezzo a una zona | **`livelli`**, riapertura (§7a). Il low volume node coi futures e' gia' una condizione di riapertura con `dati: ["G10"]` (DECISIONS 2026-12-05), con i divieti `non_riaprono`; prima del 2027-Q1 non si pre-registra. Attenzione: i soci hanno gia' guardato i livelli classici sull'oro su un anno (§4). Fuori da I4 |
| 3 | flusso nell'ultima mezz'ora (coperture di gamma) | tempo, flusso | rendimento dell'ultima mezz'ora | **`momentum_ultima_mezzora`**, riapertura, con le sue condizioni (motivo dichiarato prima per cui il CFD nasconde l'effetto; solo i mesi dopo il 2026-10-09). Potenza al §7: fuori scala. Fuori da I4 |
| 4 | delta o sbilanciamento → rendimento futuro, **rientro** | flusso firmato | rendimento (direzione) | **previsione di rendimento: una strategia**, come l'anticipo fra asset di I3 (riga 10), sul binario `strategie` nel contatore unico. Entra solo con una fonte da `_INTAKE.md` o dall'hub con la scheda d'ingresso (LIFECYCLE §8); quota esterne 2026-Q4 piena (contatore letto il 07/12: 3 di 2-3), quota hub 2026-Q4 libera (0 di 1). Sull'oro l'anno dei soci e' **dato di scoperta** (§4). Famiglia: divergenze 1 e 2, D2-D3 |
| 5 | delta o sbilanciamento → rendimento futuro, **continuazione** (flusso informato) | flusso firmato | rendimento (direzione) | come 4. Le letture **divergono**: per bersaglio (rendimento futuro, continuazione) sarebbe una variante di `tendenza` (§3: stesso bersaglio = variante), per ingresso e' flusso; decide Matteo (D2). GROSSI e SPINTA dei soci sono di questo tipo (§4). Classe 4-5: a orizzonti di minuti e' la gara sulla velocita' che il modulo 09 §3 (riga 5) da' "fuori portata" |
| 6 | impatto di prezzo e liquidita' (lambda di Kyle dal delta, illiquidita' di Amihud: nomi da memoria, quarantena) come proprieta' di uno strumento | flusso firmato, volume | costo d'esecuzione | **candidato di strumento, ma composto**: l'impatto si muove con σ/volume (da memoria, quarantena), quindi prevederlo e' in gran parte prevedere varianza e volume. Con la regola delle grandezze composte servirebbe un ingresso fisso di varianza: e' la costruzione su cui I3 si e' fermata (N1 RIFIUTA: il bersaglio standardizzato con l'EWMA non separa la parte nuova dall'errore dell'EWMA, DECISIONS 2026-11-29 (7)). In piu' i dati non hanno bid e ask: il costo che pagano i soci (spread e commissioni) non si misura qui |
| 7 | previsione del volume intraday (per eseguire a VWAP) | volume | volume | **candidato di strumento** su una grandezza misurabile: bersaglio nuovo, ingresso `volume` (divergenza come la 1). Classe nessuna. La forma a U del volume e la sua persistenza sono fatti noti (Checklist 5: conoscenza da memoria, poca informazione nuova); serve a chi esegue ordini grandi, non a ordini da pochi contratti. La ricerca e' generale (DECISIONS 2026-11-10), quindi questo non la esclude; pesa sul valore dell'informazione |
| 8 | OFI, code del book, assorbimento, spoofing, muri di ordini | book | vari | **non leggibile**: serve il book, riga **G7**, da comprare coi payout. Resta bloccata la parte "book" della riga D1 del backlog |
| 9 | grandi ordini (`grandi_ordini_*`) | ? | ? | **non falsificabile finche' non si sa cosa sono**: oggi e' verificato solo che sono un **sottoinsieme** del volume aggressivo (§5); soglia e unita' da chiarire coi soci (README dei dati). Il minimo non nullo cambia per contratto (GC 6, ES 7, NQ 5, YM 4, RTY 6, CL 7, SI 5, 6E 15; controllo del gatekeeper, 07/12): coerente con una **soglia per singolo scambio** diversa per contratto (**dedotto**). Se e' cosi', la colonna distingue i blocchi dalle raffiche; ma la soglia di GC nel file (6) non e' quella di GROSSI (15), quindi la colonna non e' il segnale dei soci |
| 10 | volume di tick del CFD come proxy del volume vero | volume di tick, volume | volume | **controllo di dati, non una famiglia**: nessuna previsione, nessun rendimento. Direbbe quanto valgono le avvertenze di `livelli` v2 (volume di tick, DECISIONS 2026-07-07) e del gate del B3 (§8.1). D4 |
| 11 | flusso o volume come **filtro o conferma** di una regola esistente (l'uso principale nella teoria: "vanno usati per confermare setup, mai da soli", modulo 02 §3): ORB con order flow (Cimbali, DECISIONS 2026-08-22), FADE delle 09:30 col delta cumulato dei soci, GROSSI col filtro POC | flusso + l'ingresso della regola | il bersaglio della regola | **riapertura della famiglia della regola**, fuori da I4 (divergenza 3): `opening_range` (`riapre_con` null: solo §7/§7b), `london_breakout`, `livelli`, `nxt`; la quota e' quella del binario d'origine (§7a) |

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

La seconda e' la relazione della riga 1 (volume e volatilita') su un altro dato. **Da `trad` nessuna misura sul flusso
firmato**: la tabella non ha righe con il lato dell'aggressore.

**Ma i soci il flusso firmato l'hanno gia' guardato**, con verdetto loro, non verificato da `trad` (DECISIONS
2026-11-23; un solo contatore, DECISIONS 2026-11-09). In
[`esercizio/motore_profitto/ninjatrader/`](../../../esercizio/motore_profitto/ninjatrader/), letti il 07/12 insieme a
`LEGGIMI_ninjatrader.md` dei soci (versione del 20/11). Quel LEGGIMI e' stato cancellato l'08/12 da `e3401dd`, che ha
portato il pacchetto del 07/12: le istruzioni attuali dei soci sono in
[`LEGGIMI_pacchetto_2026-12-07.txt`](../../../esercizio/motore_profitto/LEGGIMI_pacchetto_2026-12-07.txt); le righe del
LEGGIMI vecchio citate sotto si leggono con `git show b4d2872:esercizio/motore_profitto/ninjatrader/LEGGIMI_ninjatrader.md`
(rimando corretto il 13/12):

| uso | cosa legge | righe di I4 | dove |
|---|---|---|---|
| **GROSSI** (GC 5 minuti, ordini su MGC) | grandi ordini netti (≥ 15 contratti per scambio) oltre z 2,5 nel verso della candela, filtro POC dal 18/11 | 5, 9, 11 (POC: `livelli`) | `Strategies/OroOrderFlowNT.cs` righe 3-4, 10-11, 77 (`SogliaContratti = 15`: valore predefinito, non per forza quello del test), 209-239 |
| **FADE** | rientro dopo la rottura del range 09:30-09:35, solo se il delta cumulato dalle 09:30 e' nel verso del trade; filtro di volatilita' dal 20/11 ("16/16 varianti") | 11 (`opening_range`) | stesso file, righe 6-7, 12-13 |
| **SPINTA** | grandi ordini (≥ 20 contratti) netti oltre 2,75 deviazioni | 5, 9 | `Strategies/OroSpintaNT.cs` righe 3-5 |
| **ZoneReazioneOF** | POC, VAH, VAL di ieri e livelli classici sull'oro: "test 1 anno = i livelli classici sull'oro reagiscono come livelli a caso" | 2 (`livelli`) | `LEGGIMI_ninjatrader.md` righe 20-21, al commit `b4d2872` (la frase non e' in nessun file attuale; `Indicators/ZoneReazioneOF.cs` righe 1-9 descrive l'indicatore, non il test) |

Dopo la lettura del 07/12 (nota del 13/12, dal pacchetto del 07/12 entrato l'08/12): SPINTA ora usa z **2,5** (era 2,75)
e target 5R ([`LEGGIMI_pacchetto_2026-12-07.txt`](../../../esercizio/motore_profitto/LEGGIMI_pacchetto_2026-12-07.txt)
riga 11; il commento in testa a `OroSpintaNT.cs`, righe 3-5, dice ancora 2,75); e c'e' un bot nuovo sui livelli,
`OroLivelliStopRunNT` ("stop run sui livelli, +0,40R in test", stesso file riga 12), che questa tabella non elenca e
che tocca la grandezza `livelli` (riga 2). Verdetto dei soci, non verificato da `trad`.

Il LEGGIMI parla di "Test 1 anno" e di "stime su 1 anno di dati futures" (righe 9 e 118-119, al commit `b4d2872`). Che sia **lo stesso anno**
di `motore/data/prezzi/futures_1m/` e' **dedotto, non verificato**: i file sono arrivati dai soci l'11/11, il bot porta
la data 11/11/2026 e il test dura un anno. Il codice classifica l'aggressore col prezzo contro bid e ask, con la regola
del tick come riserva (`OroOrderFlowNT.cs` righe 209-211). **Finche' i soci non dicono su quali dati, anni e contratti
hanno provato GROSSI, FADE e SPINTA, quell'anno e' dato di scoperta (§7a) per flusso → rendimento sull'oro, e per i
livelli sull'oro**; sugli altri contratti si chiarisce con la stessa domanda (D1).

**Usi senza proprieta' misurata:** il volume di tick come colonna `volume` dei CSV di MT5 (`LEVEL_RESEARCH_PREREGISTRATION.md`,
`magazzino/registro/codice/data/README.md`); il modulo 02 §3 come teoria degli strumenti di order flow, da fonti
YouTube senza misura; fra i 12 video del funnel Chart Fanatics "non testabili con i nostri dati" ci sono quelli che poggiano sull'order flow
(tick e book; gli altri sulle small cap USA, DECISIONS 2026-08-22); il filtro order flow del conto CFD di Matteo
(memoria di lavoro del 05/12, **non** un file del repo: il codice non c'e').

**Conoscenza da memoria** (Checklist 5). Kyle, Amihud, i modelli a miscela di distribuzioni (Clark, Tauchen-Pitts),
"l'impatto si muove con σ/volume", la forma a U del volume intraday: nomi e relazioni scritti da memoria, senza fonte
letta, in **quarantena**. Cont-Kukanov-Stoikov 2014 e Gould-Bonart hanno la fonte nel catalogo del 27/11 (paragrafo
"Cosa dice la letteratura sull'orderflow").

## 5. Dati: verifica del 07/12

Script di sola struttura (nessun rendimento), lanciato sugli otto file di `motore/data/prezzi/futures_1m/`. Risultati,
con data 07/12:

| controllo | esito |
|---|---|
| **fuso** | ora di New York con i cambi d'ora: la pausa delle 17:00-17:59 e' assente in tutti i cinque periodi fra i cambi d'ora USA (08/03, 01/11) ed europei (29/03, 25/10), senza spostarsi |
| **etichetta della barra** | **ora d'inizio**: esiste la barra delle 18:00 e non quella delle 17:00, quindi la barra 16:59 copre 16:59-17:00 |
| **sessioni** | 254-257 sessioni CME per file (sessione che inizia alle 18:00 del giorno prima); domenica dalle 18:00, venerdi' fino alle 16:59 |
| **minuti senza scambi** | **non hanno la barra** (volume minimo 1, nessuno zero): salti di 2-5 minuti da 12 (ES) a 8.305 (SI). Un loader deve reindicizzare a minuti completi con volume zero, non interpolare. Ci sono anche salti fra 6 e 59 minuti (SI 49, 6E 34, GC 25, RTY 15, YM 11, CL 9, ES 2, NQ 1): buchi o mercato fermo, da distinguere nel loader dai minuti senza scambi |
| **unita'** | volumi interi in tutte le colonne (contratti, **dedotto**: il file non lo scrive) |
| **identita'** | `volume` = acquisti + vendite aggressive e `delta` = acquisti − vendite nel 100% delle barre (come l'11/11) |
| **grandi ordini** | `grandi_ordini_acquisto` ≤ acquisti aggressivi e `grandi_ordini_vendita` ≤ vendite aggressive nel 100% delle barre: un sottoinsieme del volume aggressivo; zero nel 56% (ES) - 91% (SI, 6E) delle barre |
| **finestra** | 2025-11-13/14 → 2026-11-09/11; **dopo il 2026-10-09** (fine della finestra vista da `momentum_ultima_mezzora`): **21-23 sessioni** |

Restano dal README dell'11/11: serie **non aggiustate** ai cambi di contratto (il rendimento a cavallo si toglie nel
loader, una volta sola); prezzi di **6E inutilizzabili** (il flusso no); settembre e CL, SI, YM, RTY non verificati
sui cambi di contratto. Non risolvibile dai file: **come** e' classificato l'aggressore. Le possibilita' sono tre: lato dichiarato dalla
borsa, regola del tick, o prezzo contro bid e ask con la regola del tick come riserva, che e' quella del codice dei
soci (§4). Cambia il significato del delta, ed e' da chiedere ai soci con la fonte (D1).

## 6. Licenze

Fonte e licenza dei file sono **da chiarire con i soci** (README, DECISIONS 2026-12-05 punto 1). Il testo CME alla
lettera ([catalogo](catalogo_risorse_2026-11-27.md), sezione finale, Comet 28/11, in quarantena) dice:
- per un abbonato non professionale l'uso e' "solely for the Subscriber's personal or private use" (Schedule 5 §8.2);
- niente ridistribuzione fuori dal Subscriber Group (§3.2);
- unita' di conto il dispositivo (Information Policies §1.1);
- uso limitato alla gestione dei **propri** beni, non di terzi (Schedule 5 §8.2(b)-(c));
- su una rete di computer senza controllo degli accessi ogni dispositivo paga (Information Policies §2.2);
- per i programmi "funded trader" serve il consenso scritto della CME per l'ambiente simulato (Information Policies §7.3):
  riguarda l'uso dei soci, ma entra nella domanda "da dove vengono i file";
- l'avviso sul sito vieta l'uso con machine learning e IA (§7.1(c)). Se valga anche per il feed e' la domanda (4)
  ancora aperta alla CME.

**Lettura** (in quarantena, non e' un parere legale). Se i file vengono dall'abbonamento non professionale di un
socio, l'uso da parte di Matteo (un'altra persona), l'analisi fatta da Claude e la pubblicazione di risultati derivati
nel repo pubblico possono non essere coperti. E' la conclusione prudente del catalogo: ogni socio studia sul proprio
abbonamento, e lo storico condiviso si compra da un fornitore con licenza propria. I controlli dell'11/11 e di oggi
hanno lo stesso uso, come i controlli strutturali del gatekeeper del 07/12. **Prima del passo 2 serve la risposta**
(D1). Anche i conteggi strutturali di questo referto (sessioni, frazioni di zeri, salti) sono derivati dai file: se
possano stare nel repo pubblico e' parte di D1. **Proposta**: il ramo non si pubblica prima della decisione di Matteo
su D1. Lo storico da comprare (G10) dovrebbe portare il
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
  cioe' Sharpe annuo di **2,80** per una regola giornaliera con la posizione proporzionale al segnale standardizzato
  (Sharpe ≈ IC·√ampiezza); con una regola di solo segno lo Sharpe a parita' di ρ e' piu' basso (circa ×0,8 nel caso
  gaussiano, gatekeeper 07/12), quindi serve un effetto ancora piu' grande. Il modulo 09 (domanda 7) chiede la potenza sull'effetto
  pubblicato e sulla sua meta': un effetto pubblicato di flusso → rendimento del giorno dopo sui futures CME **non e' stato
  cercato** (il catalogo del 27/11 non ha trovato le repliche di OFI e delle code, che sono un'altra domanda): la
  potenza sull'effetto pubblicato non si puo' calcolare finche' non lo si cerca. **Fuori scala** con un anno; servono
  anni di flusso firmato (G10 con il lato dell'aggressore).
- **Orizzonti intraday (classe 4-5):** la statistica c'e' (ρ di 0,005-0,04 visibili), ma un effetto visibile non e'
  un effetto ottenibile. Per una regola serve ρ·σ_h ≥ costo per operazione, cioe' ρ ≥ c/σ_h. Su ES il costo minimo e'
  di un tick fra entrata e uscita a mercato, piu' le commissioni. σ_h non e' misurato qui: sull'anno dei futures
  e' vietato, perche' quell'anno sta nel blocco sigillato di `volatilita` (riga 1 del §3); al passo 2 andrebbe preso dallo sviluppo dei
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
  ma fuori scala a orizzonte giornaliero con un anno, e classe 5 a orizzonte intraday. Entrano solo con una fonte
  (`_INTAKE.md`, quota esterne dal 2027-Q1) o dall'hub con la scheda d'ingresso (quota hub 2026-Q4 libera), e con il
  lato dell'aggressore su piu' anni. Sull'oro l'anno in casa e' dato di scoperta dei soci finche' non rispondono (§4);
- riga 11 (flusso come filtro) → riapertura della famiglia della regola, mai una famiglia nuova (divergenza 3);
- riga 6 (impatto) → **parcheggiata**: la parte nuova non si separa dalla varianza senza la costruzione che ha fermato
  I3; serve un disegno che la separi, scritto prima;
- riga 7 (previsione del volume) → **candidato di strumento possibile**, l'unico misurabile oggi con potenza; poco
  valore d'informazione (fatto noto) e nessun "chi paga". **Si apre solo se Matteo la vuole** (D3);
- righe 8-9 → bloccate dai dati (book, G7) o dalla definizione (grandi ordini);
- riga 10 → controllo di dati da fare, se Matteo lo vuole (D4).

Che cosa riaprirebbe I4 sul binario strumenti: il book (G7) per OFI e code; il flusso firmato su piu' anni (G10 con il
lato dell'aggressore), fuori dalle finestre gia' viste dai soci; un disegno che separi l'impatto dalla varianza.

## 9. Decisioni per Matteo

- **D1 — Domande ai soci, prima del passo 2 e prima del push di questo ramo.** (a) Da dove vengono i file e con quale
  abbonamento; se e' un abbonamento non professionale personale, nessun calcolo oltre la qualita' fino a una licenza
  che copra Matteo (o un acquisto G10), e nessun risultato derivato nel repo pubblico, compresi i conteggi strutturali
  di questo referto (Matteo decide se lo sono). (b) Su quali dati, anni e contratti hanno provato GROSSI, FADE, SPINTA
  e i livelli di ZoneReazioneOF. (c) Come e' classificato l'aggressore nei file e cosa sono `grandi_ordini_*` (soglia
  per scambio e per contratto).
- **D2 — Grandezza del flusso firmato.** Due proposte:
  (a) separare nel contatore `flusso` (volume aggressivo, delta, sbilanciamento) da `volume` (senza segno), perche'
  le due letture divergono (§2, divergenza 1);
  (b) lasciarlo in `volume`: allora ogni lavoro sul delta e' parente o riapertura di `livelli`.
  E' un cambio del codice del contatore (`GRANDEZZE`) e del modulo 10 §2: **si fa solo quando una famiglia lo usa**,
  non ora. Nei due casi un **filtro** di flusso su una regola esistente resta una riapertura della famiglia della
  regola (divergenza 3). Nella stessa decisione: il ramo "rientro" va con `spostamento_media` per teoria e bersaglio
  (divergenza 2), il ramo "continuazione" con `tendenza` per bersaglio (riga 5)?
- **D3 — Chiusura del passo 1 a 0 trial** come proposto al §8, oppure apertura della **previsione del volume
  intraday** (riga 7) come strumento, sapendo che misura un fatto noto.
- **D4 — Controllo del volume di tick** (riga 10): volume di tick dei CFD contro il volume dei futures sugli stessi
  minuti, per SPX500 e oro. 0 trial, nessun rendimento; dopo D1. L'uso si dichiara prima: aggiorna le avvertenze di
  `livelli` v2 e del B3, e **non riapre ne' chiude nulla**.

## Decisioni di Matteo (09/12)

- **D1** (a) I file vengono da download di NinjaTrader; Matteo puo' scaricarli anche lui, ma sceglie di **usare quelli
  in casa**. La licenza resta da chiarire come nel §6. (b) I soci **dovrebbero** aver provato le loro strategie sui
  **massimi 2 anni** di futures scaricabili da NinjaTrader (Matteo, 09/12; probabile, non verificato): l'anno in casa
  sta dentro la loro finestra. Quindi e' **dato di scoperta** (§7a) per flusso → rendimento e per i livelli sui
  contratti che hanno provato: l'oro di sicuro, gli altri finche' non si sa. (c) Classificazione dell'aggressore e
  definizione dei grandi ordini: **non note**, restano una domanda per i soci.
- **D2**: Matteo non sa rispondere. Resta **aperta**: non serve alla famiglia che si apre, che usa solo il volume senza
  segno (sotto).
- **D3: si apre I4** sulla **previsione del volume intraday** (riga 7). Obiezione di Claude, scritta prima della scelta:
  misura un fatto noto e serve a chi esegue ordini grandi. Costo: nessuna quota (binario strumenti), un round del
  tetto di 3. Ingresso e bersaglio sono il volume senza segno; per ingresso la grandezza e' quella di `livelli`, per
  bersaglio no. La famiglia nasce **parente** di `livelli` (distinta per bersaglio, LIFECYCLE §3) e lo dichiara nel
  contatore quando ci entra (al passo 3, come I3). Vincoli da portare al passo 2: nessuna grandezza di varianza
  sull'anno dei futures (sigillo di `volatilita`, riga 1); il volume dei soci non e' stato usato come bersaglio, quindi
  per questa grandezza l'anno non risulta visto, salvo il controllo D4 qui sotto.
- **D4: si fa**, sui file in casa, con la misura dichiarata sotto. Push del ramo: **si'** (Matteo, 09/12).

### D4 — volume di tick dei CFD contro volume dei futures: misura dichiarata prima del calcolo (09/12)

Scritta e messa nel commit prima di leggere i file. 0 trial: nessuna previsione, nessun rendimento.
- **Cosa si legge**: solo la colonna del volume. Nessun prezzo, rendimento o varianza. I file Dukascopy
  (`prezzi/volatilita_m5/`) contengono il blocco sigillato di `volatilita`: lo si dichiara qui, prima di leggerli
  (LIFECYCLE §8ter, "Chi legge un blocco sigillato di B lo dichiara prima di leggerlo"). Il volume non e' la grandezza
  sigillata.
- **Coppie**: ES con SPX500 (Dukascopy) e US500 (MT5); NQ con NAS100 e US100; YM con DOW e US30; RTY con RUSSELL; GC
  con XAUUSD (tutti e due i feed); SI con XAGUSD (tutti e due); CL con WTI e XTIUSD; 6E con EURUSD (tutti e due).
  Quattordici coppie, **tutte riportate**, nessuna scelta dopo.
- **Allineamento**: barre di 5 minuti all'ora d'inizio in ora di New York. Futures: le barre di 1 minuto si sommano;
  un minuto senza barra vale volume 0 dentro la sessione. Dukascopy da UTC a New York con i cambi d'ora; MT5 meno 7
  ore. Si tengono solo le barre presenti in tutti e due i feed della coppia, nella finestra comune.
- **Misure**: (1) correlazione di Spearman sui volumi grezzi a 5 minuti; (2) la stessa dopo aver diviso ogni serie per
  la propria mediana della stessa fascia di 5 minuti nella finestra comune: toglie la forma a U che le due serie hanno
  per orario, che da sola gonfierebbe la (1) (la "spiegazione noiosa"); **e' la misura che conta**; (3) Spearman sui
  totali per sessione CME. Si riportano anche n e la quota di barre CFD a volume zero.
- **Lettura**: nessuna soglia, e' un descrittivo. L'uso e' dichiarato nel §9 (D4): aggiorna le avvertenze sul volume
  di tick di `livelli` v2 e del B3, e **non riapre ne' chiude nulla**.

### D4 — esito (09/12)

Calcolato dopo il commit della misura (`5758e3e`), sui file in casa, leggendo solo ora e volume. Correlazioni di
Spearman; "destag." = dopo aver diviso per la mediana della fascia di 5 minuti (la misura che conta); "sessioni" = totali
per sessione CME. Finestra comune 2025-11-13/14 → 2026-11-09/11; 67-71 mila barre di 5 minuti e 254-258 sessioni per
coppia; nessuna barra CFD a volume zero.

| futures | feed | CFD | grezzo | destag. | sessioni |
|---|---|---|---|---|---|
| ES | Dukascopy | SPX500 | 0,746 | 0,496 | 0,553 |
| ES | MT5 | US500 | 0,532 | 0,523 | 0,438 |
| NQ | Dukascopy | NAS100 | 0,575 | 0,398 | 0,372 |
| NQ | MT5 | US100 | 0,547 | 0,359 | 0,347 |
| YM | Dukascopy | DOW | 0,782 | 0,319 | 0,091 |
| YM | MT5 | US30 | 0,786 | 0,554 | 0,543 |
| RTY | Dukascopy | RUSSELL | 0,610 | 0,254 | 0,212 |
| GC | Dukascopy | XAUUSD | 0,674 | 0,507 | 0,484 |
| GC | MT5 | XAUUSD | 0,453 | 0,229 | −0,072 |
| SI | Dukascopy | XAGUSD | 0,626 | 0,511 | 0,555 |
| SI | MT5 | XAGUSD | 0,482 | 0,241 | −0,037 |
| CL | Dukascopy | WTI | 0,759 | 0,573 | 0,581 |
| CL | MT5 | XTIUSD | 0,746 | 0,614 | 0,580 |
| 6E | Dukascopy | EURUSD | 0,769 | 0,558 | 0,794 |
| 6E | MT5 | EURUSD | 0,784 | 0,582 | 0,784 |

**Controllo di correttezza dell'allineamento** (non una misura nuova): su cinque coppie (ES e GC con tutti e due i
feed, YM con Dukascopy) la correlazione destagionalizzata e' massima a ritardo 0 rispetto a ±5 e ±60 minuti: i fusi
sono allineati.

**Lettura** (descrittivo, senza soglia, come dichiarato):
- il volume di tick dei CFD **non e' il volume**: dopo aver tolto la forma per orario condivide con il volume vero
  un ordinamento parziale, con ρ fra **0,23 e 0,61** a 5 minuti; la forma per orario gonfia la correlazione grezza
  (fino a 0,79);
- il caso peggiore e' il feed **MT5 sui metalli** (oro 0,23, argento 0,24 a 5 minuti; sui totali di sessione circa
  **zero**): proprio il feed del broker dei conti. Sui totali di sessione anche DOW Dukascopy (0,09) e RUSSELL (0,21)
  sono deboli;
- per `livelli` v2 (POC, VAH, VAL, VWAP su volume di tick, DECISIONS 2026-07-07) l'avvertenza "volume = proxy dei
  tick" pesa: il profilo di volume costruito sui tick e' una misura rumorosa di quello vero, quindi quel test diceva
  poco sui livelli **di volume vero**. **Non riapre ne' chiude nulla** (uso dichiarato): la riapertura dell'LVN ha gia'
  le sue condizioni (G10, DECISIONS 2026-12-05). Per il B3 vale lo stesso: il suo gate guardava la relazione fra volume
  e movimento, non la fedelta' al volume vero;
- per chi usa il volume di tick sui CFD come segnale di flusso: al piu' una parte dell'informazione del volume vero, e
  sui metalli MT5 quasi nessuna, almeno a livello di sessione.

## 10. Debito di protocollo emerso

1. Il modulo 10 §2 mette il delta nella grandezza `volume` senza distinguere il segno dell'aggressore (D2).
2. La regola del confine per le grandezze composte (LIFECYCLE §3) e' scritta per un prodotto (covarianza = ρ·σ·σ).
   L'impatto e' un rapporto con la varianza e con il volume: la regola non dice come si fissa un ingresso quando la
   parte da tenere ferma e' un denominatore.
3. Nessuna regola dice cosa fare quando la licenza di un dato in casa non e' chiarita: il README lo segna, ma nessun
   gate ferma un calcolo.
4. Nessun meccanismo registra nel contatore o in `--spazio` i dati gia' visti dai test dei soci in `esercizio/`: con un
   contatore solo, un anno puo' sembrare pulito per `trad` ed essere gia' servito a scoprire le regole (B1 del
   gatekeeper).
5. Il passo 1 del §8ter e la Checklist 10 punto 8 chiedono gli usi "nei documenti", non nel codice in `esercizio/`:
   la bozza di questo referto li ha mancati, e il gatekeeper li ha trovati cercando a mano.
6. `motore/data/README.md` non collega i file al codice dei soci (Tick Replay, regola bid e ask): il significato del
   delta resta "da chiarire" anche se nel repo una pista c'e'.

## Revisione del gatekeeper (2026-12-07)

**Prima passata: BLOCCA**, 2 bloccanti e 12 riserve, tutte applicate in questo testo:
- B1: le strategie dei soci sul flusso firmato, con l'anno dato di scoperta sull'oro finche' non rispondono (§4, D1);
- B2: il flusso come filtro e' una riapertura (riga 11, divergenza 3, D2);
- R1: la divergenza 2 riscritta come ingresso contro bersaglio;
- R2-R3: le due letture delle righe 1 e 5;
- R4: la quota hub;
- R5: "non cercato" al posto di "non trovato";
- R6: Sharpe di solo segno;
- R7: conoscenza da memoria;
- R8: aggressore e soglie dei grandi ordini;
- R9: clausole CME e conteggi nel repo pubblico;
- R10: la classe sulla proprieta' prevista e le domande 4-6 e 8;
- R11: l'anno di futures e' un sigillo;
- R12: i salti fra 6 e 59 minuti.

**Fonte**: passata 1, dello stesso modello che ha scritto il referto, quindi una fonte sola. Da verificare da una fonte
indipendente: (a) l'anno dei test dei soci; (b) le soglie dei grandi ordini, dedotte dal minimo non nullo; (c) la
lettura della licenza, che non e' un parere legale; (d) la lettura di R1; (e) il filtro del conto CFD, che viene solo
dalla memoria.

**Seconda passata (ristretta al delta): BLOCCA**, 1 bloccante e 2 riserve, applicati:
- N1: la correzione di R1 citava l'ADX al contrario ("rimasto nella famiglia del bersaglio"). Era rimasto per ingresso,
  come scelta prudente: il §2 ora lo dice, insieme al fatto che qui la lettura prudente non e' univoca;
- R1: la soglia di 15 contratti e' il predefinito alla riga 77;
- R2: il rinvio della pubblicazione e' una proposta legata a D1.

Fonte: passata 2, stesso modello, ancora una fonte sola con la passata 1. Da verificare da Matteo il senso della
scelta A sull'ADX, che conosce chi l'ha presa.
