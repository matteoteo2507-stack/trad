# DECISIONS — Decisioni già prese (decision log)

> **Perché questo file esiste.** Per non riallucinare scelte già chiuse né ricostruire
> analisi già fatte. Prima di proporre "costruiamo X" o "riattiviamo Y", **controlla qui**.
> Le decisioni si cambiano **con dati nuovi**, non con sensazioni — e quando cambiano, si
> aggiorna questo file con una nuova voce (non si riscrive la storia).
>
> Formato: ogni voce = *data · decisione · razionale · link*. Ordine: dal più recente.
> Una voce che **applica una conseguenza scritta prima** cita tutti i testi che la riportano; se divergono, lo dice e
> la scelta passa a Matteo, senza sceglierne uno in silenzio (dal 2026-11-29 (8)).
> Questo file rispecchia nel repo le decisioni che vivono anche nella memoria di lavoro
> (`memoria/trad/`, nell'hub), così sono visibili sfogliando il workspace e su GitHub.

---

## 2026-12-09 — I4 Microstruttura, passo 1 chiuso: si apre la **previsione del volume intraday** (strumenti); D4 (volume di tick contro volume vero) dichiarata prima; 0 trial

Passo 1 di I4 ([referto](../magazzino/registro/referti/grandezze_I4_microstruttura_2026-12-07.md)): due passate del
gatekeeper, tutte e due **BLOCCA** (la prima: strategie dei soci sul flusso firmato non elencate, flusso come filtro
non smistato; la seconda: precedente dell'ADX citato al contrario), corrette nel referto. Le passate sono dello stesso
modello: una fonte sola.

**Smistamento** (referto §3 e §8): il volume come previsore della varianza va a `volatilita` (ferma; l'anno dei futures
sta nel suo blocco sigillato); il Volume Profile e l'LVN sono una riapertura di `livelli`; l'ultima mezz'ora una
riapertura di `momentum_ultima_mezzora`, fuori scala con 21-23 sessioni nuove (Sharpe annuo MDE ≈ 9,7 contro 1,73
pubblicato); flusso firmato → rendimento e' una **strategia** (binario strategie, con una fonte o dall'hub); il flusso
come **filtro** di una regola esistente e' una **riapertura** della famiglia della regola; il book richiede G7.

**Decisioni di Matteo (09/12):**
1. **D1**: i file vengono da download di NinjaTrader; si usano quelli in casa, licenza ancora da chiarire. I soci
   dovrebbero aver provato GROSSI, FADE e SPINTA sui massimi 2 anni scaricabili (probabile, non verificato): l'anno in
   casa e' **dato di scoperta** per flusso → rendimento e per i livelli sui contratti provati (l'oro di sicuro).
   Classificazione dell'aggressore e grandi ordini: domanda aperta per i soci.
2. **D2** (grandezza del flusso firmato): aperta; non serve alla famiglia che si apre.
3. **D3**: si apre I4 sulla **previsione del volume intraday**, binario strumenti, volume senza segno in ingresso e
   come bersaglio; **parente** di `livelli` per bersaglio, da dichiarare nel contatore al passo 3. Obiezione scritta
   prima: misura un fatto noto. Prossimo: passo 2 (proprieta', perdita, benchmark, potenza).
4. **D4**: controllo del volume di tick dei CFD contro il volume dei futures, misura dichiarata nel referto prima del
   calcolo; legge solo il volume, anche nei file Dukascopy che contengono il blocco sigillato di `volatilita`
   (dichiarato prima).
5. Push del ramo: si'.

Contatore non toccato (la voce nasce al passo 3); nessun cambio di architettura, mappa invariata. Debito di protocollo
nel referto §10, non corretto in questa voce.

---

## 2026-12-08 — Conto CFD di Matteo: vale la configurazione dei soci del 07/12 (ponte NinjaTrader → MT5), adattata al 15k con **400 $ globali**; sostituisce il perimetro del 05/12; 0 trial

1. **Decisione di Matteo (08/12).** Il pacchetto dei soci del 07/12 (`decisioni/Da distillare/Soci2/`) è la
   configurazione del suo conto FundedNext 2-Step 15k e **sostituisce il perimetro del 05/12** (memoria: intraday
   con filtro order flow, news NFP e copier Telegram; GROSSI e SPINTA solo futures). Ora i bot NinjaTrader girano sul
   conto simulato Sim101 con i tick veri di GC e NQ, e i loro trade diventano trade CFD attraverso il ponte: GROSSI,
   FADE, SPINTA, Nasdaq scalp e Livelli sì, regole intraday e NFP no. Matteo si fida del lavoro dei soci: le loro
   stime (passa 99,8%, scelta sullo stesso anno) **restano dei soci**, non di `trad`, come il 23/11.
2. **Le sue condizioni** (Matteo, 08/12, su opzioni proposte da Claude):
   - **400 $ globali**: perdita chiusa di oggi + rischio aperto (perdita se scattano tutti gli stop) + rischio del trade
     nuovo ≤ 400 $, su tutto il conto, giorno del server; i guadagni non allargano lo spazio. A −400 $ di risultato del
     giorno (chiuso + aperto) si chiude tutto e si riparte il giorno dopo;
   - un trade che sfora il tetto **riduce i lotti**; sotto il lotto minimo salta;
   - l'EA `PortafoglioIntraday` sul conto **si spegne**: sul conto resta solo il ponte;
   - NinjaTrader con i dati in tempo reale è già sul PC di MT5 (Matteo): niente VPS MetaQuotes.
3. **Cosa è stato cambiato** (`esercizio/motore_profitto/`, README aggiornato): EA `PonteMT5.mq5` con
   `LimitePerditaGiorno`, `ChiudeTuttoIlConto`, `ObiettivoPct`, `SaldoPartenza`, spenti a 0, quindi i preset dei soci
   non cambiano comportamento (compilato con MetaEditor l'08/12: 0 errori, 0 avvisi; **non provato su un conto**);
   preset `PonteMT5_FN15K` (rischi del CHALLENGE dei soci, limite 400, obiettivo 8% su 15.000, NFP 0, guardiano % 0,
   petrolio `USOUSD`); AddOn `PonteMT5.cs` con un percorso di riserva: sul PC di Matteo il disco D: non esiste, e senza
   `D:\motore_profitto\ponte\ponte_conti.txt` il ponte non seguiva nessun conto e non diceva niente (non compilato:
   lo compila Matteo in NinjaTrader). Le strategie non sono state toccate. È un'eccezione alla regola 2 del README del
   pacchetto (logica solo con l'accordo dei soci): riguarda l'esecuzione sul conto, non i segnali, ed è da comunicare
   ai soci.
4. **Non tenuto:** `PortafoglioIntradayNT.cs` del 07/12, che ha di nuovo i predefiniti di prima del 18/11 (la stessa
   copia scartata il 23/11): resta quella del 20/11. Da segnalare ai soci.
5. **Aperti per Matteo:** fase della prova (obiettivo 8% in fase 1, 5% in fase 2, 0 sul finanziato); prima prova a
   mercato aperto con le righe di controllo del README; avvisare i soci delle due modifiche al ponte.

Memoria: `project_conto_cfd_perimetro_2026_12_05` riscritta, `project_prop_matteo_fundednext_2026_11_22` aggiornata.

---

## 2026-12-05 — Le scelte lasciate aperte dalla voce 2026-11-30 (Matteo): futures CME = **fonte dati nuova** per `livelli` e `momentum_ultima_mezzora`, riga **G10**; la (19) di Antifragile nel gatekeeper; 0 trial

1. **Futures CME a 1 minuto come fonte nuova** (Matteo, "si" alla (i) della voce 2026-11-30, punto 1). L'anno in casa
   dall'11/11 (`motore/data/prezzi/futures_1m/`, riga I4) **vale come fonte dati nuova** per la condizione di
   riapertura di `livelli` (solo il low volume node, B5) e di `momentum_ultima_mezzora`. In `riapre_con` di entrambe:
   la frase "non e' deciso" sostituita, `dati: ["G10"]`, fonte + questa voce. Cosa la decisione **non** cambia,
   scritto perche' non venga letto come via libera:
   - nessuna riapertura e' partita: una riapertura e' una pre-registrazione nuova della stessa famiglia (§7a), con
     MDE calcolato prima, e i divieti `non_riaprono` restano tutti;
   - la quota esterne 2026-Q4 e' piena (contatore, 05/12: 3 di 2-3, `momentum_ultima_mezzora` compresa): prima del
     2027-Q1 non si pre-registra;
   - per `momentum_ultima_mezzora` sono nuovi solo i mesi dopo `finestra_dati_fine` 2026-10-09 (circa uno, al 09-11/11);
     il resto dell'anno e' gia' visto, cioe' dati di scoperta (§7a). Neanche lo storico della G10 prima del 06/2020 e'
     nuovo per questa famiglia: e' il campione della fonte (futures fino a 05/2020, `nota_provenienza` del contatore), e
     futures pre-2020 contro CFD post-2020 confondono strumento e periodo. Per questa famiglia la G10 vale solo per i
     mesi dopo il 2026-10-09 (gatekeeper del 05/12);
   - per `momentum_ultima_mezzora` la condizione chiede ancora un motivo dichiarato prima per cui il CFD nasconde
     l'effetto: i futures da soli non bastano;
   - la licenza dei futures dei soci e' ancora da chiarire (riga I4).
2. **Riga G10 del backlog** (Matteo, "si" alla (ii)): futures CME con volume vero e storico lungo, voce d'acquisto coi
   payout della prop (2026-11-07 e 2026-11-10), con l'MDE prima di comprare; costi e candidati nel catalogo del 27/11, in quarantena.
3. **Revisioni di Claude non indipendenti** (Matteo, "si": la (19) di Antifragile entra nel metodo). Nel gatekeeper
   (`.claude/agents/quant-gatekeeper.md`): le sue passate sullo stesso oggetto sono una fonte, non tante; caso
   osservato, le tre passate del 30/11 su `riapre_con`. Il formato di output ha una sezione nuova, "Fonte di questa
   revisione": numero della passata e punti da far verificare a una fonte indipendente (Matteo o esterna). E' una
   regola di dichiarazione, non un gate: non blocca niente. Gli altri tre buchi di Antifragile restano parcheggiati
   in [`_INTAKE.md`](_INTAKE.md).
4. **Approvazione degli import** del registro epistemico dell'hub: verificata per effetto, il testo arriva espanso
   nella sessione del 05/12.
5. **Wikilink ai moduli** (voce 2026-11-30, punto 3): li verifica Matteo in Obsidian, aperto. Il rimedio degli
   `aliases` del 27/09 era stato verificato sul testo e non sull'effetto: quarto incidente della voce di registro
   dell'hub `regola-di-filtro-si-verifica-per-effetto` (Matteo, "si").

Mappa: [01-ciclo-di-vita-e-gate](mappa/01-ciclo-di-vita-e-gate.md) e revisore; voci in `mappa/_modifiche.md`
(da_rivedere). Nessuno stato, numero o verdetto cambiato; contatore: `riapre_con` di due famiglie e `aggiornato`.

---

## 2026-11-30 — Cassetta d'uscita dell'hub svuotata: **spazio di ricerca nel contatore** (`riapre_con`, `--spazio`) prima di I4, copier via `fonti`, wikilink ai moduli, Antifragile parcheggiato; 0 trial

Sessione su `trad` dopo il rituale del 29/11 (pending dell'hub, sezione `trad`; healthcheck del 29/11). Ogni voce
verificata sull'oggetto (file, contatore, commit), non sulla pending.

1. **Spazio di ricerca residuo** (Matteo: **prima di I4**, in questa sessione). Il campo `riapre_con` deciso il 09/11
   (voce 2026-11-09) non esisteva. Ora ogni famiglia CLOSED lo dichiara: `null` = la fonte non scrive una condizione
   propria, valgono solo LIFECYCLE §7 e §7b (8 famiglie: nxt, opening_range, tsmom, meanrev_vol, seasonality_tom,
   round_grid, meanrev_kichev, london_breakout); oppure condizioni e divieti (`non_riaprono`) alla lettera delle voci
   di chiusura, con le righe G del backlog da comprare (7 famiglie). `--check` lo fa rispettare, `python -m
   motore.core.trial_ledger --spazio` e' la vista unica (per grandezza: chi l'ha misurata, cosa la riapre, cosa non la
   riapre; dati che riaprono qualcosa). Il campo **registra** condizioni gia' decise e non ne crea (LIFECYCLE §7).
   Unico dato della sezione G che oggi riapre una famiglia: **G2** (journal del socio, Gump: gratis, in raccolta). I
   futures CME a 1 minuto di I4 (in casa dall'11/11, un anno, licenza da chiarire) toccano le condizioni di `livelli`
   (solo il low volume node, B5) e di `momentum_ultima_mezzora`, ma non sono una riga G e per `momentum_ultima_mezzora`
   si sovrappongono alla finestra gia' vista (dati di scoperta, §7a). **Da decidere da Matteo**: (i) se quell'anno di
   futures valga come "fonte dati nuova" per quelle due condizioni (oggi non e' deciso, e il campo lo dice); (ii) una
   riga G per "volume e futures da borsa" con storico lungo, se la vuole come voce d'acquisto. `opening_range` resta
   `null` (nessuna condizione propria), ma ha un divieto scritto dopo la chiusura: l'ORB condizionato al segno del GEX
   e' una riapertura, e un esito del GEX non e' evidenza (2026-11-24 (7)). Gatekeeper: **BLOCCA** sulla prima versione (G7, cioe' il
   book, messa dove la condizione chiede volume vero o futures; divieti omessi per trend_momentum, struttura,
   forexgump_signals, livelli; questa voce mancante), corretto nello stesso diff; riserve applicate (fonte del campo
   = 2026-11-09; secondo vincolo di `livelli` da 2026-08-22; vista senza "LIBERA" per la candela, che e' chiusa in
   partenza in §H; `volatilita` APPROVATA marcata come stato della pre-registrazione; `decisioni/README.md`). Seconda
   passata: **BLOCCA** su una frase che creava una condizione ("conta come fonte nuova solo con la potenza calcolata
   prima"), tolta; divieti aggiunti per struttura (blocco per ogni disegno dopo N1, nessuna variante esplorativa),
   momentum_ultima_mezzora (anno 2022, file europei, GEX) e forexgump_signals (backtest al prezzo postato, descrittive).
   Terza passata, ristretta al delta: **PASSA**, senza riserve.
   Le passate sono dello stesso modello e contano come una fonte sola: la corrispondenza alla lettera di `livelli` e
   `struttura` la controlla anche Matteo. **Debito**: un divieto scritto in una voce successiva alla chiusura va portato
   a mano in `riapre_con`; nessun codice controlla che il testo sia alla lettera.
2. **Copier** (Matteo, su proposta di Claude, supera l'ok del 25/11): nessuna riga propria nel contatore.
   `COPIER_EXECUTION_PREREGISTRATION.md` sta nelle `fonti` di `mentor_signals` dal 09/11: stessa fonte, stesso segnale;
   una riga propria conterebbe due volte la famiglia. La riga dello stato atteso della mappa 01 accetta la
   corrispondenza via `fonti` (14 pre-registrazioni su 14 il 30/11).
3. **Wikilink ai moduli** (Matteo, 29/11 e 30/11): `[[NN_modulo]]` → `[[NN_modulo/principles|NN_modulo]]`, `07` →
   `reference` (non ha `principles.md`); 98 link in 21 file fra `trad` e hub. Gli `aliases` del 27/09 restano ma non
   risolvevano. Da verificare da Matteo in Obsidian.
4. **Antifragile** (Taleb, scheda dell'hub): quattro buchi di metodo **parcheggiati, non gate**, ognuno col caso che lo
   apre (riga in [`_INTAKE.md`](_INTAKE.md)): fragilita' ωB / tail vega, short gamma nascosto, 1/n con correlazione 1
   nello stress, revisioni di Claude non indipendenti. La condizione della pending (volatilita' non interrotta) e'
   caduta il 29/11 con la famiglia ferma. Se Matteo vuole la (19) nel metodo, si scrive in una voce nuova.
5. **Registro delle previsioni**: il punto sul volume della voce 2026-10-25 (8) (MDE = 2,80 × dispersione / √n, domande
   sullo stesso evento contano una, centinaia di domande) e la quota dell'hub (1 a trimestre) sono negli Aperti di
   `projects/geopolitica.md` dell'hub.
6. **Prop-lab** (mappa 14): le due righe aspettano i dati di Matteo (cosa manca nel repo del socio; regole verificate
   con firm, data e pagine); restano nella pending dell'hub.
7. **Dal healthcheck del 29/11**: riga I1 del backlog allineata a 2026-11-29 (2); `VOLATILITA_PREREGISTRATION.md`
   `aggiornato` 2026-11-29 e `metrica_corrente` aggiornata (stato APPROVATA lasciato, come dice la (2));
   `TSMOM_PREREGISTRATION.md` senza il rimando al piano sparito; voce arretrata del 14/11 nel registro delle modifiche
   (un errore rende il controllo GUASTO, riprese sullo stesso commit).

Mappa: [01-ciclo-di-vita-e-gate](mappa/01-ciclo-di-vita-e-gate.md); voci in `mappa/_modifiche.md` (da_rivedere).
Nessuno stato, numero o verdetto cambiato; contatore: solo `riapre_con` e `aggiornato`.

---

## 2026-11-29 (8) — Metodo: due regole dal debito di protocollo di I3 (Matteo approva); 0 trial

Matteo approva le due proposte del gatekeeper della voce (7):
1. **Cambi elencati con una condizione verificabile prima del test**: la condizione si verifica prima del commit di
   congelamento e l'esito si scrive nel testo congelato; se manca, il cambio si toglie dalla lista prima della corsa.
   Nuovo punto (5) di P6 in [STRATEGY_LIFECYCLE §8ter](../motore/metodo/STRATEGY_LIFECYCLE.md); punto 10 della
   Checklist 10 del gatekeeper (bloccante a G1), che controlla anche che le conseguenze scritte siano le stesse in
   tutti i testi.
2. **Conseguenze scritte in piu' testi**: la voce di DECISIONS che le applica li cita tutti; una divergenza si segnala e
   decide Matteo. Riga nel formato in testa a questo file; controllo a G2 nella Checklist 10.
Valgono per tutte le famiglie, compreso un eventuale ridisegno di `volatilita` e una riapertura di `struttura`. Mappa:
[01-ciclo-di-vita-e-gate](mappa/01-ciclo-di-vita-e-gate.md), voce in `mappa/_modifiche.md` (da_rivedere).

---

## 2026-11-29 (7) — I3 `struttura`: **CLOSED prima del test**, motivo `criterio` (Matteo); 0 trial; holdout mai usato

**Divergenza della voce (6)**: prevale la bozza del passo 3 approvata nella voce (3) ("altrimenti I3 si ferma a 0
trial"), per tre ragioni: e' piu' recente del §4; e' il testo a cui lo statuto del passo 2 rinviava le conseguenze di
tutte le uscite del G9; e' stata scritta dopo la verifica delle fonti del 27/11. La riserva 1 della diciassettesima
passata, nel testo congelato, la ripete. La voce (5) citava solo il §4 ("ritorno al passo 2") ed e' superata da questa.

**Esito**: N1 in RIFIUTA (`esiti/u15/g9_n1.json`, commit `788a866`: mediane di δ fino a −2,07 contro soglia −0,5) e
giustificazione della Stein su R non trovata nelle fonti (voce (6)): **I3 si ferma a 0 trial** e la famiglia si chiude.
**Non e' un NON DIMOSTRATO ne' una refutazione**: nessuna perdita dei candidati e' stata calcolata, la proprieta' non e'
stata misurata. Il G9 ha mostrato che il bersaglio Σ (rendimenti standardizzati con l'EWMA) non separa la dinamica di
correlazione dall'errore di scala dell'EWMA: senza N1, nell'holdout la contrazione avrebbe battuto l'EWMA per circa 2
errori standard **senza dinamica**. Il G9 ha fermato un falso positivo prima che costasse un trial.

**Contatore**: `struttura` CLOSED, `motivo_chiusura: criterio`; trial 0, round 0, i 4 trial del round 1 non si scrivono,
`holdout_aperto` null. Il blocco 2024-11-11 → 2026-11-10 non e' stato usato per perdite e **non si usa per nessun disegno
scelto dopo N1** (P6 del §8ter punto 3, P3; come la volatilita'). Nessuna variante esplorativa sui dati gia' visti. Per
"stessa grandezza = stessa famiglia" ogni lavoro futuro sulla previsione della dipendenza fra rendimenti e' una
riapertura di `struttura`, non una famiglia nuova.

**Riapertura** (§7 e §7a: stessa famiglia, pre-registrazione nuova, un round), solo in uno di due casi, scritti ora:
(a) una fonte pubblicata, letta sul testo con la pagina, che giustifichi una perdita robusta contro una correlazione
realizzata o contro una covarianza standardizzata con volatilita' previste sbagliate (anche uno dei cinque paper non
accessibili); trovata ora **non** riattiva il cambio elencato del §4, che scadeva "prima del G9";
(b) un bersaglio e una perdita dichiarati prima di dati **forward** successivi alla pre-registrazione, con G9 rifatto per
intero (compreso un N1 sul bersaglio nuovo) e potenza misurata prima di raccogliere (dispersione sullo sviluppo e
rapporto effetto/MDE del controllo positivo, che non e' mai partito, con una regola d'uscita del tipo D12 della
volatilita'); circa 2 anni di forward per circa 450 origini h5. Candidato piu' pulito, lettura in quarantena: la
correlazione realizzata dichiarando come bersaglio la sua attesa E[R_t] a 30 minuti (la Stein ordina rispetto a quella).
In nessun caso si conferma sul blocco o sullo sviluppo.

**Debito di protocollo** (proposte del gatekeeper, **da confermare da Matteo**, non ancora in vigore): (1) un cambio
elencato con una condizione verificabile prima del test va verificato e registrato nel testo congelato; se non e'
disponibile si toglie dalla lista prima della corsa (qui bastava una deviazione a costo P6 punto 2 il 27/11, quando la
verifica delle fonti non l'aveva trovata: la divergenza e' passata da sei passate senza segnalazione); (2) quando una
conseguenza scritta compare in piu' testi, la voce di DECISIONS li cita tutti. Gatekeeper: BLOCCA solo le strade
confermative su dati gia' visti e la riattivazione del §4 con fonti trovate dopo; la chiusura non ha bloccanti. Dettagli
nel [referto di I3](../magazzino/registro/referti/proprieta_I3_struttura_2026-11-21.md), sezione "Chiusura".

---

## 2026-11-29 (6) — I3: seconda verifica delle fonti, **nessuna giustificazione** della Stein sulla correlazione realizzata; il bersaglio R non entra; 0 trial

Sei paper letti per intero ([referto delle fonti](../magazzino/registro/referti/paper_valutazione_correlazioni_2026-11-29.md),
PDF fuori da git per copyright, regola nuova in `.gitignore`); cinque non accessibili. Nessuno giustifica una perdita
robusta contro una correlazione realizzata (Patton-Sheppard nota 9: "is not generally unbiased"; Buccheri-Reno'-Vocalelli
Remark 3: con un solo proxy distorto il DM "cannot be performed"). La condizione del cambio elencato al §4 non e'
soddisfatta: il bersaglio R non entra, il positivo non parte, i 4 trial non si scrivono, holdout chiuso e mai usato.
**Divergenza segnalata**: il §4 (21/11) dice "si torna al passo 2", la bozza del passo 3 approvata il 29/11 dice "I3 si
ferma a 0 trial"; per P6 del §8ter punto 3 ogni bersaglio o perdita nuovi sarebbero ora esplorativi. Lettura al
gatekeeper, scelta a Matteo. Dettagli nel
[referto di I3](../magazzino/registro/referti/proprieta_I3_struttura_2026-11-21.md), sezione "Seconda verifica delle fonti".

---

## 2026-11-29 (5) — I3: G9 sul codice congelato, N2 ripetuta PASSA, **N1 RIFIUTA**; positivo non lanciato; decisione a Matteo; 0 trial

Sul congelamento `f24eb67`: la ripetizione di N2 sui candidati passa (mediane di δ fra −0,20 e −0,01); **N1 rifiuta**
(mediane fino a −2,07 per la contrazione, −1,32 per la combinazione, −1,09 per i blocchi; PCA −0,49 / −0,51): con la
volatilita' che l'EWMA sbaglia giorno per giorno, il bersaglio Σ premia le previsioni contratte senza dinamica di
correlazione. Conseguenza scritta prima (§4): passaggio al bersaglio alternativo (correlazione realizzata) solo con la
giustificazione della Stein su R trovata sul testo, altrimenti ritorno al passo 2; la verifica delle fonti del 27/11 non
l'ha trovata. Il positivo non parte. I 4 trial non si scrivono. Dettagli e numeri nel
[referto](../magazzino/registro/referti/proprieta_I3_struttura_2026-11-21.md), sezione "G9 sul codice congelato".

---

## 2026-11-29 (4) — I3: **questo commit e' il congelamento** del passo 3 (sostituisce `58be897`); 0 trial

La diciassettesima passata del gatekeeper ha bloccato `58be897` come congelamento (ancora riscrivibile, `motore/core/
verifiche.py` non coperto); corretto in `1f44fb1`, diciottesima passata PASSA CON RISERVE. **Questo commit e' il commit
di congelamento** del codice di I3: i `*.py` di I3 e `motore/core/verifiche.py` sono identici a `1f44fb1`; l'approvazione
di Matteo della voce 2026-11-29 (3) vale per questo commit. Il commit successivo aggiunge **solo**
`magazzino/registro/codice/struttura/congelamento.txt` con l'hash di questo commit (genitore = questo commit), poi parte
`g9.py n2`. Scansione dei diff per il repo pubblico fatta prima di questo commit: dopo non si riscrive piu' la storia.

---

## 2026-11-29 (3) — I3: pre-registrazione del passo 3 **approvata da Matteo**; commit di congelamento; 0 trial

Matteo approva la pre-registrazione del passo 3 cosi' com'e' nel
[referto](../magazzino/registro/referti/proprieta_I3_struttura_2026-11-21.md) (sezioni dalla "Bozza del passo 3" alla
"Sedicesima passata"): universo di 15, quattro candidati (contrazione, PCA, blocchi, combinazione), StepM studentizzato su
8 colonne, holdout 2024-11-11 / 2026-11-10 aperto **una volta dopo il round 1**, G9 in ordine (ripetizione di N2, N1,
positivo DCC con soglia 80%) con le conseguenze scritte, verdetto in `verdetto.py`. **Questo commit e' il commit di
congelamento** del codice di I3 (identico, nei `*.py`, a `ddbed84`): il suo hash si scrive in
`magazzino/registro/codice/struttura/congelamento.txt` nel commit successivo, dopo la passata del gatekeeper, e solo
allora parte `g9.py n2`. Da qui ogni cambio di scelta segue P5/P6 e nessun `*.py` di I3 cambia prima del verdetto (la
guardia lo impedisce). Contatore: `struttura` APPROVATA, 0 trial; i 4 trial e la data d'apertura si scrivono prima del
verdetto.

---

## 2026-11-29 (2) — `volatilita` **ferma**: nessun nuovo ridisegno per ora; ai soci resta il pacchetto `volatilita_ewma` v1; 0 trial

Decisione di Matteo dopo l'uscita dei due nodi (voce sotto): la famiglia resta **ferma** com'e' (stato APPROVATA della
pre-registrazione del 13/11 invariato, holdout sigillato senza uso, 128 trial, round 0 del ridisegno, quote VIX 1,25%,
GARCH 2,5% e GEX 1,25% riservate). Oggi non si possono confrontare gli strumenti: con la dispersione reale due anni di
forward non vedono 0,05 di QLIKE. Si riapre solo con una voce nuova di Matteo, e ogni scelta che cambi effetto di
riferimento, lunghezza o disegno e' presa **dopo** la dispersione (P6). Ai soci resta il pacchetto `volatilita_ewma` v1
(20/11); la regola dei dati futuri per i soci non e' mai partita (pre-registrazione del ridisegno non approvata).

---

## 2026-11-29 — Ridisegno di `volatilita`, round 1: la dispersione fa **uscire i due nodi per potenza** (D12) prima del forward; catena fermata; 2 trial, famiglia 128

Primo comando del codice congelato (`ridisegno.py dispersione`, commit `212836a`; esito
`magazzino/registro/codice/volatilita/esiti/ridisegno_dispersione.json`, committato in `16f0bba`, misurato il 29/11
sullo sviluppo SPX500, holdout chiuso). sd HAC massima del differenziale QLIKE contro l'EWMA: **VIX 1,000**
(1.479 origini), **GARCH 0,880** (1.480 origini). MDE ex ante a una coda alla quota del nodo su 504 origini: **VIX 0,137**,
**GARCH 0,110**, entrambi sopra l'effetto di riferimento **0,05**. Per la regola **D12** (DECISIONS 2026-11-28 (5),
scritta prima della dispersione) **escono tutti e due i nodi** prima del forward: due anni non bastano a vedere un
guadagno di 0,05 (ne servirebbero circa 3.800 origini per il VIX e 2.400 per il GARCH, 15 e 10 anni di borsa). Lettura:
**non dimostrabile in due anni**, non "refutato"; nessuna perdita, media o segno dei differenziali e' uscita.

Matteo sceglie di **fermare la catena**: dimensione, iniettata, processo, effetto e g9 non si lanciano (non possono
cambiare l'esito: `nodi_attivi` toglie comunque i due nodi). Il round 1 non ha nodi attivi; la pre-registrazione del
ridisegno non e' stata approvata, quindi `round_rifinitura` resta 0 e nessun forward parte. Contatore: i **2 trial**
del VIX restano spesi (V1 e V2 calcolati), famiglia **128**; quote VIX 1,25% e GARCH 2,5% riservate, GEX 1,25% gia'
riservata. Il futuro della famiglia (un altro ridisegno, un altro effetto di riferimento o un'altra lunghezza sono
scelte nuove dopo la dispersione, P6) lo decide Matteo in una voce nuova.

---

## 2026-11-28 (9) — Ridisegno di `volatilita`: **commit di congelamento** di `ridisegno.py`; D16 e D17; diff ammesso dopo; 2 trial (VIX) registrati prima del primo calcolo

Il codice del round 1 (VIX e GARCH su SPX500 a h = 1) e' congelato dopo la quarta revisione del gatekeeper (BLOCCA: due
buchi nella verifica della catena, riparati) e la quinta (**PASSA CON RISERVE**, 0 bloccanti). Dettagli nel
[referto del passo 2](../magazzino/registro/referti/proprieta_volatilita_ridisegno_2026-11-27.md), sezione
"Congelamento". Contatore: `vix.trial_cumulati` 2, famiglia `volatilita` 128 (`--check` senza problemi), prima di ogni
calcolo sul VIX. Nessun comando di `ridisegno.py` e' stato eseguito su dati reali.

**Decisioni di Matteo** (raccomandazioni di Claude, regole di uscita chieste dal gatekeeper):
- **D16**: se la potenza attesa del positivo forte (σ_V 0,1, 2520 origini) e' sotto **0,95**, il nodo VIX esce per
  potenza prima del forward (come D14); sopra, un fallimento del forte resta un guasto da riparare.
- **D17**: se il processo dei positivi (GJR dello sviluppo, D13) non si stima (non converge, partenze instabili o non
  stazionario), **escono entrambi i nodi** prima del forward, quote riservate al round 2; nessun ripiego.

**Ordine dei comandi**: dispersione → dimensione → iniettata → processo → effetto → g9 → verdetto. **Ogni esito si
committa prima del comando successivo** (un esito si legge solo se committato e identico a HEAD).

**Diff ammesso dopo il congelamento** (fuori da questo elenco ogni cambio ai file importati dal calcolo e' una
deviazione P5 e un congelamento nuovo; anche un ri-congelamento e' una deviazione P5):
- (a) commit successivo: solo la riga `COMMIT_CONGELAMENTO = "<hash>"`; l'hash si scrive anche qui sotto. Un hash nel
  codice diverso da quello scritto qui = congelamento nuovo, P5;
- (b) `FORWARD_INIZIO` scritto **una volta**, da None, nel commit d'approvazione della pre-registrazione, con data >=
  quel giorno; data d'approvazione e FORWARD_INIZIO si scrivono in DECISIONS lo stesso giorno (la data del commit si puo'
  falsificare: la guardia vale per chi agisce onestamente);
- (c) esiti `esiti/ridisegno_*.json` aggiunti una volta e committati prima del comando dopo;
- (d) i file **nuovi** del loader delle istantanee R5 (`istantanee.py`, `test_istantanee.py`, `istantanee.json`), da
  rivedere col gatekeeper prima dell'approvazione; `giorni.py` non cambia;
- (e) il contatore (`decisioni/trial_ledger.json`, `motore/core/trial_ledger.py`), con vix >= 2 e famiglia >= 128.

**Dichiarati**: i CSV M5 della famiglia e `motore/data/cache/free/VIX_D1.csv` restano **invariati fino al verdetto**
(le guardie ne controllano lo sha256 a ogni comando; `scarica_serie_libere.py` non si rilancia su `VIX_D1.csv`; i dati
del forward arrivano come istantanee nuove). Al confine (MDE vicino a 0,05) l'esito dell'iniettata e' quasi casuale, come
quello del positivo GARCH. Debito: la verifica della catena dei commit vive solo in `ridisegno.py`.

**Commit di congelamento**: `39924ef7be7e418bd7e06140948e0ccd4b71fad7` (`39924ef`); la riga `COMMIT_CONGELAMENTO` e' scritta nel commit successivo, unica riga cambiata in `ridisegno.py`.

---

## 2026-11-28 (8) — I3: passi sui 15 eseguiti (struttura, generatore c1, N2 PASSA, potenza); MDE 0,55 / 0,50 su 450 origini; 0 trial

Edizione `esiti/u15/` dopo la quindicesima passata del gatekeeper: il controllo di struttura riproduce la base e fissa
l'universo di 15 (origini nel blocco h1 479, h5 450); verifica del generatore c1 PASSA; N2 unica sui 15 PASSA (mediane
di δ −0,09 e −0,10, soglia −0,5); potenza: MDE alla prima soglia prudente 0,55 (h1) e 0,50 (h5) su 450 origini
allineate. Numeri e commit nel [referto](../magazzino/registro/referti/proprieta_I3_struttura_2026-11-21.md), sezione
"Edizione u15". Prossimo: codice del passo 3 e gatekeeper, poi G9; nessuna perdita dei candidati prima.

---

## 2026-11-28 (7) — Ridisegno di `volatilita`: radice mancante = **uscita per potenza** (D14) e positivo forte su una **serie lunga** (D15); congelamento rinviato; 0 trial

Dopo la terza revisione del codice (commit `f3aa6f3`, BLOCCA: quattro bloccanti, tre errori di Claude nel codice; dettagli
e lista del commit di congelamento nel [referto del passo 2](../magazzino/registro/referti/proprieta_volatilita_ridisegno_2026-11-27.md),
sezione "Terza revisione del codice"). Nota: la "(5)" del ridisegno (D12, D13) e la "(5)" di I3 hanno lo stesso numero
perche' scritte da due sessioni parallele; si distinguono dal titolo. Matteo sceglie le raccomandazioni di Claude:
- **D14 = si'**: se la taratura di σ_V non trova la radice, cioe' nemmeno un oracolo quasi perfetto mostra un guadagno di
  0,05 di QLIKE in 504 origini sul processo stimato (D13), il nodo VIX **esce per potenza** prima del forward, con la
  stessa conseguenza di D12; non e' un guasto e non ferma la catena.
- **D15 = si'**: il positivo forte gira su una serie di valutazione **piu' lunga** (5 × 504 = 2520 origini, proposta
  del gatekeeper), dove la potenza dell'oracolo e' circa 1: solo li' un suo fallimento indica un guasto della pipeline.
  Il positivo tarato a 0,05 resta su 504 origini e misura la potenza, non il funzionamento.

Il congelamento e' rinviato a una sessione nuova: riparare i bloccanti 1-3 (catena legata a `COMMIT_CONGELAMENTO`,
metadati fuori dal controllo delle chiavi, iniettata con un negativo a effetto 0), applicare D14, D15 e le 11 riserve,
test che percorrano ogni comando fino alla scrittura, poi una nuova revisione del gatekeeper. Nessun comando di
`ridisegno.py` su dati reali prima del congelamento.

---

## 2026-11-28 (6) — I3: holdout aperto una volta dopo il round 1; regimi solo su dati forward; quattordicesima passata applicata; 0 trial

Scelta di Matteo (bloccante Bb1 della quattordicesima passata, fra i due disegni coerenti con H4 proposti dal
gatekeeper): l'holdout 2024-11-11 / 2026-11-10 si apre **una volta, dopo il round 1**, coi 4 candidati (StepM a 8
colonne). I regimi dei round 2-3 si testano solo su dati forward successivi all'apertura, con una quota fissata prima
(P3); nessuna perdita dei candidati sullo sviluppo prima dell'apertura. Applicate anche le altre correzioni della
passata: correzione (2) del generatore saltata senza BUND (catena u15 (1) → (1,3) → (1,3,4)), MDE sulle origini h5 del
blocco, riproducibilita' del controllo di struttura contro la base, probabilita' predittiva nei regimi, contrazione
contro costante, descrittivi per anno con HAC, caso "positivo sopra l'80% con effetto/MDE sotto 1". Dettagli nel
[referto](../magazzino/registro/referti/proprieta_I3_struttura_2026-11-21.md), sezione "Quattordicesima passata".

---

## 2026-11-28 (5) — Ridisegno di `volatilita`: processo dei positivi **tarato sull'SPX500** (D13) e uscita per **MDE reale > 0,05** (D12); 0 trial

Dopo la revisione del codice (BLOCCA, correzioni applicate nel commit `56bdf41`, [referto del passo 2](../magazzino/registro/referti/proprieta_volatilita_ridisegno_2026-11-27.md)).
Su dati solo simulati, col processo GJR (0,02; 0,03; 0,10; 0,90) dei controlli del 13/11 un oracolo che conosce la
varianza vera batteva l'EWMA di appena 0,039 di QLIKE: il positivo tarato a 0,05 non era costruibile e il positivo
forte avrebbe scambiato un processo poco prevedibile per un guasto, la trappola del 20/11. Matteo sceglie le
raccomandazioni di Claude:
- **D13 = (a)**: i positivi simulati (VIX e GARCH) usano un **GJR stimato una volta su tutto lo sviluppo SPX500**
  (`ridisegno.py processo`, rendimenti gia' usati dalle 54 serie GARCH, 0 trial, nessun VIX), al posto dei parametri
  del 13/11. Il negativo GARCH resta l'IGARCH. Prova su parametri simulati tipici di un indice: il positivo forte
  rifiuta in 6 repliche su 6.
- **D12 = si'**: un nodo esce prima del forward anche se il suo **MDE ex ante reale** (dalla dispersione, a una coda
  alla quota del nodo su 504 origini) supera l'effetto di riferimento **0,05**: due anni non bastano a vedere l'effetto
  che conta. Regola di uscita, scritta prima della dispersione (`nodi_attivi`).

Prossimo: revisione del gatekeeper sul codice, poi il commit di congelamento con i 2 trial del VIX registrati prima del
primo calcolo, poi i comandi nell'ordine fissato.

---

## 2026-11-28 (5) — I3: BUND fuori (regola del 10% estesa al blocco), StepM studentizzato; lettura di P6 punto 2; 0 trial

Proposte del gatekeeper (tredicesima passata, B1 e B3), confermate da Matteo il 28/11. Con l'esclusione per unione il
BUND toglieva 230 sedute su 496 al blocco (origini h1 195, h5 106; senza BUND 479 e 450:
`magazzino/registro/codice/struttura/esiti/origini_blocco.json`). La regola del 10% vale ora nello sviluppo **o** nel
blocco, sui soli conteggi: esce il BUND, universo di 15 senza obbligazioni. Deviazione P5 a 0 trial ("l'avrei fatta con
qualunque esito": si', copertura). **Lettura di metodo di Matteo**: una deviazione causata da un conteggio, dopo una
dispersione senza segno che non dice nulla sullo strumento toccato, ricade in P6 punto 2, non nel 3. Test: StepM
studentizzato su 8 colonne modello × orizzonte (G4), 5.000 ripetizioni, blocco 21; positivo col DCC, soglia 80%;
contatore con una sottofamiglia e 4 trial al congelamento. Si rifanno sui 15 struttura (unione e origini), generatore,
N2 e potenza, con semi nuovi. Dettagli nel
[referto](../magazzino/registro/referti/proprieta_I3_struttura_2026-11-21.md), sezione "Decisioni B1 e B3".

---

## 2026-11-28 (4) — I3, passo 3: candidati, holdout di due anni, DCC R in avanti, universo unico; 0 trial

Scelte prese insieme (Claude propone, Matteo sceglie), dopo la sola dispersione HAC come prevede lo statuto del
[referto](../magazzino/registro/referti/proprieta_I3_struttura_2026-11-21.md) (sezione "Passo 3"): round 1 con
contrazione verso la costante, PCA a k fattori e correlazione a blocchi per classe, piu' la combinazione semplice; regimi
ai round 2-3 (P4); holdout = l'intero blocco 2024-11-11 / 2026-11-10; previsione del DCC a piu' passi con
l'approssimazione R in avanti di Engle-Sheppard; universo unico modello × orizzonte. Dettagli (pesi, regola per k,
quote) proposti e da confermare nella bozza.

---

## 2026-11-28 (3) — I3: struttura, generatore, N2 e potenza eseguiti; universo 16, N2 PASSA; 0 trial

Passi (3)-(4) del §10 sui dati, in ordine e ognuno committato prima del successivo (dettagli e numeri nel
[referto](../magazzino/registro/referti/proprieta_I3_struttura_2026-11-21.md), sezione "Dai dati alla potenza"; file in
`magazzino/registro/codice/struttura/esiti/`). Inizio comune 2019-01-22; **USTBOND fuori** per la regola del 10%;
universo di 16. Generatore: c0 GUASTO su una cella, **c1 PASSA**. **N2 unica (c1) PASSA**. Potenza: deviazioni HAC e
MDE riportati senza media ne' segno. Da leggere al verdetto: il BUND nel blocco esclude il 46% delle sedute (regola del
10% sul solo sviluppo, invariata). Bug di avvio di `potenza.py` (path) corretto dopo l'esito, nessun numero cambiato.
Stop prima del passo 3.

---

## 2026-11-28 (2) — Ridisegno di `volatilita`: **VIX del giorno prima** (D9) e **GEX fuori** dal round 1; restano due nodi su SPX500 a h = 1; 0 trial

Dopo la consultazione del gatekeeper su ORATS ([referto del passo 2](../magazzino/registro/referti/proprieta_volatilita_ridisegno_2026-11-27.md)),
Matteo sceglie le due opzioni piu' sicure:
- **D9 = (a)**: il nodo VIX usa il **VIX Cboe di chiusura del giorno prima** (s = t−1) per v_{t+1}. Il VIX delle 16:15
  di t e' un look-ahead sul giorno XNYS che chiude alle 16:00. κ_t sulle coppie (VIX_{u−1}, v_{u+1}). Un mancato rifiuto
  si legge come "VIX del giorno prima: non dimostrato, MDE = ...". ORATS non si compra per il VIX (regola d'acquisto del
  backlog §G: esiste la versione gratuita dello stesso dato).
- **GEX fuori dal round 1**: **supera la decisione 6 del 27/11** (GEX condizionato al permesso di SqueezeMetrics, su
  invito, 720 $/mese) e rende superflua D11. La quota dell'**1,25%** resta **riservata** al round 2, non passa al VIX
  (decisione 3). Il GEX torna candidato solo con una fonte del forward assicurata per iscritto (per esempio un GEX
  calcolato da noi dalle catene ORATS, con licenza confermata, acquisto coi payout e le due voci che il gatekeeper chiede
  di scrivere: ingresso e fonte). Restano la classificazione del 24/11 (sottofamiglia, parentela con H1 e ORB) e il
  divieto di usarlo come evidenza per riaprirle. Nessuna lettera a SqueezeMetrics.

**Il round 1 del ridisegno**: SPX500, h = 1, benchmark EWMA 0,94; nodi **VIX** (1,25%, V1 grezzo e V2 ricalibrato) e
**GARCH** (2,5%, GARCH, GJR, EGARCH). Riservate: GEX 1,25%; HMM e premio hanno rinunciato (27/11). Trial attesi: VIX 2
alla dispersione, GARCH 0. Prossimo: codice, test sintetici e guardie, gatekeeper sul codice, commit di congelamento.

---

## 2026-11-28 — Ridisegno di `volatilita`, passo 2: D8 (GARCH solo SPX500) e D10 (VIX grezzo senza c_t); D9 e GEX al gatekeeper con ORATS; 0 trial

Seconda bozza del passo 2 ([referto](../magazzino/registro/referti/proprieta_volatilita_ridisegno_2026-11-27.md)),
scelte prese insieme sulle raccomandazioni di Claude:
- **D8 = (a)**: il nodo GARCH (2,5%) usa **solo SPX500**, h = 1: GARCH(1,1), GJR, EGARCH, 3 serie gia' fra le 54 (0
  trial). Informata dallo sviluppo (S6, P1), dichiarata.
- **D10 = (a)**: V1 resta **senza c_t** (decisione 4 del 27/11); svantaggio di costruzione dichiarato, c riportato con la
  direzione dell'effetto.

**D9 (orario del VIX) e D11 (dispersione del GEX) restano aperte.** Il catalogo delle risorse del 27/11 (sessione
parallela, `magazzino/registro/referti/catalogo_risorse_2026-11-27.md`) riporta **ORATS**: istantanea delle opzioni USA 14
minuti prima della chiusura, dal 2007, 599 $ una tantum, licenza non verificata; e SqueezeMetrics a 720 $/mese, forse
su invito. Matteo chiede una valutazione del gatekeeper su ORATS per D9 e per la fonte del GEX prima di decidere.

---

## 2026-11-27 (5) — I3: fonti verificate sul testo; nessuna smentisce le scelte della potenza; 0 trial

Passo (2) del §10, prima del download ([`esiti/verifica_fonti.md`](../magazzino/registro/codice/struttura/esiti/verifica_fonti.md)),
sui testi di Laurent-Rombouts-Violante (CIRANO 2009s-45), Patton-Sheppard (OMI 02/07) ed Engle-Sheppard (NBER 8554).
Stein e Frobenius conservano l'ordinamento con un proxy **condizionatamente** non distorto (verificato): per I3
l'ordinamento vale rispetto all'attesa dello stimatore, col limite del §4 gia' misurato da N1. La maggiore potenza della
QLIKE e' mostrata solo nel caso univariato: **non dimostrata** nel multivariato, quindi Stein resta per la consistenza,
non per la potenza. Le fonti non trattano previsioni di correlazione: costruzione nostra, dichiarata. Per il DCC il §6
usa la prima approssimazione di Engle-Sheppard, che consigliano la seconda: scelta da fare insieme al passo 3. Nessun
cambio prima del download; stop qui fino al via di Matteo.

---

## 2026-11-27 (4) — I3: confermati l'orario di pausa e il taglio dei 9 file all'11/11; 0 trial

Prese insieme (raccomandate da Claude), prima di ogni dato, sui due punti aperti della voce 2026-11-27:
1. **orario di pausa** = barra M5 della seduta assente in **piu' della meta'** delle sedute presenti dello strumento
   in quell'anno (`dati.orari_di_pausa`); il controllo di struttura riporta le assenze di tutte le 78 barre, cosi' si
   vede quanto pesa la soglia. Cambiarla dopo il controllo di struttura e' una deviazione P5;
2. i **9 M5 della volatilita'** (ultima barra dell'11/11) restano quelli registrati e si **tagliano alla lettura** a
   2026-11-11 00:00 UTC; la regola "ultima data ≤ 2026-11-10" vale per gli 8 nuovi.
Prossimo: verifica delle fonti sul testo (ordine del §10), poi stop prima del download.

---

## 2026-11-27 (3) — I3: undicesima passata sul codice **BLOCCA**, bloccanti e riserve applicati; 74 test; 0 trial

Passata del gatekeeper sul codice del commit (1) (`f62267a`): **BLOCCA**, 2 bloccanti e 12 riserve. B1: le correzioni
del generatore e il file di N2 si potevano scegliere dopo aver visto δ; B2: la correzione (1) del generatore non
riproduceva i mancanti per orario. Applicati tutti, con i test chiesti
([referto](../magazzino/registro/referti/proprieta_I3_struttura_2026-11-21.md), "Undicesima passata"): catena delle
correzioni solo dopo un GUASTO, un solo N2, catena dei mancanti non omogenea, intervalli interrotti condizionati,
conteggi sull'universo, selezione per strumento e anno, ordine del §7, semi di N2 per configurazione, guardia contro i
CSV in N2, scaricatore con guardie e tre tentativi, ordine del §10 (fonti prima del download). Restano da confermare
con Matteo i due punti della voce sotto (orario di pausa, 9 file all'11/11). Prossimo: passata del gatekeeper sulle
correzioni; poi verifica delle fonti e, con la conferma di Matteo, il download.

**Dodicesima passata (commit `d4f978a`): PASSA CON RISERVE**, 0 bloccanti; le sei riserve sono applicate (limite della
correzione (1) dichiarato, prudente; guardie sulla storia degli esiti e sul codice invariato fra verifica, N2 e
potenza; fonti prima del download; anno vuoto che ferma lo scarico; etichetta di questa voce; R12 senza effetto). 77
test. *Etichetta corretta il 27/11: era "(2)", gia' usata dalla voce della volatilita'.*

---

## 2026-11-27 (2) — Ridisegno di `volatilita`, passo 2: le sette decisioni (periodo sigillato come sola stima, quote, VIX in due forme, h = 1, GEX condizionato, due anni); 0 trial

Consultazione di metodo del gatekeeper ([referto del passo 2](../magazzino/registro/referti/proprieta_volatilita_ridisegno_2026-11-27.md));
Matteo conferma tutte le raccomandazioni di Claude. Le prime tre e la 6-7 sono **decisioni di Matteo** (protezione,
budget, metodo); 4 e 5 sono **prese insieme** (P6 del §8ter: la 4 non e' gratis, e' informata dal descrittivo del premio).

1. **Il blocco sigillato 2024-11-11 → 2026-11-10 si legge solo come ingresso di stima** delle finestre mobili del
   forward (EWMA, c_t, ricalibrazione del VIX): nessuna perdita, nessun fattore o statistica stampati, guardia nel
   codice. Non e' un'apertura dell'holdout della pre-registrazione del 13/11, che resta senza uso come verdetto.
   Regola di protezione nuova, primo caso; precedente: I3 legge il blocco dichiarandolo.
2. **La potenza si stima sul differenziale vero VIX contro EWMA** sui dati di sviluppo, **contando i trial** delle
   varianti calcolate (C1; 2 serie con un orizzonte), dopo il commit di congelamento e con una guardia su media e
   segno. Prima, il controllo di dimensione (bootstrap del differenziale riportato a media zero, lunghezza del forward,
   criterio <= 2 × quota).
3. **Quote: VIX 1,25% (dal nodo del premio), GEX 1,25% (dal nodo HMM), GARCH 2,5%.** HMM e premio **rinunciano** al
   loro test forward. Famiglia al 5%. Se il GEX esce, la sua quota resta riservata e non passa al VIX.
4. **VIX grezzo e ricalibrato insieme nello SPA studentizzato**; ricalibrazione a un parametro (ΣRV/ΣIV) su 1.000
   giorni, come c_t; dichiarata come informata da asimmetria e curtosi del premio (13/11). a + b·IV escluso.
5. **Un solo orizzonte, h = 1** giorno di borsa.
6. **GEX condizionato**: disegno congelato nella pre-registrazione, attivazione con un'aggiunta datata prima di
   raccogliere i dati, **scadenza 2027-01-31** per un permesso scritto del fornitore (lo chiede Matteo), senza il quale
   esce.
7. **Forward di due anni** dall'approvazione della pre-registrazione, MDE ex ante ed ex post, nessuna estensione.

Anche: il descrittivo del premio (asimmetria e curtosi) si ricalcola con uno script versionato prima del 13/12 (stessi
numeri gia' visti, 0 trial). Prossimo: referto del passo 2 con le scelte tecniche, commit di congelamento.

---

## 2026-11-27 — I3: codice del commit (1) sui dati scritto, **non eseguito**; due punti di misura nuovi da confermare; 0 trial

Codice della parte sui dati di I3 coi requisiti del commit (1) del
[referto](../magazzino/registro/referti/proprieta_I3_struttura_2026-11-21.md) (sezione "Codice del commit (1) sui
dati"): guardie, scaricatore con date fisse, loader, controllo di struttura a soli conteggi, parametri del generatore
dai conteggi, verifica del generatore, N2 e potenza; 60 test sintetici verdi. Nessun download, nessun file di prezzi
letto. Trovato da un test e corretto: senza origini la potenza dava una deviazione non definita invece di fermarsi.

**Da confermare insieme** (gratis, prima di ogni dato): (1) **orario di pausa** = barra assente in piu' della meta' delle
sedute presenti dell'anno (il §3 non definiva una pausa; proposta di Claude); (2) i 9 M5 della volatilita' arrivano
all'11/11 e si tagliano alla lettura, mentre la regola "ultima data ≤ 2026-11-10" vale per gli 8 nuovi.

Prossimo: passata del gatekeeper sul codice; poi, con la conferma di Matteo, il download degli 8 strumenti.

---

## 2026-11-24 (8) — I3: positivo a h = 5 **scatta** (h = 5 resta); decima passata **PASSA CON RISERVE**, riserve applicate; 0 trial

**Prova del positivo a h = 5** (un solo tentativo, regola scritta prima; commit `b2c29c8`, 14.500 sedute, 500
repliche, seme 20261130): **scatta**, mediana di δ per la costante −3,79 a h = 5, nessuna replica senza campione,
guardia 0 su 500: **h = 5 resta in I3**, soggetto alla decadenza sullo sviluppo vero
([referto](../magazzino/registro/referti/proprieta_I3_struttura_2026-11-21.md), "Prova del controllo positivo a h = 5").

**Decima passata del gatekeeper (commit `d97f47b`): PASSA CON RISERVE**, 0 bloccanti; B1, B2 e R1-R10 della nona
chiusi; la scelta sulle chiusure anticipate (fuori dall'indice) e' coerente con la misura. Otto riserve di testo,
applicate: regole delle correzioni (3) e (4) del generatore, probabilita' condizionate per non contare due volte le
sedute mancanti, chiavi del requisito 5 per le correzioni (1) e (2), §3 allineato al §10, versioni dell'esito del
24/11, "5 sedute" piene nel pacchetto, cella unita degli anni corti. **Scelta presa insieme sulla riserva 1**: in un
orizzonte che resta, una replica senza campione conta come δ sotto −τ (lato prudente). 31 test.

**Prossimo**: il codice del commit (1) sui dati, coi requisiti del referto, poi la passata del gatekeeper sul codice;
nessun download prima della conferma di Matteo.

---

## 2026-11-24 (7) — Ridisegno di `volatilita`, passo 1: VIX e GEX **sottofamiglie di `volatilita`**, solo SPX500; la lettura del bersaglio prevale sulla teoria per il GEX; 0 trial

Passo 1 del §8ter per il ridisegno ([referto](../magazzino/registro/referti/grandezze_volatilita_ridisegno_2026-11-24.md)).
Prima passata del gatekeeper: **BLOCCA**, un bloccante e nove riserve applicate nel referto. Decisioni prese insieme
(raccomandate da Claude), gratis per P6 (1): nessun dato gia' visto le riguarda, salvo D2 (sotto).

- **D0 — il GEX in `volatilita`, non riapertura di H1** (bloccante B1). Per il GEX due regole del §3 divergevano:
  "stessa grandezza" (bersaglio = varianza) lo porta in `volatilita`; "stessa teoria" (DECISIONS 2026-10-25 (8)) ne
  farebbe un trial di `momentum_ultima_mezzora` (H1, CLOSED il 12/10), che poggia sulle stesse coperture di gamma.
  **Prevale il bersaglio**: la teoria e' la stessa ma la proprieta' prevista e' diversa (H1 il segno del rendimento a
  fine giornata, il GEX la varianza del giorno dopo), e un esito sull'una non dice niente sull'altra. La parentela
  `parente` verso `momentum_ultima_mezzora` (e verso `opening_range`, per l'ipotesi di Siento in F1) si dichiara a mano
  nella pre-registrazione e nel campo `parentela`: `--check` non lo impone. Precisazione della regola, solo per questo
  caso: **stessa teoria, proprieta' prevista diversa = parentela, non stessa famiglia**; un caso nuovo si decide qui.
  Puntatore nel LIFECYCLE §3 (riga della teoria), "primo caso", come per l'ADX. **Nell'altra direzione** (riserva R2
  della seconda passata): un esito del GEX dentro `volatilita` **non** e' evidenza esterna (§7) per riaprire
  `momentum_ultima_mezzora` o `opening_range`; H1 o l'ORB condizionati al segno del GEX sono un **filtro su una famiglia
  CLOSED**, cioe' una riapertura di quella famiglia sul binario `strategie`, non un trial di `volatilita`.
- **D1 — VIX e GEX sono sottofamiglie** del ridisegno di `volatilita` (S6: proposte dopo gli esiti delle altre, si
  contano e si testano su dati futuri). **Il GEX e' ammesso ma non ancora testabile**: supera il "solo scaricamento
  manuale" della voce (3) di oggi solo per il periodo forward, dove servono istantanee periodiche datate (sha256, data
  di scarico, confronto sui giorni in comune) compatibili coi termini, o un permesso scritto del fornitore. Si decide al
  passo 2, **prima** di assegnare al GEX una quota; senza, il GEX esce dal ridisegno.
- **D2 — solo SPX500** per entrambi (il GEX esiste solo per l'S&P 500; per il VIX la potenza coppia per coppia,
  lezione del 20/11). Proposta dopo aver visto le perdite di sviluppo della famiglia: si dichiara nella
  pre-registrazione.

Prossimo: seconda passata del gatekeeper sul referto, poi il passo 2 (proprieta' e potenza: VIX grezzo o ricalibrato,
orizzonti, quote dai nodi riservati, istantanee e licenza del GEX, ordine della stima di potenza).

---

## 2026-11-24 (6) — I3: nona passata applicata nel referto; codice sintetico aggiornato (30 test); prova del positivo a h = 5 pronta; 0 trial

Applicate nel [referto](../magazzino/registro/referti/proprieta_I3_struttura_2026-11-21.md), prima del commit di
congelamento (gratis per P6 del §8ter, punto 1), le scelte della voce (5) e le riserve della nona passata:
- **B1**: verifica del generatore per celle strumento × anno **e per anno sull'esclusione per unione**, p bilaterale
  binomiale sotto 0,05 / numero di celle, anni sotto 60 sedute uniti al vicino;
- **B2**: positivo a h = 5 con un solo tentativo (14.500 sedute, seme 20261130); se non scatta, h = 5 esce da I3;
- **R5**: correzioni del generatore (3) seduta mancante per tutti e (4) quota giornaliera di nulli dall'istogramma,
  solo dai conteggi;
- riserve: limite del positivo (R1), origine con 1 + h sedute (R3), **chiusure anticipate tolte dall'indice delle
  sedute** (R4: proposta di Claude, rivedibile gratis finche' non c'e' il commit), rollover e pause su entrambe le
  griglie (R6), decadenza sui dati veri (R7), regola dei semi (R8), 4 test nuovi (R9), pulizia e versioni negli esiti
  (R10).
Prossimo: commit, prova del positivo a h = 5, decima passata del gatekeeper; solo dopo la parte del commit (1) sui dati.

---

## 2026-11-24 (5) — I3: scelte prese insieme sulla nona passata (verifica corretta per le celle, prova del positivo a h = 5, difetti comuni nella verifica); 0 trial

Prese insieme, gratis per P6 del §8ter (prima del commit di congelamento), sui bloccanti e su R5 della nona passata
(voce sotto):
1. **B1**: nella verifica del generatore una cella strumento × anno fallisce se il p bilaterale binomiale del conteggio
   vero, sotto Bin(n_anno; q̂) con q̂ dai 200 anni simulati, scende sotto **0,05 / numero di celle**; le celle con meno di
   circa 60 sedute (anni parziali) si **uniscono all'anno vicino**.
2. **B2**: una **prova del controllo positivo a h = 5** con lo stesso difetto (5% su 17, L = 3), su una serie piu' lunga
   fissata prima della corsa (per esempio 10 × 1.450 sedute), **un solo tentativo**, seme nuovo; se non scatta, **h = 5
   esce da I3**.
3. **R5**: nella verifica la **quota di esclusione per unione per anno**; due correzioni ammesse in piu': **seduta
   mancante per tutti** e **quota giornaliera di nulli** dall'istogramma dei conteggi per strumento e anno (solo
   conteggi, nuova chiave ammessa nel requisito 5).
Da applicare al referto (§9 e requisiti) con le riserve R1, R3-R10, prima del codice del commit (1) e della prova a h = 5.

---

## 2026-11-24 (4) — I3: nona passata del gatekeeper **BLOCCA** la parte sui dati (tolleranza per cella, nessun positivo a h = 5); 0 trial

Nona passata su testo e codice sintetico (commit `f916dcc`, 26 test verdi): testo e codice reggono, ma il commit (1) sui
dati non si scrive prima di chiudere due bloccanti: **B1** la tolleranza della verifica del generatore, valutata su circa
102 celle strumento × anno senza correzione, fa uscire una cella per caso nel 27-35% delle corse (errore della proposta
del gatekeeper all'ottava passata); **B2** nella configurazione congelata il controllo positivo non e' mai stato visto
scattare a h = 5 (campione insufficiente in 500 repliche su 500). Dieci riserve, fra cui: il positivo e' stato scelto
fra righe di cui si sapeva che scattavano (R1); la frase della voce 2026-11-24 sulle prove sintetiche che "passavano"
con la misura a 30 minuti e' **falsa** per la configurazione congelata, dove la validita' sta sui 15 minuti: la
giustificazione della misura e' **non riverificata** (R2, questa voce la corregge); origine valida con 1 + h sedute non
dichiarata (R3); chiusure anticipate (R4); difetti comuni fra strumenti nella verifica (R5). Dettaglio e proposte nel
[referto](../magazzino/registro/referti/proprieta_I3_struttura_2026-11-21.md), sezione "Nona passata". Le scelte per B1,
B2 e R5 si prendono insieme (gratis per P6 del §8ter: prima del commit di congelamento).

---

## 2026-11-24 (3) — Opzioni come **lente** sui mercati che tradiamo: entrano in I1 come previsori di volatilita'; i livelli delle opzioni no; 0 trial

**Origine.** Idea di Matteo dopo un'intervista (Words of Rizdom, ex market maker di opzioni; trascrizione nell'hub,
`knowledge/raw/yt/words-of-rizdom/`, scheda in `knowledge/sources/yt/`): usare il materiale sulle opzioni, finora
evitato perche' non le tradiamo, per **leggere** i mercati che tradiamo. Prese insieme (raccomandate da Claude),
rivedibili gratis finche' i dati del ridisegno della volatilita' non sono visti.

**La tesi, corretta.** Non "gli istituzionali muovono il mercato con le opzioni": i **dealer** coprono per obbligo
le opzioni che vendono, e il loro posizionamento in gamma **amplifica o smorza** un movimento, senza dargli una
direzione (lo dice la fonte stessa, 0:18:42). Stato: `quarantena`. La fonte vale **una** conferma, allineata con chi
vende i livelli, senza numeri, con errori tecnici (0:13:47, "la gamma e' il decadimento").

**Decisioni.**
1. **Due lenti entrano in [backlog §I1](BACKLOG_RICERCA.md) come concorrenti dell'EWMA nel ridisegno**: la
   volatilita' implicita (VIX, gia' in casa D1 1990 → 2026) e il **segno della gamma dei dealer** (proprieta': con
   gamma positiva la varianza realizzata del giorno dopo e' piu' bassa). Sono predittori nuovi: si dichiarano nella
   pre-registrazione del ridisegno, **prima** dei dati, e passano dal gatekeeper; l'holdout sigillato dal 2024-11-11
   resta escluso (§7.7/§8).
2. **I livelli delle opzioni (call wall, put wall, volatility trigger) come segnali di trade: no, oggi.** Storico a
   pagamento; e' di nuovo "il prezzo reagisce a un livello" ([I5](BACKLOG_RICERCA.md), 384 trial, nessuna reazione
   oltre il caso); il meccanismo delle coperture vicino alla chiusura e' gia' CLOSED in H1 (2026-10-12 (2)).
   Meccanismo diverso dai livelli di prezzo, quindi formalmente una famiglia nuova: riapre solo con dati di
   posizionamento e scheda scritta.
3. **Fonte del segno della gamma, verificata il 24/11:** SqueezeMetrics pubblica un CSV giornaliero `date,price,dix,gex`
   dal 2011-05-02 (letto fino al 2014-01-10; ultima data non confermata), raggiungibile senza login. I termini d'uso
   **vietano il prelievo sistematico** e non danno licenza: un solo scaricamento manuale, fuori da git (repo
   pubblico), e nessuna ridistribuzione nei pacchetti ai soci senza permesso scritto.

**Il punto debole, da dire nella pre-registrazione.** La GEX non osserva il posizionamento dei dealer: lo
**ipotizza**. Il white paper SqueezeMetrics (dicembre 2017) assume dealer **lunghi di call e corti di put**,
giustificandolo "in modo circolare" con gli effetti della GEX stessa; la fonte dell'intervista assume dealer **corti**
sulle call ai "call wall" (0:17:39). Due convenzioni opposte sullo stesso libro: misurano la nostra ignoranza
([[feedback_convenzioni_implicite]]). Il test misura la **previsione** della serie pubblicata, non il meccanismo.

---

## 2026-11-24 (2) — I3: un **orizzonte senza campione decade** (non e' un guasto); 0 trial

Seconda volta delle prove prima del commit (commit `bffefae`, due griglie, semi 20261128 e 20261129): verifica del
processo **passata** (0 rifiuti su 500); controllo positivo: la regola su δ **scatta a 1 seduta** (mediana −2,44), ma a
5 sedute il campione e' insufficiente in **500 repliche su 500**: con prezzi fermi diffusi l'esclusione per unione non
lascia quasi nessuna finestra di cinque sedute intere. Per la regola scritta, GUASTO.

**Decisione presa insieme** (raccomandata da Claude; gratis, P6 del §8ter punto 1; presa dopo aver visto il GUASTO del
controllo positivo, sintetico, e dichiarata come tale): un orizzonte con campione insufficiente in piu' della meta'
delle repliche **decade ed esce da I3**; N2 decide sugli orizzonti rimasti; se decadono tutti, GUASTO. Sui dati veri un
orizzonte con meno di 50 origini comuni nello sviluppo esce dopo i conteggi, prima della potenza. Alternative scartate:
ridefinire di nuovo il controllo positivo (sarebbe adattarlo al suo esito) e un bersaglio a 5 sedute sulle sole valide
(definizione meno pulita, altra prova).

---

## 2026-11-24 — I3: **due griglie**, validita' e difetti sui 15 minuti, misura sui 30; semi nuovi per le prove; 0 trial

Le due prove prima del commit di congelamento del 23/11 (commit `083db54`, 500 repliche, dati sintetici): **verifica
del processo passata** (0 rifiuti su 500 nel gemello sincrono); **controllo positivo GUASTO**, campione svuotato in 500
repliche su 500. Con tutto a 30 minuti (13 rendimenti) un solo prezzo mancante supera la soglia del 90% e 4 nulli quella
del 25%, e l'esclusione per unione su 17 strumenti fa cadere quasi ogni seduta. Il difetto del controllo positivo
l'aveva tarato Claude su prove con fermi generati sui quarti d'ora: errore di Claude
([referto](../magazzino/registro/referti/proprieta_I3_struttura_2026-11-21.md), "Prove prima del commit").

**Decisione presa insieme** (raccomandata da Claude; gratis, P6 del §8ter punto 1): **validita' dello strumento-giorno,
conteggi e generatore dei difetti restano sulla griglia a 15 minuti** (90% e 25% sui 26 rendimenti, regole del 21/11);
**solo la misura** (RV, D, s, Σ) usa un prezzo su due, **30 minuti con Bartlett a 2 ritardi**. E' il disegno delle prove
sintetiche in cui la misura a 30 minuti passava. Controllo positivo: 5% fisso su tutti i 17, catena di 3 quarti d'ora.
**Semi nuovi** per le due prove (20261128 e 20261129): quelli del 23/11 sono gia' stati usati. Gli esiti del 23/11
restano nel loro file.

---

## 2026-11-23 (4) — I3: misura a **30 minuti con Bartlett a 2 ritardi**, scelta prima di ogni dato dopo le prove sintetiche dei rimedi; ottava passata applicata; 0 trial

**Ottava passata del gatekeeper (commit `dba01af`): BLOCCA**, 1 bloccante (la verifica del generatore usciva nella
stessa corsa di δ, con tolleranza senza rumore di campionamento e correzioni senza limite) e 6 riserve. Fra queste, la
R4: su numeri inventati i prezzi fermi favoriscono la costante anche a quota fissa, quindi con la misura a 15 minuti N2
avrebbe probabilmente rifiutato.

**Prove sintetiche dei rimedi** (codice nuovo in `magazzino/registro/codice/struttura/`, 60 repliche per riga, numeri
inventati; tabella nel [referto](../magazzino/registro/referti/proprieta_I3_struttura_2026-11-21.md), sezione "Prove
sintetiche"). A 15 minuti nessun numero di ritardi porta δ sopra −0,5 gia' col 5% di prezzi fermi su 7 strumenti, e con
quote piu' alte le esclusioni svuotano il campione. **30 minuti con Bartlett a 2 ritardi** passa col 5% su 7 (δ −0,36 /
−0,46) e con la rampa al 10%, con la guardia pulita; rifiuta col 5% su tutti i 17. A 30 minuti con 3-4 ritardi la
guardia si rompe. Errore di Claude trovato nella prova: la soglia della guardia era fissa a 35 anche con 60 repliche;
corretta (dipende dalle repliche).

**Decisione presa insieme** (raccomandata da Claude; gratis, P6 del §8ter punto 1): la misura di base diventa
**rendimenti a 30 minuti** (13 per seduta) con **Bartlett a 2 ritardi**. Costo dichiarato: bersaglio piu' rumoroso, MDE
piu' grande, Σ giornaliera singolare con 17 strumenti (il differenziale di Stein non ne ha bisogno). Rimedio rimasto
dopo i conteggi: uscita dello strumento con piu' prezzi fermi, fino a tre; finiti i rimedi I3 si ferma al passo 2 e si
torna a Matteo. Controllo positivo ridefinito: 5% fisso su tutti i 17.

**Ottava passata applicata**: verifica del generatore in uno script a se' prima delle repliche, tolleranza col rumore
di campionamento, due correzioni ammesse in ordine; δ in unita' di errore standard (non di MDE); MDE con δ > 0;
intersezione delle origini; rimedi completi. Correzioni del generatore trovate dai test: la catena dei prezzi fermi
parte dalla distribuzione stazionaria (prima la quota di nulli usciva 8,8% invece del 10%) e usa la durata che
riproduce quella contata, troncata a inizio e fine seduta.

---

## 2026-11-23 (3) — I3: settima passata **BLOCCA**; N2 decide sullo **spostamento appaiato** (τ = 0,5), con controllo positivo; 0 trial

Settima passata del gatekeeper sul referto (commit `f8654d0`): **BLOCCA**, 1 bloccante, 8 riserve. **B1**: con il
processo scelto in (2) l'EWMA e' quasi il previsore ottimo, quindi un difetto di misura doveva ribaltare tutto il
distacco perche' una replica rifiutasse: N2 passava per costruzione, anche con difetti che sposterebbero un confronto
vero di quasi due volte il fattore MDE (prova del gatekeeper su numeri inventati). Il gatekeeper lo attribuisce anche
alla propria sesta passata.

**Decisioni prese insieme** (raccomandate da Claude, sulla proposta del gatekeeper; rivedibili col costo di P6 del
§8ter, oggi gratis: punto 1):
1. N2 decide su δ, lo spostamento del differenziale "costante meno EWMA" dovuto ai difetti, misurato contro il gemello
   sincrono in unita' di un anno di holdout (n_h = 247 sedute dal calendario). **Rifiuta per misura se la mediana di δ
   e' sotto −0,5** in un orizzonte (τ = 0,5 fra 0,25, 0,5 e 1). Uno spostamento a favore dell'EWMA si riporta e non
   ferma. Prima del commit, un **controllo positivo** sintetico deve far scattare la regola.
2. La **persistenza** si calcola e si riporta, ma **non decide**.
Il gemello sincrono resta come guardia sul processo (GUASTO oltre 35 repliche su 500 per orizzonte). Riserve R1-R8
applicate nel [referto](../magazzino/registro/referti/proprieta_I3_struttura_2026-11-21.md) (§9 e sezione della
settima passata): numero corretto della soglia di prima, descrizione dello 0,112, catena dei prezzi fermi, mancanti
sulle sole sedute presenti, universo fisso nelle repliche, semi e flussi, lettura appaiata nella ripetizione,
verifica del generatore e rimedi ammessi elencati prima. Debito nuovo per Matteo: riga della Checklist 10 "un negativo
deve poter rifiutare, con il suo controllo positivo".

---

## 2026-11-23 (2) — I3: riserve R1-R6 della sesta passata **applicate**; processo di N2 sulla correlazione con **gemello sincrono**; 0 trial

⚠️ *Corretto da DECISIONS 2026-11-23 (3):* la soglia con Bonferroni (36 repliche) e' superata dalla regola su δ; il "~17%" era sbagliato (la soglia di prima dava ~11,6% sui quattro confronti). Testo originale:

Testo del [referto](../magazzino/registro/referti/proprieta_I3_struttura_2026-11-21.md), prima del commit di
congelamento e di ogni dato (P6 del §8ter, punto 1: gratis).

**R1, presa insieme** (opzione A fra tre, raccomandata da Claude). Il processo di prima (ricorsione EWMA sulla matrice
intera) muoveva la diagonale e degenerava: su numeri inventati costante e persistenza battevano l'EWMA in 180 e 150
repliche su 200 **senza difetti di misura**, quindi il negativo non valeva. Ora: correlazione vera
Q_t = 0,01·R̄ + 0,06·S_{t−1} + 0,93·Q_{t−1}, con S la correlazione dei 26 rendimenti veri del giorno prima; diagonale
esattamente 1 e autovalore minimo ≥ 0,143 volte quello di R̄, per costruzione; R̄ a blocchi dalle correlazioni D1 di A1
(azioni 0,791, energia 0,443, cambi 0,050, il resto 0,112). Ogni replica gira anche **senza difetti** (gemello
sincrono, stessi rendimenti veri): un rifiuto col solo gemello difettoso si legge come distorsione della misura, uno del
gemello sincrono come processo non valido (GUASTO). Il gemello sincrono deve stare sotto la soglia in una prova
sintetica prima del commit. Le altre due opzioni: EWMA sulla correlazione rinormalizzata (nessuna garanzia di non
degenerare, scivola via dai blocchi); stesso processo con regola appaiata (troppo sensibile per l'uso).
**R2** generatore dei buchi in tre componenti dai conteggi dello sviluppo (sedute mancanti, prezzi mancanti per ora,
prezzi fermi con durata). **R3** un solo elenco delle scelte rinviate. **R4** "sui dati reali" nello statuto. **R5**
Bonferroni sui quattro confronti: rifiuta oltre **36 repliche su 500**; la soglia di prima lasciava un falso allarme
fino al ~17% sui quattro. **R6** requisiti del commit (1) completati (N2, byte, `git=False` solo nei test, data limite
anche per il controllo di selezione, test nuovi). Correzione di citazione: il +0,791 di A1 viene da cinque indici, non
da venti. Debiti per Matteo invariati (primitiva comune in `motore/core`; riga della Checklist 10 sui negativi che
degenerano).

---

## 2026-11-23 — Strategie dei soci in `esercizio/motore_profitto/`; un solo ingresso per il materiale; 0 trial

**Decisioni di Matteo (23/11).**
1. Le strategie che i soci hanno testato e tengono accese sulle prop entrano in `esercizio/`, nella cartella
   [`motore_profitto/`](../esercizio/motore_profitto/README.md). Il pacchetto contiene l'EA MT5 `PortafoglioIntraday` e
   i bot NinjaTrader sui futures. La regola 3 di [`esercizio/README.md`](../esercizio/README.md) ora ammette il
   verdetto dei soci, scritto come tale: `trad` non l'ha verificato, coerente con la divisione dei ruoli del 09/11.
2. Sul suo conto prop CFD (2-Step 15k, MT5) Matteo usa solo l'EA MT5, con il preset BIL riscalato a 15k
   (`BIL_FN15K`). I bot NinjaTrader leggono il volume dei futures e il cuscinetto ha il drawdown del conto futures
   scritto nel codice. EA acceso il 23/11, settimana di prova a PC acceso, poi VPS. La scelta di accendere e' di
   Matteo, sull'EV dei payout.
3. `entrata/`, cartella d'arrivo creata per necessita' e fuori da git, e' **cancellata**. Il materiale entra solo da
   [`Da distillare/`](Da%20distillare/README.md). Il suo protocollo non copriva questo caso. Ora ha tre aggiunte: una
   riga per i pacchetti operativi dei soci; il codice si confronta con un diff e i binari non si tengono; si può usare
   un file prima di smistarlo.

---

## 2026-11-22 — I3 passo 2 **chiuso** (sesta passata: PASSA CON RISERVE); sessione registrata; 0 trial

Sesta passata del gatekeeper sul passo 2 (commit `7259c62`): **PASSA CON RISERVE**. N2 gira dopo i soli conteggi; il
passo 2 e' chiuso fino al commit (1) del §10. Il commit (1) non sara' approvato senza le riserve R1-R6, elencate nel
[referto](../magazzino/registro/referti/proprieta_I3_struttura_2026-11-21.md) (sezione della sesta passata): la piu'
grossa e' R1, il processo simulato di N2 che con la ricorsione EWMA come processo vero degenera; serve una scelta
presa insieme prima di scrivere il codice. Sessione chiusa qui (limite di contesto e di spesa), ripresa in una sessione
nuova dalle riserve.

---

## 2026-11-21 (9) — I3: il controllo **N2 gira prima della potenza**, fissato per intero ora; requisiti del codice; 0 trial

**Quinta passata del gatekeeper sul passo 2 (commit `980a839`): BLOCCA**, 1 bloccante: N2 (la misura e' distorta dalle
quotazioni non sincrone?) era configurato al passo 3, quindi girava dopo la dispersione HAC, e il "ritorno gratuito al
passo 2" dopo un suo rifiuto era in realta' un cambio dopo un'uscita (punto 3 di P6 del §8ter). Il gatekeeper lo
attribuisce in parte alla sua riserva precedente.

**Decisione presa insieme**: **N2 gira dopo il controllo di struttura e prima della potenza**, fissato ora per intero
([referto](../magazzino/registro/referti/proprieta_I3_struttura_2026-11-21.md) §9): volatilita' costanti (l'EWMA e'
esatta), attesa della matrice misurata con la ricorsione EWMA 0,94, prezzi fermi e mancanti per strumento e per anno dai
conteggi dello sviluppo; EWMA contro costante e persistenza; Diebold-Mariano a una coda al 5% con HLN e HAC; 500
repliche; rifiuto se la quota supera il limite alto dell'intervallo binomiale al 95% (circa 6,9%). Se rifiuta si torna
al passo 2 a 0 trial; dopo il passo 3 N2 si ripete sui candidati, con conseguenze scritte prima. Riserve applicate: un
solo elenco delle scelte rinviate; conseguenze del G9 prima di qualunque configurazione; guardia "nessun canale" (media,
segno e perdite non escono da nessuna parte, nemmeno in cache); fine dei dati al 2026-11-10 nello scarico e nel loader.
I **requisiti del commit (1)** elencati dal gatekeeper (guardie, versioni, sha256, uscite ammesse, test sintetici) sono
nel referto.

---

## 2026-11-21 (8) — P6 del §8ter **precisato**: prime scelte dopo un'uscita e guardie fra le protezioni; I3 passo 2: zeri, ordine del G9; 0 trial

**Quarta passata del gatekeeper sul passo 2 (commit `2885c53`): BLOCCA**, 1 bloccante, in parte dovuto al testo di P6 che
il gatekeeper stesso aveva proposto: P6 non regolava le scelte fatte **per la prima volta** dopo un'uscita (le scelte del
passo 3 dopo la dispersione HAC), e la guardia "non stampare media e segno" non era fra le protezioni. Via aperta:
togliere la guardia come deviazione a 0 trial, leggere il segno, scegliere i candidati con verdetto confermativo.

**Correzione** (chiude il buco, non aggiunge liberta'; tocca il testo di P6 confermato da Matteo in (7), che puo'
rivederla): P6 punto 3 vale anche per le scelte fatte per la prima volta dopo un'uscita, salvo quelle rinviate in modo
esplicito dal referto del passo 2 (per I3: il passo 3 dopo la sola dispersione HAC, e solo se nient'altro su perdite o
differenziali e' stato visto); le **guardie che nascondono un risultato** sono regole di protezione. Nel
[referto](../magazzino/registro/referti/proprieta_I3_struttura_2026-11-21.md) le protezioni di I3 sono elencate (guardie
del §10, diagonale non riportata, impegni del §8, la costante che non diventa lo strumento consegnato). Riserve: zeri
contati sui soli rendimenti osservati; **N2 del G9 si calcola e si legge per primo e da solo** (tarato su soli
conteggi); conseguenze delle altre uscite del G9, DCC sul bersaglio alternativo e mancanti per anno in N2 al passo 3,
prima che N1 e il positivo girino. P6 si cita come "P6 del §8ter" (la sigla P6 e' anche un campo della scheda dall'hub).
Debito (decide Matteo): la Checklist 10 a G2 cita P5 ma non P6.

---

## 2026-11-21 (7) — **P6 "costo di un cambio"** nel LIFECYCLE; statuto ristretto a misura e disegno; I3 passo 2: matrice, G9, riscaldamento, pause; 0 trial

**Terza passata del gatekeeper sul passo 2 (commit `c84fa77`): BLOCCA**, 1 bloccante: lo statuto della voce (6), come
scritto da Claude, rendeva rivedibili gratis anche regole di protezione (per esempio "ridisegno della volatilita' solo su
dati futuri", bloccante del 20/11, perche' l'holdout non e' mai stato letto) e verdetti gia' dati (l'uscita dei nodi
GARCH e HMM); non diceva che una variante nata dopo le perdite e' esplorativa (P1) ne' che dopo l'holdout non si sceglie
(H5). Errore di Claude.

**Decisioni** (prese insieme, sotto lo statuto corretto):
1. **P6 nel LIFECYCLE §8ter** (Matteo conferma il testo del gatekeeper): scelte di misura e di disegno rivedibili; gratis
   prima del commit di congelamento se nessun dato gia' visto le riguarda; deviazione P5 dopo il commit o dopo soli
   conteggi; dopo perdite o differenziali solo i cambi previsti prima, gli altri sono varianti contate ed esplorative;
   nessuna scelta dopo l'holdout. **Regole di protezione e verdetti non sono scelte**: cambiano solo col §7 o con una
   decisione di metodo di Matteo che dichiari cosa ha visto. Lo statuto della voce (6) e' ristretto di conseguenza.
2. **Rendimento mancante = zero** nei prodotti della matrice giornaliera: la matrice di Bartlett resta semidefinita
   positiva per costruzione; l'attenuazione della diagonale la assorbe il fattore di scala.
3. **Parametri GJR del controllo negativo stimati sullo sviluppo**, solo dopo il commit di candidati e quote, e non
   riportati (come il DCC del positivo).
4. **Pausa di quotazione dentro la seduta USA**: si toglie ogni giorno il rendimento che la attraversa (conta come
   mancante); lo strumento resta se rispetta le soglie.
Le altre riserve (due configurazioni del negativo, bersaglio alternativo definito ora, riscaldamento con finestre una
dentro l'altra, inizializzazioni, campione del positivo) sono scritte nel
[referto](../magazzino/registro/referti/proprieta_I3_struttura_2026-11-21.md). Mappa (01) e `_modifiche.md` aggiornati.

---

## 2026-11-21 (6) — Statuto: le decisioni della sessione sono **prese insieme e rivedibili**, col costo del cambio dichiarato; I3 passo 2 dopo la seconda passata; 0 trial

⚠️ *Corretto da DECISIONS 2026-11-21 (7):* lo statuto sotto vale **solo per le scelte di misura e di disegno**, con i costi della regola **P6** (LIFECYCLE §8ter); regole di protezione e verdetti ne sono esclusi. Testo originale:

**Statuto (Matteo, 21/11).** Le decisioni tecniche di questa sessione (20-21/11, voci 2026-11-20 e 2026-11-21 (1)-(6))
sono **prese insieme da Matteo e Claude**, con un margine d'errore dichiarato: Matteo non ha ancora una comprensione
profonda di questi strumenti. Sono **falsificabili e rivedibili**, non fissate per sempre. Il protocollo resta e dice
quanto costa cambiarle: **gratis** prima di leggere i dati che la scelta tocca (voce nuova qui); **deviazione**
dichiarata (P5) dopo aver letto i dati ma prima di vedere perdite o esiti; **variante contata** (C3) dopo averli visti.
Un commit "prima di ogni dato" segna da dove un cambio smette di essere gratis, non rende la scelta immutabile.

**I3 passo 2, seconda passata del gatekeeper (commit `0721a6a`): BLOCCA**, 1 bloccante (fattore di scala e correzione di
Bartlett stimavano due diagonali diverse: corretto mettendo nel fattore la diagonale del bersaglio, come c_t), 9 riserve
applicate nel [referto](../magazzino/registro/referti/proprieta_I3_struttura_2026-11-21.md). Decisioni prese insieme:
1. il fattore di scala porta la diagonale a 1 **in media**, non giorno per giorno: il limite **si misura nel G9** con
   volatilita' marginali che l'EWMA sbaglia; se il controllo negativo rifiuta oltre la sua quota, prima di ogni trial il
   bersaglio passa alla correlazione realizzata;
2. finestre fisse (fattore di scala, costante, DCC) di **500 sedute**: la storia comune parte intorno al 2019, e con 1.000
   lo sviluppo sarebbe di circa 470 sedute;
3. rollover dei CFD su futures senza calendario del fornitore: si assume il cambio **alla riapertura serale**, fuori dalla
   seduta USA, come verificato per il WTI;
4. le regole di misura proposte da Claude (Bartlett su tutta la matrice, 90% dei rendimenti per giorno, chiusure
   anticipate escluse, 25% di rendimenti nulli, strumento fuori oltre il 10% di sedute mancanti, DAX, convenzione dei
   prezzi) adottate insieme, sotto lo statuto sopra.

---

## 2026-11-21 (5) — I3 passo 2: misura intraday, perdita di **Stein**, benchmark **EWMA 0,94**, fattore di scala; gli 8 strumenti nuovi **si spendono per I3**; 0 trial

Passo 2 di I3 ([referto](../magazzino/registro/referti/proprieta_I3_struttura_2026-11-21.md)). Classe: nessuna (misura
di rischio). Prima bozza (commit `5ad5b98`) bloccata dal gatekeeper: **4 bloccanti** (scala del bersaglio: con la
diagonale ≠ 1 la Stein premia correlazioni sbagliate; dati letti per la potenza prima di congelare le scelte; controllo
G9 mancante; dichiarazione falsa "I3 non calcola statistiche di volatilita'") e 8 riserve, applicati nel referto.

**Decisioni di Matteo** (fra opzioni proposte da Claude, tutte le raccomandate):
1. **Bersaglio**: matrice di correlazione dei rendimenti a 15 minuti nella **seduta USA** (9:30-16:00 New York), orizzonte
   **1 e 5 giorni**, sugli M5 Dukascopy.
2. **Perdita di Stein** (QLIKE multivariata), Frobenius solo come lettura; fonti in quarantena, da verificare sul testo
   prima della corsa della potenza.
3. **Benchmark del verdetto: EWMA 0,94** delle matrici realizzate; riferimenti costante (1.000 sedute) e persistenza;
   DCC(1,1) come benchmark forte.
4. **Blocco 2024-11-11 → 2026-11-10 degli M5 letto da I3, dichiarandolo**: una fonte comprata in futuro che lo copra non
   conta piu' come mai toccata (impegno che va oltre la nota N3 del 2026-11-20 (2), preso da Matteo).
5. **Fattore di scala** per strumento come c_t della volatilita' (1.000 sedute, solo passato), dentro l'ingresso fisso.
6. **Ingresso fisso**: EWMA 0,94 della varianza realizzata **nella stessa seduta** del bersaglio; marginale **gaussiana**.
7. **Gli 8 strumenti gratuiti** (BUND, USTBOND, USDJPY, GBPUSD, AUDUSD, COPPER, NATGAS, BTCUSD) **si spendono per I3**:
   perdono in modo irreversibile lo stato di "mai visti" per la calibrazione dell'EWMA del ridisegno della volatilita'.
   Universo: 17 strumenti in 8 classi (16 se il DAX non passa il controllo di struttura). Nella domanda Claude aveva
   scritto per errore "13 classi in piu'": il conto giusto, corretto subito dopo, e' da 5 a 8 classi.
8. **Potenza: solo la dispersione** (deviazione HAC del differenziale EWMA − costante, senza media ne' segno), dopo il
   commit di tutte le scelte e la verifica delle fonti; 0 trial.
9. **Controllo G9**: negativo con la ricorsione EWMA esatta, positivo **DCC con parametri stimati sullo sviluppo**; il
   rapporto effetto/MDE si scrive prima di contare qualunque trial.

Debito emerso (dal gatekeeper): il §8ter non dice che tutto cio' che usa l'MDE si congela prima di calcolarlo, non ha
una regola sulla scala di un bersaglio standardizzato (c_t vive solo nella pre-registrazione della volatilita'), non
definisce l'unita' di conto per una previsione di matrice, e non prevede che la perdita stessa contenga diagnostiche
della famiglia d'origine dell'ingresso fisso.

---

## 2026-11-21 (4) — `trend_momentum`: i round **restano 2 di 3**; parte il passo 2 di I3; 0 trial

Matteo chiude il punto aperto della voce 2026-11-21 (decisione 3): anche con `tsmom` famiglia distinta, i round di `trend_momentum` restano **2 di 3**, come nel contatore da agosto (la pre-registrazione del playground contava TSMOM come round 1; la scelta prudente resta). Annotati contatore e pre-registrazione. Il passo 2 di I3 parte (proprieta', bersaglio, perdita, benchmark, potenza).

---

## 2026-11-21 (3) — Contatore: **parentela obbligatoria**, `segnale_esterno` come etichetta, grandezze = **domanda primaria**; grandezze composte "contano e procedono"; 0 trial

La revisione del gatekeeper sulle correzioni della voce sotto (commit `9161e86`) **BLOCCA**: 2 bloccanti, 11 riserve.
Corretti: **B1** `livelli` dichiarava solo `livelli`, ma la v2 ha testato POC/VAH/VAL e VWAP (addendum v2 della
pre-registrazione): ora anche `volume`, prima di I4; **B2** "G4-G9 valgono senza cambiamenti" era falso per un
bersaglio diverso dalla varianza: §8ter dice ora come si leggono G6 (MDE sulla perdita decisa al passo 2), G7 (solo se
lo strumento promette le code) e G9 (processo simulato noto per quel bersaglio), e la Checklist 10 punti 6-7 lo segue.
Riserve di forma corrette: nome `dipendenza_rendimenti` con le esclusioni nel modulo 10 §2; regola dei dati futuri per
`trad` con decorrenza e conseguenze, come per i soci; esito "riapertura" al passo 1; Checklist 10 punto 9; citazione di
`tsmom` (audit A5); conteggi dei test; duplicati nelle grandezze.

**Decisioni di Matteo sulle quattro riserve che chiedevano una regola.**
1. **Parentela obbligatoria** (R1): una famiglia non CLOSED che condivide una grandezza con un'altra dichiara nel
   contatore `parentela` (`riapertura`, §7a, o `parente`) con la fonte; senza, `--check` fallisce. Le famiglie CLOSED
   storiche sono esenti. ⚠️ *Corretto dalla seconda passata (sotto):* ~~`riapertura` fra i tipi; "il §7a ora e' fatto
   rispettare dal codice"~~ ➡️ verso un'altra voce esiste solo `parente`; una riapertura si fa sulla stessa voce.
2. **`segnale_esterno` e' un'etichetta** (R3), non una grandezza: segnali copiati da terzi (mentore, Forex Gump); non
   conta fra le grandezze condivise ed e' vietata ai binari `strumenti` e `hub`.
3. **`grandezze` = domanda primaria** (R4): le grandezze lette dalle regole primarie e dal bersaglio; filtri e ingressi
   fissi nelle note. Aggiunte: `volatilita` a `trend_momentum` (il gradiente di volatilita' era la domanda primaria
   della Q2) e `livelli` a `opening_range` (retest del livello rotto). Di conseguenza `volatilita` dichiara la parentela
   con `trend_momentum` (tipo `parente`: la pre-registrazione della volatilita' §1 l'aveva gia' giudicata un altro
   bersaglio).
4. **Grandezze composte** (R6): un confronto che cambia entrambe le parti (per esempio correlazione e volatilita')
   **conta in tutte e due le famiglie e procede** nella famiglia che lo pre-registra, anche se l'altra e' CLOSED o in
   ridisegno (scelta di Matteo, contro la raccomandazione di Claude di farlo passare solo per le vie dell'altra
   famiglia). Restano i vincoli sui dati dell'altra famiglia: il suo holdout, i dati futuri di un ridisegno, il §7a sulla
   storia gia' vista. **Tensione aperta, da rivedere al rituale**: un confronto composto aggiunge trial a una famiglia
   CLOSED senza passare dal §7 (evidenza esterna, quota, round).

Test del contatore: 33 nei quattro file, passano; `--check`: nessun problema. `decisioni/mappa/` (01) e `_modifiche.md`
aggiornati, `da_rivedere`.

**Seconda passata del gatekeeper (commit `ba9bc96`): BLOCCA**, 1 bloccante, 7 riserve; B1, B2 e le riserve R2-R5,
R7-R11 della prima passata risultano chiusi. Il bloccante: il codice accettava una famiglia **nuova** dichiarata
`riapertura` di una famiglia chiusa (un test lo dava per giusto), cioe' la porta laterale vietata dal §7a: trial non
sommati, nessuna quota, binario cambiato. Errore di Claude. Corretto applicando il §7a, senza regole nuove:
- `parentela` verso un'altra voce ammette solo `parente`; `riapertura` verso un altro id e' un errore (una riapertura si
  fa sulla stessa voce); il test ora si aspetta l'errore;
- esenti solo le 14 famiglie CLOSED al 21/11 (`ESENTI_PARENTELA`): una famiglia nuova che si chiude conserva l'obbligo;
- errore per parentela verso se stessa, verso una famiglia senza grandezze comuni, con fonte che non nomina DECISIONS o
  una pre-registrazione, o malformata (prima andava in crash);
- **cosa il codice controlla davvero**: che la relazione sia dichiarata e coerente. **Non** vede la storia: che una
  riapertura resti sulla stessa voce e non cambi binario lo controlla il gatekeeper (debito sotto);
- LIFECYCLE §7: rimando all'eccezione delle grandezze composte (R6), da rivedere al rituale.

**Punti aperti della scelta R6** (si applicano a mano finche' Matteo non decide): dove si registra il trial che conta
anche nella famiglia CLOSED (nessun tipo di parentela lo rappresenta), se consuma un round di quella famiglia
(`trend_momentum` e' a 2 di 3), quale conteggio di trial usa il DSR della famiglia che pre-registra.

**Debito di protocollo**: il contatore non registra le riaperture (data, fonte del §7, binario d'origine) e non verifica
che il binario non cambi; il "conta in tutte e due" di R6 non ha rappresentazione nel contatore. Correzioni di forma:
la voce (2) riportava "40 test", che erano 26 del contatore piu' 14 di prop-lab (corretta lo stesso giorno); la riga di
`_modifiche.md` del primo commit riporta il nome del valore di allora. Test dopo la correzione: 37 nei quattro file del
contatore e 14 di prop-lab, passano; `--check`: nessun problema.

**Terza passata del gatekeeper (commit `89377b3`): PASSA CON RISERVE**, 0 bloccanti; il bloccante della seconda e' chiuso.
Riserve chiuse lo stesso giorno: le 14 famiglie esenti hanno **trial e binario congelati al 21/11**
(`CONGELATE_21_11`): `--check` fallisce se una cambia binario o scende sotto i trial di allora, quindi riaprirle
spostandole fra gli strumenti o ripartendo da zero non passa piu' (prima passava); **id ripetuti** = errore (l'esenzione
si decide per id); la **fonte** di una parentela deve esistere (una data citata e' una voce di DECISIONS, una
pre-registrazione e' un file del repo); `famiglia` non stringa da' un messaggio invece di un crash; LIFECYCLE §7a dice
cosa controlla il codice; la riga di `_modifiche.md` corretta e' barrata, non riscritta. Resta al gatekeeper solo il
binario invariato delle famiglie nate dopo il 21/11. Test: 41 nei quattro file del contatore e 14 di prop-lab, passano.

---

## 2026-11-21 (2) — I3 Struttura fra asset: **si apre** sulla dipendenza fra rendimenti; **debiti di protocollo corretti** prima del passo 2; 0 trial

Passo 1 di I3 ([controllo delle grandezze](../magazzino/registro/referti/grandezze_I3_struttura_2026-11-21.md), commit
`0f04f70`; gatekeeper **PASSA CON RISERVE**, 0 bloccanti, 11 riserve applicate). Nessun dato letto.

**Decisioni di Matteo su I3.**
1. **I3 si apre** come famiglia del binario strumenti sulla grandezza **dipendenza fra i rendimenti** (correlazioni e
   fattori): PCA, auto-encoder, beta dinamico, regimi di correlazione, beta su fattori, raggruppamenti, dipendenza nelle
   code e dispersione standardizzata sono candidati o varianti della stessa famiglia. Fuori: anticipo e momentum fra
   asset (rendimenti), reversione dei residui e cointegrazione (spread), ricadute di volatilita' (`volatilita`). Nel
   contatore entra con la pre-registrazione (passo 3), quando errore, sottofamiglie e benchmark sono fissati.
2. **Ingresso fisso**: volatilita' EWMA con λ = 0,94 (la formula), scelta perche' standard dichiarato prima e senza
   parametri stimati, non per gli esiti di `volatilita`; definizione del giorno e distribuzione marginale si fissano con
   essa, prima di ogni dato.
3. **Passo 2 senza "chi paga" alla lettera**: per una misura di rischio la classe si dichiara "nessuna"; classe, chi paga
   e limite all'arbitraggio si cercano solo per un'eventuale sottofamiglia di premio.

**Debiti corretti prima di procedere** (Matteo: "li correggerei prima di procedere"), dai controlli di I2 e I3:
- **contatore**: campo `grandezze` per ogni famiglia, verificato da `--check`, con le grandezze coperte da piu' famiglie
  in tabella (`motore/core/trial_ledger.py`, test nuovi; passano i 26 test dei quattro file del contatore e i 14 di `motore/prop-lab/tests/test_core.py`);
- **LIFECYCLE §3**: "stessa grandezza" letta per ingresso e per bersaglio (se divergono decide Matteo) e regola delle
  **grandezze composte** (ingresso fisso);
- **LIFECYCLE §7a** (scelta di Matteo): una famiglia CLOSED fra le strategie riproposta come **strumento** resta una
  riapertura, con la **quota del binario d'origine** e un round;
- **LIFECYCLE §8ter**: procedura in tre passi; per un bersaglio diverso dalla varianza misura, perdita e benchmark li
  decide Matteo al passo 2; **ingresso fisso da un'altra famiglia** (scelta di Matteo): la regola dei dati futuri del
  2026-11-20 (2) vale **anche per `trad`**, non solo per i soci;
- **gatekeeper**, Checklist 10 punti 1, 2, 8 e 9 nuovo; modulo 10 §2 (riga della tendenza aggiornata, dipendenza fra
  asset fuori dalle sei) e §9 (l'ADX non e' coperto da Levine-Pedersen); modulo 04 §7 (persistenza da sovrapposizione
  meccanica ma testabile); blueprint Markov (HMM con Viterbi non usabile come strumento, S5);
- `decisioni/mappa/` (01) e `_modifiche.md` aggiornati, stato `da_rivedere`.

**Prossimo**: passo 2 di I3, cominciando dalle decisioni che mancano al gate (misura della correlazione realizzata,
perdita primaria, benchmark), poi la potenza coi dati in casa e con quelli acquistabili.

---

## 2026-11-21 — I2 Regimi: **chiusa senza famiglia**; cointegrazione solo con un meccanismo; `tsmom` e `trend_momentum` **due famiglie**; 0 trial

Passo 1 di I2 ([backlog §I](BACKLOG_RICERCA.md)): il controllo "stessa grandezza = stessa famiglia"
([referto](../magazzino/registro/referti/grandezze_I2_regimi_2026-11-20.md), commit `e51ad05`), rivisto dal gatekeeper
(Checklist 10 punto 8: **PASSA CON RISERVE**, 0 bloccanti, 13 riserve applicate nel testo). Nessun dato letto.

**Criterio.** Conta il bersaglio che lo strumento prevede. Per la direzione, "il regime Bull persiste" e "il segno del
rendimento passato guadagna" sono due perdite sullo stesso bersaglio (il rendimento futuro): una variante, non una
famiglia. Ogni etichetta su finestra mobile persiste a un passo per costruzione, quindi "il regime di oggi prevede
quello di domani" a un passo e' soddisfatta anche senza contenuto.

**Decisioni di Matteo.**
1. **La forza dell'ADX resta tendenza** (opzione A): la regola dell'08/10 resta com'e'. **In I2 non resta nessuna
   grandezza nuova** fra i regimi letti dal prezzo: nessuna famiglia si apre. Asse ATR di `regime.py` → `volatilita`
   (solo come serie contata nel ridisegno, voce 2026-11-20 (2)); asse direzionale, catene di Markov, Kalman come
   livello, canale di regressione, Hurst e simili → tendenza e spostamento dalla media, CLOSED (riaprono solo col §7;
   usati come filtro si imputano alla famiglia filtrata); regimi di correlazione e beta dinamico → I3; volume e
   liquidita' → I4; regimi macro fuori da I2 (famiglia nuova con la sua pre-registrazione, da `_INTAKE.md` o dalla
   scheda d'ingresso dall'hub). `regime.py` resta in uso **senza misura**.
2. **Cointegrazione fra due asset** (Kalman sui livelli, opzione 3): diventa una famiglia nuova **solo** con un
   meccanismo economico indipendente scritto qui (LIFECYCLE §3, ultima riga), parentela dichiarata con le famiglie
   della grandezza 2 (`meanrev_vol`, `meanrev_kichev`, `mr_indici_rsi2`) e nessun holdout sui loro dati. Oggi il
   meccanismo non c'e': non si apre nulla.
3. **`tsmom` e `trend_momentum` sono due famiglie**, come nel contatore, anche se la
   [pre-registrazione del playground](../magazzino/registro/documenti/TREND_EXIT_PLAYGROUND_PREREGISTRATION.md)
   contava TSMOM come round 1 della "famiglia trend" (annotata). Conseguenze: un trial futuro sulla tendenza dichiara a
   quale delle due appartiene; i dati visti da una restano visti anche per l'altra (stessa grandezza, precedente del
   2026-10-09: niente holdout sui dati della famiglia simile), cioe' D1 multi-asset fino al 2026-07-08 (`tsmom`) e al
   2026-08-14 (`trend_momentum`). **Aperto**: i round di `trend_momentum` restano 2 di 3 nel contatore (scelta prudente)
   finche' Matteo non decide se scendono a 1.

**Debito di protocollo emerso** (nel referto, non corretto): il contatore non ha un campo grandezza; il §7a non regola
una famiglia CLOSED fra le strategie riaperta come strumento (binario senza quota); modulo 10 §2 e §9, 04 §7 e il
blueprint Markov (HMM con Viterbi, cioe' lisciamento) hanno frasi superate o imprecise. **Prossimo**: I3 (PCA),
proposto, attende la conferma di Matteo.

---

## 2026-11-20 (2) — Volatilita': famiglia **in ridisegno** su dati futuri; primo pacchetto d'uscita **`volatilita_ewma` v1** per i soci; 0 trial

Decisioni di Matteo dopo il passo 5 (voce sotto), con la revisione del gatekeeper sul pacchetto
([referto](../magazzino/registro/referti/uscita_volatilita_ewma_v1_2026-11-20.md)).

**Stato e seguito.** Lo stato nel contatore resta **APPROVATA**, con la nota "in ridisegno": questa pre-registrazione
non prevede piu' nessuna apertura (il passo 8 non e' eseguibile) e l'holdout dal 2024-11-11 resta sigillato senza uso.
Il seguito e' un **ridisegno con meno ipotesi** (per esempio gli indici come domanda unica: il nodo GARCH simulato, letto come
"almeno una coppia su 18", rifiutava nell'84% delle repliche, `esiti/pos_garch.json`): una pre-registrazione nuova della stessa famiglia, che conta ogni serie nuova (C1),
consuma un round (0 → 1 di 3) e usa quote prese solo dalle riserve dei nodi usciti, con la famiglia al 5%.
**Su quali dati** (Matteo): su **dati futuri**, successivi alla pre-registrazione del ridisegno, come dicono il §7.7 e
il §8 della pre-registrazione e P3 del LIFECYCLE §8ter; "in assenza di fonti nuove di dati, anche pagate, vale solo dati
futuri: tenere sempre in considerazione l'opzione di dati acquistabili che a noi mancano". Una fonte nuova di dati mai
visti (strumenti o periodi mai toccati) si valuta quindi a ogni pre-registrazione del ridisegno, col gatekeeper, come
deviazione dichiarata da P3 (che chiede dati forward). Correzione: in sessione Claude aveva proposto l'holdout
sigillato come dati non visti per il ridisegno; contraddiceva le regole (bloccante B2 del gatekeeper).

**Pacchetto per i soci** ([`uscita/volatilita_ewma/v1/`](../uscita/volatilita_ewma/v1/report.md), primo pacchetto
d'uscita, regole in [uscita/README.md](../uscita/README.md)): EWMA λ = 0,94 come strumento, GJR sugli indici come
opzione **esplorativa**. Nessuna proprieta' dimostrata: l'EWMA era il benchmark, e nello sviluppo e' la previsione
migliore in 1 coppia su 18; esce perche' e' lo standard dichiarato prima e non ha parametri stimati. Il GJR sugli
indici e' una **selezione dopo l'esito** (S6, P1-P2): 10 serie gia' contate fra le 54 GARCH, **nessun trial in piu'**,
confermabile solo su dati non visti (P3); annotata nel contatore. La consegna e' a **0 trial**: il codice ricalcola serie
esistenti, e riproduce `modelli.py` sui nove strumenti di sviluppo
([`esiti/pacchetto_ewma_v1.json`](../magazzino/registro/codice/volatilita/esiti/pacchetto_ewma_v1.json)).
Il pacchetto **resta in `uscita/` finche' e' la versione in uso** e si cancella all'arrivo della v2 (git lo conserva,
la tabella Consegne registra il commit). I soci lo prendono da GitHub su `main`: il merge lo fa Claude in locale, il
push Matteo.

**Regola sui dati futuri per i soci** (nel report, punto 2). Parte solo il giorno della pre-registrazione del
ridisegno, scritto nella tabella Consegne, e dura fino alla fine del test che quella fissa. In quel periodo: nessun
risultato **per modello** sui dati del test riportato a `trad` in nessun canale (repo, chat, voce), comprese le
impressioni; un test di strategia sullo strumento si registra col solo verdetto aggregato. Se un confronto arriva lo
stesso, Matteo registra qui quali strumenti e orizzonti tocca (non il numero), e quelle coppie escono dal test. La
pre-registrazione del ridisegno elenca le informazioni gia' ricevute sui suoi dati.

**Periodo sigillato e fonti nuove** (nota N3 del gatekeeper). Se una fonte nuova, anche acquistata, copre il blocco 2024-11-11 → 2026-11-10, alla prima valutazione si dichiara se quel periodo conta come "mai toccato" (la pipeline non l'ha mai letto, ma e' gia' passato e i soci possono riportarne risultati fino alla pre-registrazione). Se si', le informazioni ricevute nel frattempo entrano nell'elenco della pre-registrazione e si dichiara la contaminazione da conoscenza del periodo.

---

## 2026-11-20 — Volatilita': i controlli positivi falliscono, **escono i nodi GARCH e HMM**; con il premio escono tutti i nodi, **l'holdout resta sigillato**; 126 trial

Passo 5 del §7, commit `5dcee68`, 0 errori. Il test riconosce il vantaggio simulato, coppia per coppia, nel **18,9%**
dei casi per il GARCH (processo GJR, 200 repliche) e nel **2,0%** per l'HMM (2 regimi, 50 repliche), contro l'**80%**
richiesto. La potenza attesa scritta prima delle corse era 64,6% (GARCH, limite superiore) e 2,1% (HMM). Per la regola
del §7.7 i due nodi escono **per la scelta dei parametri** dei processi simulati, non per un guasto; tengono le loro
quote (2,5% e 1,25%) per un test su dati forward successivi, da pre-registrare prima di raccogliere i dati. Il premio
era uscito il 13/11: non resta nessun nodo e **l'holdout (dal 2024-11-11) resta sigillato**, mai aperto. **Non e' un
verdetto sui modelli**: con due anni di holdout e 18 ipotesi per nodo il test non vede vantaggi di questa taglia
strumento per strumento. Lo stato della famiglia e il seguito (test forward, disegno con meno ipotesi, pacchetto
EWMA per i soci) li decide Matteo. Dettagli: [pre-registrazione §11](../magazzino/registro/documenti/VOLATILITA_PREREGISTRATION.md).

---

## 2026-11-19 (2) — Volatilita': soglia minima della QLIKE come **deviazione dichiarata** e p puntuale nei positivi; 0 trial

Due scelte di Matteo prima del passo 5, dopo la revisione del gatekeeper (BLOCCA, 4 bloccanti chiusi).
(1) Una previsione 0 <= f < 1e-100 vale 1e-100 nella QLIKE, e si conta; una previsione negativa o non finita e' un
errore. Motivo: l'EGARCH dei blocchi di ripiego prevede fino a 1,1e-46, e a f = 0 lo SPA si fermerebbe all'apertura.
E' un'**eccezione alla lettera del §7.3** (nessuna modifica del §6 dopo la corsa di sviluppo), accettata come deviazione
non esplorativa (§10) perche' sarebbe stata fatta con qualunque esito, e' identica su ogni numero gia' calcolato
(sviluppo e negativi) e non puo' favorire un rifiuto. Non e' una correzione di guasto: i passi 1-2 e la corsa di
sviluppo non si rifanno. (2) Nei controlli positivi una coppia rifiuta se il **p puntuale** (b+1)/(B+1) dello SPA a
10.000 ripetizioni e' sotto la soglia vera: riproduce la soglia effettiva del test a 400.000, mentre la regola
dell'intervallo provava una soglia 2-7 volte piu' severa. Dettagli: [pre-registrazione §10 e §11](../magazzino/registro/documenti/VOLATILITA_PREREGISTRATION.md).

---

## 2026-11-19 — Volatilita': corsa di sviluppo e MDE (passi 3-4 del §7); **126 trial** contati alla corsa di sviluppo

Matteo sceglie di contare i trial **ora**, al calcolo delle previsioni di sviluppo, come dice il §5 ("contati nel
contatore quando le previsioni vengono calcolate"), e non all'apertura. Le serie calcolate sono **126**: 54 GARCH
(3 varianti × 9 strumenti × 2 orizzonti) e 72 HMM (4 varianti × 9 × 2). Il premio (1 serie del totale di 127 del §5)
**non si conta**: il suo nodo e' uscito il 13/11 e le sue previsioni non sono calcolate; conta solo se un test forward
lo calcolera'. Corsa di sviluppo sul commit `86fcdae`, 0 errori; i numeri (perdite, MDE per coppia, ripieghi
dell'EGARCH) stanno nella [pre-registrazione §11](../magazzino/registro/documenti/VOLATILITA_PREREGISTRATION.md) e in
[`esiti/sviluppo.json`](../magazzino/registro/codice/volatilita/esiti/sviluppo.json). Per il §7.3 dopo questa corsa
non si cambia nulla di §2-§6. Il passo 5 (controlli positivi, con il rapporto effetto/MDE scritto prima) si fa con
Matteo.

---

## 2026-11-13 (3) — Volatilita': il nodo del **premio di volatilita' esce** prima dell'apertura (regola del §7.7); 0 trial

Il controllo di dimensione del §7.2 fallisce: la t a una coda all'1,25% sulle 23 origini mensili dell'holdout rifiuta
nel 14,55% (blocchi di 21 giorni) e nel 15,95% (63 giorni) delle repliche del premio di sviluppo riportato a media
zero, contro il massimo del 2,5%. Il codice e' corretto (con rumore gaussiano rifiuta l'1,45% e l'1,2%); la causa e' la
coda sinistra del premio (asimmetria −8,7, curtosi in eccesso 92). Per la regola scritta prima il nodo esce e la sua
quota dell'**1,25% resta riservata** a un test su dati forward, da pre-registrare con un test adatto a questa coda.
**Non e' un verdetto sul premio.** Restano i nodi GARCH (2,5%) e HMM (1,25%). Dettagli e numeri:
[pre-registrazione §11](../magazzino/registro/documenti/VOLATILITA_PREREGISTRATION.md).

---

## 2026-11-13 (2) — Volatilita': pre-registrazione **APPROVATA** (Matteo); partono i passi del §7; 0 trial

Matteo approva in sessione il testo della [pre-registrazione](../magazzino/registro/documenti/VOLATILITA_PREREGISTRATION.md)
del commit `7dea1e3`, dopo il riepilogo di cio' che e' verificato (dati, disegno, primitive statistiche) e di cio'
che non lo e' (la pipeline). Stato nel contatore e nel frontmatter: **APPROVATA**. Da qui una modifica di §1-§6 e' una
deviazione (§10). I passi del §7 (guardie, invarianza, controlli negativi, corsa di sviluppo, MDE, controlli positivi,
controllo sui dati veri, nuova G1, apertura) si registrano uno per uno in aggiunte datate (§11) e in commit separati.
Nessuna previsione calcolata: 0 trial.

---

## 2026-11-13 — Volatilita': varianti decise, pre-registrazione in **BOZZA**, prima passata G1 **BLOCCA**; 0 trial

Decisioni di Matteo per la [pre-registrazione](../magazzino/registro/documenti/VOLATILITA_PREREGISTRATION.md):
- **GARCH**: varianti GARCH(1,1), GJR(1,1,1), EGARCH(1,1,1) contro EWMA 0,94 (approvate).
- **HMM**: varianza a regimi di Markov con 2 e 3 regimi; il benchmark lo sceglie Claude "conforme alle decisioni
  prese": **GJR**, perche' S4 chiede il contenuto in piu' della probabilita' filtrata a parita' d'informazione
  (rendimenti giornalieri). Scelta di un LLM, dichiarata (Checklist 5).
- **Premio di volatilita' a 30 giorni** (strada a): e' la definizione del VIX, non un orizzonte di trading; non viola
  il massimo di 5 giorni.
- Dati: VIX aggiornato al 2026-11-12 (sovrainsieme esatto del file vecchio); nel WTI Dukascopy salti di rollover alla
  riapertura (16 il giorno 19 del mese nel 2015-2024, +29% il 19/04/2020), esclusi per costruzione dalla definizione del
  giorno a 24 ore.

**Prima passata G1 del gatekeeper: BLOCCA** (6 bloccanti, 7 riserve; nessun dato toccato). Bloccanti: scala del
bersaglio e giorni esclusi non definiti, unita' del premio sbagliate di 10⁴; manca un test d'invarianza al futuro
nel codice (statsmodels predice coi lisciati per default); fattore dell'MDE 2,80 sbagliato per test a una coda con
Holm (3,83 GARCH, 4,04 HMM, 3,08 premio) e 5.000 ripetizioni insufficienti alla soglia di Holm; controllo positivo
senza soglia, negativo IGARCH degenere, premio senza controllo di dimensione; il test dell'HMM e' una corsa fra modelli,
non il "contenuto in piu'" di S4; nulla in git (data dell'holdout non congelata). Debito di protocollo trovato:
`motore/core/verifiche.py` (MDE solo a due code), p-value SPA b/B che puo' valere 0, guardia dello studio H1 su
percorsi pre-riordino che passerebbe a vuoto.

**Scelte di Matteo dopo la G1** (stessa giornata): (1) HMM: **combinazione fissa** 0,5·GJR + 0,5·HMM come variante (misura il contenuto in piu' di S4; serie 91 → 127); (2) se un controllo positivo della pipeline non raggiunge l'80%, l'holdout **non si apre** per quel nodo; (3) affermazioni **per strumento** (grafo su 37 ipotesi elementari); (4) commit su un **branch nuovo**, `strumenti/volatilita`. Correzioni applicate nella pre-registrazione (§9 elenca rilievo per rilievo); `verifiche.py` accetta test a una coda.

**Seconda passata G1: BLOCCA** (5 bloccanti, 8 riserve), quasi tutti nei controlli della pipeline: il negativo IGARCH
con ω > 0 non era un processo nullo (errore del suggerimento della prima passata, dichiarato dal gatekeeper), la soglia
dell'80% misurava il nodo invece della coppia, il controllo sui dati veri passava per costruzione, mancavano il negativo
dell'HMM e la dimensione del test mensile del premio, il riciclo fra nodi divergeva da S2 (corretto conformandosi a S2,
nessuna decisione nuova). Tutto corretto lo stesso giorno; nuove primitive in `verifiche.py` (procedura grafica per
nodi, p-value dello SPA, MDE con t di Student).

**Terza passata G1: BLOCCA** (3 bloccanti, 5 riserve; procedura grafica valida). Due bloccanti tecnici corretti (il
controllo sui dati veri ora guarda la variante iniettata con lo StepM; RUSSELL escluso da quel controllo, criterio 5 su
8). Il terzo era una regola non decisa: **Matteo sceglie che la quota di un nodo uscito prima dell'apertura resti
riservata** a un test su dati forward, conforme a H4, invece di passare agli altri nodi.

**Quarta passata G1: BLOCCA** con **un solo** bloccante: lo SPA di `arch` 8.0.0 non studentizza (verificato da Claude sul sorgente; caso di prova: modello buono p 0,000 da solo, 0,301 con accanto un modello rumoroso, 0,000 studentizzato). Corretto con `spa_studentizzato`/`stepm_studentizzato` in `motore/core/verifiche.py`; il claim del referto del 10/11 su arch e' corretto. Il gatekeeper: "riparato questo, non trovo altri bloccanti". Le 5 riserve sono chiuse nel testo. Quinta passata: **PASSA CON RISERVE**, 0 bloccanti (una riserva di forma sull'etichetta dello StepM, chiusa). **Il testo attende l'approvazione di Matteo**; dopo, in ordine (§7): guardie con sha256, test d'invarianza, controlli negativi, corsa di sviluppo, MDE, controlli positivi, controllo sui dati veri, nuova G1 sulle aggiunte, apertura unica dell'holdout.

---

## 2026-11-11 — Gate degli strumenti **adottato** (Matteo); errore di famiglia diviso 2,5 / 1,25 / 1,25; holdout di **due anni**; 0 trial

Matteo conferma le regole proposte nel [referto del 10/11](../magazzino/registro/referti/gate_strumenti_volatilita_2026-11-10.md)
(sezione "Regole proposte": gate G1-G9, holdout H1-H6, conteggio C1-C5, varianti post-esito P1-P5, sottofamiglie S1-S6).
Da proposte diventano regole; i claim della letteratura nel referto restano in quarantena.
- **Famiglia volatilita'**: errore di famiglia 5% a una coda, diviso prima di ogni test: **2,5% GARCH, 1,25% HMM,
  1,25% premio di volatilita'**, con riciclo in parti uguali dopo un rifiuto (S2).
- **Holdout**: blocco finale di calendario **di due anni**, comune a tutti gli strumenti; la data d'inizio si fissa
  nella pre-registrazione di famiglia, **dopo** aver riallineato le date di fine dei file (il 10/11 SPX500, NAS100 ed
  EURUSD finivano a luglio 2026, DAX e oro a ottobre).
- **Futures a 1 minuto dei soci** (oro GC, S&P ES, Nasdaq NQ, petrolio CL, argento SI, Russell 2000, Dow, euro 6E):
  verificato l'11/11 che nel repo **non ci sono** (ci sono solo futures giornalieri di commodity minori da pysystemtrade
  e i CFD). Entrano solo **prima** della pre-registrazione di famiglia. ➡️ **Arrivati e controllati l'11/11**, ora in
  `motore/data/prezzi/futures_1m/` (fuori da git); esito in [motore/data/README](../motore/data/README.md):
  - **un anno solo** (2025-11-13 → 2026-11-09/11), quindi stanno **per intero dentro il blocco di holdout** di due
    anni. Per la volatilita' servono come conferma su strumenti nuovi e per il confronto fra varianza realizzata dei
    future e dei CFD che i soci operano, non come storia di stima;
  - contengono il **flusso degli ordini lato scambi** (volume aggressivo in acquisto e vendita, delta, grandi ordini),
    non il book: sblocca in parte la microstruttura (backlog §I4), con un anno di dati e la potenza da calcolare prima;
  - **6E con i prezzi arrotondati** (inutilizzabili), serie **non aggiustate** ai cambi di contratto (verificato su ES,
    NQ, GC); fonte, licenza e significato dei "grandi ordini" da chiarire con i soci;
  - i controlli hanno guardato solo prezzi e volumi per la qualita' (scalini di rollover, precisione): **nessuna
    perdita di previsione calcolata**, l'holdout resta chiuso.
- **Architettura fatta lo stesso giorno**: regole in vigore in
  [STRATEGY_LIFECYCLE §8ter](../motore/metodo/STRATEGY_LIFECYCLE.md), binario `strumenti` nel contatore (con
  verifica di quote, benchmark e varianti esplorative), Checklist 10 del gatekeeper, `mappa/` aggiornata
  (`_modifiche.md`, `da_rivedere`). Prossimo passo: la pre-registrazione della famiglia volatilita'.
- **Scelte per la pre-registrazione (Matteo, stessa giornata):** orizzonte di previsione **al massimo 5 giorni** (22
  "impossibile"); strumenti = quelli che permettono **i test piu' completi**. Dati riallineati: MT5 (FP Markets) ha
  solo ~17 mesi di M5 sugli indici (da giugno 2025) e non copre l'holdout, quindi la serie di lavoro resta **una sola
  fonte**, Dukascopy M5 dal 2012 su 9 strumenti (`magazzino/registro/codice/volatilita/scarica_dukascopy.py`), e MT5
  e' esportato come **secondo feed** di confronto (`esporta_mt5.py`, ora del server). Libreria `arch` 8.0.0
  installata. Le **varianti di ogni sottofamiglia non erano ancora decise** (fissati solo benchmark, finestra mobile,
  ristima settimanale, gaussiana, vincoli dell'HMM): proposta in sessione, decide Matteo.

---

## 2026-11-10 — Strumenti: **ricerca il piu' generale possibile**, un ordine unico che parte dalla **volatilita'**; derivati solo come teoria; 0 trial

Decisioni di Matteo, dopo la rassegna delle famiglie chiuse con la definizione di strumento
([04 §0](../magazzino/fondamenti_tecnici/04_quant_metodologia/principles.md)). Nessuna famiglia aperta o chiusa,
contatore non toccato.

- **Ambito: la ricerca sugli strumenti e' generale**, su ogni applicazione possibile. Non si ritaglia sul perimetro
  attuale dei soci: a loro spetta valutare se, con i loro mezzi, lo strumento e' applicabile (Matteo: ritagliarla
  sarebbe overfitting sul destinatario). Resta fermo il metodo di misura: ogni test dichiara prima la proprieta' e il
  benchmark.
- **Ordine unico, senza distinguere fra vecchio e nuovo**: [backlog §I](BACKLOG_RICERCA.md). Si parte dalla
  **volatilita'**: e' il campo con piu' lavoro fattibile coi dati in casa.
- **Black-Scholes, Heston, SABR: solo teoria.** Validarli richiede prezzi di opzioni, che non abbiamo. Cambia in parte
  la decisione del 15/09 sul gruppo 2 di Quant Guild ("scaricare, non distillare ora"): i video su questi modelli si
  distillano come teoria. Il premio di volatilita' (VIX contro volatilita' realizzata) e' misurabile, e sta nel gruppo
  della volatilita'.
- **Orderflow e volumetria: correzione dello stato.** I dati sono acquistabili gia' oggi; non si comprano perche' i
  dati si pagano coi payout della prop (voce 2026-11-07), per tutte le categorie, non solo per l'orderflow. La teoria
  si studia adesso, il test arriva coi dati. Supera il "mai, realisticamente" della riga G7 del backlog.
- **Regressione lineare: in tutti e due i sensi.** Come metro di misura (per esempio Mincer-Zarnowitz per giudicare
  una previsione) va nel modulo 04. Come canale di regressione e' un indicatore: stima la stessa grandezza delle
  famiglie di tendenza chiuse, quindi vale la regola "stessa grandezza = stessa famiglia" (voce 2026-10-08 (3)).
- **Rassegna delle famiglie chiuse**: nessuna proprieta' di strumento resta da misurare, tranne
  `motore/core/regime.py`, che e' in uso senza una misura trovata (ricerca per parola: da confermare). I livelli sono
  gia' un verdetto da strumento (384 trial) e diventano un pacchetto negativo. Gli spiragli di strategia (ORB sul
  NAS100, trial e motivi non ricostruibili) passano ai soci come lacune note, nel contatore unico.
- **Regola dei trial per gli strumenti (Matteo, stessa sera): strada A.** Gli strumenti entrano nello **stesso
  contatore**, in un binario `strumenti`, **senza quota trimestrale**: vale solo il tetto dei round (la quota non regge
  il lavoro su scala). **Volatilita' = una famiglia**, con **sottofamiglie** (GARCH, HMM sulla volatilita', premio di
  volatilita') valutate una per una, tenendo conto che derivano da una famiglia sola. Gate statistico al posto del
  baseline in R, holdout e trattamento delle varianti aggiunte dopo un esito: **da una ricerca approfondita**
  (valutazione dei modelli nella ricerca quant, allargata ad altri domini). Le modifiche di architettura (contatore,
  gatekeeper, `mappa/`) si fanno **in un passaggio solo**, dopo la ricerca e prima del lavoro sulla volatilita'.
  Rischio dichiarato: senza quota, il freno al numero di famiglie e' solo "stessa grandezza = stessa famiglia".

---

## 2026-11-09 — Reframing di `trad`: **teoria e strumenti** per i soci, macrostruttura in **cinque parti**, definizione di strategia; 0 trial

Decisioni di Matteo (sessione del 07-09/11, dopo la scansione globale del repo). Nessuna famiglia aperta o chiusa,
contatore non toccato.

**Obiettivo: invariato e comune ai soci** ([PROJECT.md](../PROJECT.md)): profittabilita' via prop, poi i payout verso il
portafoglio. Cambia solo la destinazione 4a: lo Stock Selector non e' applicabile (archiviato; lo score fondamentale e'
una famiglia da testare, voce 2026-11-05), ma il concetto resta: **portafoglio semi-passivo**.

**Ruoli fra i soci.** I workspace dei soci, derivati in parte da questa infrastruttura, fanno test, backtest,
walk-forward, riformulazione e parte della ricerca di strategie. `trad` fornisce i **fondamenti tecnici** su cui poggia la
ricerca di edge e la indirizza: strumenti di lettura del prezzo coerenti col mercato reale, e l'analisi da quant di
modelli trovati in fonti scelte (esempio: il GARCH, con limiti, applicazioni, uso da solo o con altri strumenti). Cio' che
e' applicabile coi nostri mezzi esce come **pacchetto** (report `.md` e file `.py`) per i soci. Restano in `trad` il metodo
(gatekeeper, contatore unico, `DECISIONS.md`) e il PAC.

**Uscita: ciclo di ritorno con al massimo 5 versioni per strumento.** Ogni versione dichiara se e' una **correzione**
(bug, applicazione sbagliata: gratis) o una **modifica dopo l'esito** dei test dei soci (conta come trial, e i dati dei
soci non sono piu' indipendenti per giudicare lo strumento). Alla quinta, lo strumento si chiude o si riformula da capo.
Il pacchetto dichiara su quali dati lo strumento e' stato provato; nessun dato grezzo ai soci (licenze personali, voce
2026-11-05).

**Dati** (valutazione in sessione, nessuna misura nuova): per gli strumenti, la cui unita' e' il giorno o la barra, i
dati in casa bastano in gran parte; per gli edge di strategia comprare non sempre risolve (A1, voce 2026-10-25 (4)). La
regola d'acquisto del [backlog §G](BACKLOG_RICERCA.md) resta.

**Definizione di strategia e di strumento**: [04_quant_metodologia §0](../magazzino/fondamenti_tecnici/04_quant_metodologia/principles.md).

**Macrostruttura, in ordine di processo** (entra, si smista, si studia, si decide, si registra, esce o gira):

| Macro | Cosa contiene |
|---|---|
| `decisioni/` | centro decisionale: `DECISIONS.md`, contatore, backlog, `mappa/`, ingresso (`Da distillare/`, `_INTAKE.md`) |
| `motore/` | pacchetti Python (`core`, `brokers`, `notifiers`...), test, configurazione, script dei dati, il metodo (LIFECYCLE, protocollo) |
| `magazzino/` | teoria (i moduli); fonti grezze, immutabili; registro degli studi, **una cartella per famiglia** |
| `esercizio/` | cio' che gira con soldi veri o in demo: EA, copier, sorveglianza, PAC |
| `uscita/` | pacchetti per i soci; nasce col primo pacchetto |

Alla radice restano solo i file che gli strumenti cercano li' (`CLAUDE.md`, `.claude/`, `pyproject.toml`, `conftest.py`,
`.gitignore`) e i due file d'ingresso, README e PROJECT. `prop-lab/` resta intero, specchio del repo del socio: la sua
posizione si decide al passo dell'uscita.

**Regola del registro: un file si colloca per tipo, non per stato.** Lo stato vive nel frontmatter e nel contatore;
nessun verdetto e nessuna riapertura spostano file. Una riapertura e' una pre-registrazione nuova nella stessa cartella,
e la vecchia resta, marcata "superata da". Al contatore si aggiunge il campo **`riapre_con`**: i dati o la condizione che
riaprirebbero la famiglia, come la condizione nota della `pending` dell'hub. Manca un **indice** unico per contenuto:
si genera, non si scrive a mano. Fonti della regola: le Architecture Decision Records (Cognitect, GDS), la `pending`
dell'hub, la "LLM wiki" di Karpathy (gist del 04/04/2026).

**Migrazione.** Una macro alla volta, ciascuna in un commit, in quest'ordine: uscita, esercizio, decisioni, magazzino,
motore. Per ogni macro, nell'ordine:
1. controllo delle guardie che congelano il codice degli studi chiusi;
2. script che riscrive i link, prima a secco;
3. `git mv`;
4. test;
5. controllo dei link morti;
6. voce in `mappa/_modifiche.md`;
7. README aggiornato.

I pacchetti Python si spostano in `motore/` con gli import riscritti (Matteo, 09/11). Si chiude con un healthcheck
generale.

**Fatto in questa voce:** definizione nel modulo 04; README e PROJECT riscritti; **`ROADMAP.md` cancellata**. Era la
storia degli stage di maggio. I fatti ancora validi stanno gia' qui: OctoBot dormiente (2026-06-14), London Breakout e
TSMOM NO-GO. Il gating automatico per regime (Stage 2.6.5) non e' mai stato costruito: una componente aggiunta si
testa per ablazione (LIFECYCLE §4bis). La storia resta in git.

---

## 2026-11-07 — Analisi sull'azionario **in pausa** finche' non si comprano i dati; i dati si pagano coi **payout della prop**

Decisione di Matteo, dopo la potenza degli insider del 05/11 ([nota](../magazzino/registro/referti/azionario_insider_polymarket_2026-11-05.md)
§6): con i dati gratuiti le analisi sono limitanti e poco utili (sull'S&P 500 le varianti mirate hanno MDE fra 0,56% e
1,01% a 21 giorni; il 96% degli acquisti degli insider e' fuori dall'indice). Quando i payout della prop sbloccano
capitale, **i dati sono fra i primi acquisti**, per tutte e quattro le categorie da valutare:
1. piccole e medie societa' USA con i delistati (FirstRate, una tantum) — insider;
2. operazioni dei politici (Quiver Hobbyist, o estrazione nostra dai depositi della Camera) — politici;
3. azioni non USA con i delistati (EODHD, piano personale) — mercati esteri;
4. bilanci point-in-time (SEC, gratis) — score fondamentale: si scarica quando si riprende il filone.

Fino ad allora: nessuna pre-registrazione azionaria; gli script restano pronti (`data/scarica_sp500_data.py`,
`data/scarica_sec_form345.py`, `analysis/insider/potenza.py`). L'ordine degli acquisti si decide con i dati che
riaprirebbero i verdetti (idea del 04/11, pending dell'hub). Prossima sessione: **riformulazione del workspace per il
nuovo obiettivo** (Matteo).

---

## 2026-11-05 — Idee del 04/11: **Polymarket non tradabile dall'Italia**, score fondamentale **famiglia da testare**, strato dati azionario **da costruire**; 0 trial

Decisioni di Matteo sulla [nota del 05/11](../magazzino/registro/referti/azionario_insider_polymarket_2026-11-05.md):
- **Polymarket: non tradabile dall'Italia, nemmeno con una VPN; si usa solo come fonte di dati.** Bloccato dall'ADM
  (seconda volta il 10/07/2026, oscurato dal 27/07); la partecipazione a scommesse di operatori senza concessione e'
  sanzionata anche per il giocatore (L. 401/1989, art. 4, secondo l'ADM); le condizioni di Polymarket vietano di
  aggirare il blocco e i conti sospetti vengono sospesi. Riapre solo con una concessione ADM o una sentenza che lo
  distingua dalle scommesse. Uso ammesso: prezzi come riferimento del registro delle previsioni dell'hub e come
  probabilita' di eventi datate. "Grok Bot": statistiche di terzi contestate, quarantena (Matteo lo sapeva gia').
- **Score fondamentale dello Stock Selector: diventa una famiglia da testare.** Con i bilanci SEC point-in-time; le
  soglie sono del 2025, quindi lo storico non puo' confermarlo da solo (vedi la nota, §1). Pre-registrazione da scrivere.
- **Strato dati azionario point-in-time: da costruire** (infrastruttura, 0 trial). Domanda di Matteo piu' larga:
  **trading su singole azioni, non solo acquista e tieni, e non solo USA** (nota, §4).
- **Licenze dei dati: piano personale per i dati che usa solo Matteo** (Matteo, 05/11: il lavoro coi soci e' separato,
  quindi non serve un piano di gruppo). Due condizioni, dai termini di Quiver letti da Comet il 05/11 (*"personal,
  non-commercial use only"*; il trading personale non e' uso commerciale; vietata la ridistribuzione *"to any third
  party"*): i dati grezzi **non entrano in git** (il repo e' pubblico) e **non passano ai soci**; nel repo vanno solo
  codice e risultati aggregati. Vale anche per EODHD, che col piano personale diventa una strada per le azioni non USA
  con i delistati.
- **Insider e politici: per i test non si esclude niente in partenza** (Matteo); i limiti dei dati SEC li mostreranno i
  conteggi. Si parte dalla potenza.

---

## 2026-11-04 — Debito di protocollo E7 e le due proposte del 12/10: **decisi da Matteo**; 0 trial

Rituale di domenica 01/11, tenuto il 04/11 in una sessione su `trad`. Elenco del debito: [referto RSI(2)](../magazzino/registro/referti/rsi2_indici_esito_2026-10-08.md)
§8 e [G2 di H1](../magazzino/registro/referti/ultima_mezzora_G2_2026-10-12.md) §6 e §8. Nessuna famiglia aperta, nessun verdetto cambia.

**Correzioni tecniche, approvate in blocco** (scritte in `docs/QUANT_REVIEW_PROTOCOL.md` e nella checklist del gatekeeper):
overlay solo su sequenze senza sovrapposizioni (`core/sizing.confronta_overlay` riceve ingressi e uscite e si ferma, senza
avvisa); runs test sulla stessa unita' dell'intervallo; ripetizione sui semi della grandezza che decide ciascun verdetto;
descrittivi con errore standard e numero di celle; guardie che congelano anche `core/` e `tests/`, con le versioni delle
librerie; controllo positivo sui dati reali quando l'esito possibile e' un CLOSED; bozza e passate G1 in git prima
dell'approvazione.

**Regole decise** (in `docs/STRATEGY_LIFECYCLE.md`):
1. **Tassonomia** (§5): NON DIMOSTRATO entra fra i verdetti, sempre con l'MDE; verdetto di un test e stato di una
   famiglia separati; nel contatore il campo **`motivo_chiusura`** (`refutata`, `potenza`, `criterio`, `metodo`, o
   `null` se le fonti non lo dicono), controllato da `core/trial_ledger.py`. Assegnato alle 14 famiglie chiuse dalle
   loro fonti, citate nel campo `fonte_motivo`: refutata 4 (livelli, opening_range solo SPX500, round_grid,
   momentum_ultima_mezzora), potenza 4 (tsmom, trend_momentum, forexgump_signals, mr_indici_rsi2), metodo 3 (nxt,
   mentor_signals, london_breakout), criterio 1 (meanrev_kichev), **non ricostruibile 2** (meanrev_vol,
   seasonality_tom).
2. **Forward di una famiglia CLOSED** (§7b): ammesso senza §7, con regola identica, soglia, inizio e numero dichiarati
   prima, senza capitale; **0 trial**.
3. **Contabilita' di una riapertura** (§7a): pre-registrazione nuova nella stessa famiglia, trial sommati, quota del
   binario, i dati di scoperta non validano.
4. **Proposta 2 del 12/10, in forma ristretta** (§7c): un'ipotesi nata da un descrittivo ha una sola conferma, **solo su
   dati forward**; un holdout "mai aperto" non basta perche' non e' verificabile. E' un trial della stessa famiglia.
5. **Proposta 1 del 12/10** (§4bis): le condizioni che la fonte stessa prevede si pre-registrano come varianti, una per
   trial, tutte nel DSR.
6. **Non adottata** (Matteo): una regola sul valore delle previsioni del meccanismo scritte prima ma senza soglia.
7. **Parcheggio** (§7c): le ipotesi nate da un descrittivo stanno in `BACKLOG_RICERCA.md`, sezione "Ipotesi nate da un
   descrittivo" (nasce con la prima voce), con famiglia, `quarantena` e `scade`.

Backlog §E: E7 chiusa. Test: `python -m pytest core/tests` 68 passati (04/11).

---

## 2026-10-25 (9) — Financial Freedom 101, primo blocco: **nessun metodo di lettura macro, previsioni misurabili**; PAC invariato, 0 trial

Cinque video letti per intero, uno alla volta ([scheda](../magazzino/fonti/sorgenti/insight_da_yt/_triage/financial_freedom_101.md)
§10-11). La lettura dell'economia non cambia cio' che l'autore fa coi soldi (lo dice lui, 05/01/2026), salvo il tempismo
sui tassi, gia' rifiutato nel pilastro. Due esempi di interesse composto sono sbagliati nei conti (×23 invece di ×21,0;
"un milione" invece di circa 0,6). Le previsioni datate esistono e le prime misurate danno un esito misto: recessione
"probabilmente nel 2025" mancata; tassi di fine 2024 nell'intervallo giusto; tagli "per tutto il 2026" contraddetti dal
suo stesso aggiornamento di ottobre (da verificare su BEA e FRED). **La regola di arresto non chiude il canale da sola.**

**Da decidere (Matteo):** portare le sue previsioni datate al registro delle previsioni dell'hub, con un criterio scritto
prima. Per il PAC non cambia nulla.

---

## 2026-10-25 (8) — Ponte con l'hub: **le sei decisioni** dopo la simulazione del percorso geopolitica → `trad`

**Contesto.** Matteo dedica il tempo fuori dall'universita' alla struttura geopolitica (progetto suo, nell'hub); le
strategie le sviluppa soprattutto il socio principale. Prima di decidere i punti aperti della scheda d'ingresso
(voce (2)) abbiamo simulato il percorso fonte → previsione → registro → ipotesi → test → applicazione. Il collo di
bottiglia e' il **volume di previsioni** risolte e indipendenti: la misura della fase 1 richiede centinaia di domande,
e le domande brevi si misurano presto ma non informano le esclusioni pluriennali.

**Decisioni di Matteo (25/10):**
1. **Quota separata per l'hub: 1 pre-registrazione a trimestre**, oltre alle 2-3 da fonte esterna delle strategie.
   Raccomandazione contraria di Claude (una quota sola, perche' il limite serve a frenare l'imbuto di tutto il
   workspace): resta agli atti, la decisione e' di Matteo. Compensazione: i trial dell'hub restano nello stesso
   contatore e nello stesso DSR. Codice: campo `binario: "hub"` e budget `prereg_hub_per_trimestre` in
   `core/trial_ledger.py`, con test (`core/tests/test_trial_ledger_quote.py`).
2. **Provenienza `utente_llm`**: indipendente solo su dati oltre il cutoff (contatore e QUANT_REVIEW_PROTOCOL).
3. **Fase 1 positiva = condizione necessaria**, non evidenza nel giudizio del test.
4. **Esclusioni geopolitiche**: famiglia nel contatore di `trad`, decisione sul PAC nel pilastro investing.
5. **Idee rimandate all'hub tracciate anche in `_INTAKE.md`** (prima riga: World Monitor).
6. **Stessa teoria = stessa famiglia** (STRATEGY_LIFECYCLE §3 e §7, gatekeeper).

**Dove sta:** [STRATEGY_LIFECYCLE](../motore/metodo/STRATEGY_LIFECYCLE.md) §8, "Ingresso dall'hub" (gli Aperti sono diventati
Decisioni); gatekeeper (budget); [mappa 01](mappa/01-ciclo-di-vita-e-gate.md). 0 trial.

---

## 2026-10-25 (7) — Chiusura del sospeso: Stock Selector **non validato**, tempo in contante del PAC **nel resoconto annuale**, E7 **al rituale**

**Decisioni di Matteo (25/10).**
- **Score fondamentale dello Stock Selector: NON VALIDATO.** Risolve la divergenza fra la voce 2026-06-02 (*"anti-predittivo"*)
  e la [review del 01/06](../magazzino/registro/referti/stock_selector-2026-06-01.md) (*"non validato, serve PIT DB"*): il segno negativo
  veniva da 4 date su un campione senza fondamentali point-in-time, quindi resta una stima puntuale, non una
  falsificazione. Il selettore cross-sezionale sull'S&P 500 resta archiviato per il momentum (IC nullo a 12 anni); lo
  score fondamentale si puo' testare onestamente con i bilanci SEC gratuiti dal 2009
  ([ricerca dati](../magazzino/registro/referti/ricerca_dati_2026-10-25.md)), se e quando lo vuole chi lavora sulle strategie.
- **Tempo in contante del PAC (buco 47 di Quant Guild): nel resoconto annuale della performance**, non
  nell'healthcheck settimanale. I saldi non entrano nel repo pubblico. Punto aggiunto alla revisione annuale di
  `docs/INVESTING_PILLAR_PLAN.md`.
- **Debito di protocollo E7 e le due proposte del 12/10: si decidono al rituale di domenica** (BACKLOG §E). Oggi
  nessuna famiglia aperta ne ha bisogno.
- **VPS Hetzner: chiusa** (Matteo). Il costo e' azzerato.

**Correzione minore:** l'intestazione di `prop-lab/config/prop_rules.yaml` diceva "solo modelli parametrici" e ora
dichiara le due sezioni (CHANGELOG di `prop-lab` per il socio).

---

## 2026-10-25 (6) — `mentor_signals` **CLOSED, NON DIMOSTRATO** (Matteo)

**Decisione di Matteo (25/10).** La famiglia era IN REVISIONE dal 02/10 senza una misura in programma.
- **Cosa sappiamo:** l'OOS del 07/08 (+0,274 [+0,209; +0,333] sulla finestra estesa, 18/09) e' misurato su un export
  da cui il canale cancella i segnali andati male: 6 su 31 registrati dal vivo, 5 dei quali stop pieni
  ([referto](../magazzino/registro/referti/xat_cancellazioni_2026-10-02.md)). Su sopravvissuti il segno non e' determinato.
- **Cosa non sappiamo:** se il mentore ha un vantaggio. Il forward che doveva dirlo non e' mai partito (test di
  esecuzione del copier CLOSED a 0 trade, 13/10). **Non dimostrato, non refutato.**
- **Contabilita':** 1 trial, contatore CLOSED. **Nel contatore non resta nessuna famiglia aperta.**
- **Riapre** solo con un registro forward dei segnali del canale (id e ora dei messaggi salvati al momento, come fa il
  copier), con data d'inizio e numero di segnali dichiarati prima. Non la riaprono un export nuovo o una rimisura dello
  storico.

---

## 2026-10-25 (5) — `trend_momentum` **CLOSED per potenza** (Matteo), D4 compresa; non refutata

**Decisione di Matteo (25/10):** strada (b) della voce (4), chiudere la famiglia; e alla domanda su D4 (momentum fra
gruppi, ultimo candidato per il round 3): chiudere anche quella.

**Il verdetto, con la forza del test.**
- Coda aperta: **refutata** il 14/08 (l'entrata e' peggio del random).
- Gradiente di volatilita': un LEAD nato dai dati di scoperta (rho +0,857), mai confermato fuori campione. A parita' di
  tempo in mercato la regola perdeva dal random (−0,238 [−0,363; −0,098], diagnostico del 21/09). Il test sugli
  strumenti tenuti fuori **non e' finanziabile sullo scenario onesto con nessun dato**: fuori scala di 2,3-3,8 volte in
  ogni finestra, e anche con infiniti anni di storia servirebbero 7,6 strumenti volatili indipendenti per braccio
  contro i 4-6 che esistono ([referto A1](../magazzino/registro/documenti/TREND_A1_HELDOUT_POWER.md) §5, §8, §9).
- **Non refutato**: il test che lo direbbe non si puo' fare a potenza utile. B2 (03/10), A1 e D4 si chiudono senza
  aver speso il round 3.

**Contabilita'.** Contatore: `trend_momentum` CLOSED, round 2 di 3, nessun trial nuovo. Le famiglie aperte nel
contatore restano una: `mentor_signals` (IN REVISIONE).

**Riapre** solo con evidenza esterna nuova (LIFECYCLE §7):
1. un risultato pubblicato che misuri il gradiente di volatilita' del trend following **contro un ingresso casuale a
   parita' di tempo in mercato**, su strumenti indipendenti dai nostri;
2. un insieme di strumenti volatili e scorrelati abbastanza grande per lo scenario onesto (oggi non esiste: non e' una
   questione di comprare dati);
3. un forward su strumenti nuovi, che a 4,8 trade per strumento-anno richiede anni.
Non la riaprono: un altro indicatore di tendenza (regola 2026-10-08 (3)), la scelta della crypto come braccio alto
(referto §7), un filtro di regime scelto dopo.

---

## 2026-10-25 (4) — A1, potenza per finestra: **per lo scenario ottimistico bastano i dati gratuiti; quello onesto non lo raggiunge nessun dato**, 0 trial

Richiesta di Matteo prima di qualsiasi acquisto ([referto A1 §9](../magazzino/registro/documenti/TREND_A1_HELDOUT_POWER.md), motore
`analysis/trend/a1_potenza_finestra.py`, 25/10). La dispersione fra strumenti del 21/09 e' quasi tutta rumore dei
pochi trade (la differenza vera fra strumenti pesa lo 0,8% della varianza per trade): allungando la finestra
all'indietro sui futures gratuiti (fermi al 2024-03-28) servono meno strumenti.
- **Scenario ottimistico** (durata appaiata, effetto osservato): finanziabile con i futures gratuiti dal 2010, 2000 o
  1990 (servono 5,5 / 4,0 / 3,4 strumenti per braccio, ce ne sono 5,9 / 4,2 / 4,0). **Pinnacle non serve.**
- **Scenario onesto** (effetto dimezzato): fuori scala di 2,3-3,8 volte in ogni finestra; anche con infiniti trade
  servirebbero 7,6 strumenti volatili indipendenti per braccio. **Nessun acquisto lo risolve.**
- Ipotesi forte: l'effetto del 2017-2026 vale anche nei decenni precedenti. Operabilita' invariata (sul broker solo mais e grano).

**Decisione aperta (Matteo):** pre-registrare A1 punto 3 sullo scenario ottimistico con dati gratuiti (ultimo round di
`trend_momentum`, nullo = "non dimostrato") oppure chiudere la famiglia per potenza. Contatore non toccato.

**Anche, dalla stessa conversazione (Matteo, 25/10):** le licenze accademiche (WRDS/CRSP) sono escluse perche' scadono:
serve un dato di proprieta'. Gli acquisti di dati si decidono con chi li usera' (le strategie le sviluppa soprattutto
il socio principale).

---

## 2026-10-25 (3) — Perimetro allargato all'**azionario, globale** (Matteo); World Monitor chiarito

**Decisione di Matteo (25/10, sera):** *"se possibile con i dati ci espandiamo all'azionario in generale, non solo USA:
serve margine e scelta nei dati per vari test, non possiamo essere limitati dai dati per fare backtest."* Il perimetro
della voce 2026-10-03 (4) ("CFD retail, capitale piccolo, dati liberi") si allarga alle azioni, singole e indici, non
solo USA. Vale per la domanda 6 della griglia del modulo 09 (accessibilita').

**Cosa cambia subito.** Per D2, D3, D9, G6, G8 e per la riga delle azioni singole fra le "chiuse in partenza" (BACKLOG
§H) il motivo del blocco passa da "perimetro" a "dati ed esecuzione". Nessuna famiglia si apre: ogni candidato
azionario passa dalla griglia e dalla G1 come gli altri. Tocca anche `trend_momentum` (LEAD): il punto 3 di A1 e' fermo
perche' mancano strumenti indipendenti ad alta volatilita', e le azioni singole sono fra quelli contati in G9 il 03/10
(con futures, crypto e azioni il braccio alto passava da 3,4 a 7,8-10,9: basta per lo scenario ottimistico, non per
quello onesto).

**Cosa resta da decidere (Matteo):**
1. **La regola per comprare dati** (BACKLOG §G): oggi un dato a pagamento si compra solo se sblocca un test
   pre-registrabile con l'MDE calcolato prima. "Non essere limitati dai dati" puo' voler dire comprare un archivio
   ampio prima di avere il test: e' un cambio di regola, e va scritto come tale. Rischio da pesare: un archivio grande
   senza ipotesi spinge a cercare per elenco (modulo 09, "Regole operative").
2. **Il fornitore**: copertura e costi di dati azionari senza survivorship fuori dagli USA sono **da verificare**; in
   casa ci sono solo i prezzi USA letti il 29/09 (G6).
3. **L'esecuzione**: su quale conto si opererebbe un'azione singola (CFD del broker attuale o altro), da verificare. Il
   pilastro investing (PAC) resta separato.
4. **La divergenza sullo Stock Selector**: DECISIONS 2026-06-02 dice score fondamentale *"anti-predittivo"*, la review
   del 01/06 *"non validato"*. Va chiusa prima di ritestare la selezione titoli.

**World Monitor** (voce 6 delle idee del 24/10, chiarita da Matteo): fork di `koala73/worldmonitor` fra le sue repo,
dashboard in tempo reale di notizie e dati sul mondo. Non conserva uno storico datato (le istantanee stanno nel browser
da quando la si apre), quindi non regge un backtest. Il suo "market radar" BUY/CASH e' tendenza e regime, senza misure
pubblicate: quarantena. Integra Polymarket, possibile riferimento del registro delle previsioni: **rimandata all'hub**
([intake](../magazzino/registro/referti/idee_matteo_hub_intake_2026-10-25.md)).

**0 trial**, contatore non toccato.

---

## 2026-10-25 (2) — Ponte con l'hub, lato ricevente: **scheda d'ingresso** per le ipotesi che nascono nell'hub

**Richiesta di Matteo (25/10)**, proposta del gatekeeper: un'idea dell'hub (appunti, studio, geopolitica) diventa
un'ipotesi di `trad` solo con una scheda di sei campi (fonte unica nell'hub, provenienza, controllo contro il repo, dati
gia' guardati, misura fatta nell'hub, baseline previsto) seguita dalle nove domande del modulo 09; ci si ferma al primo
campo che manca. Per la geopolitica la misura e' il registro delle previsioni dell'hub: registro intero, Brier contro
un riferimento con differenza appaiata e cluster sull'evento, criterio scritto prima. Nessun numero minimo fissato:
aspetta il calcolo di potenza, che aspetta la scelta del riferimento (Aperti di `../projects/geopolitica.md`).

- **Dove vive:** [STRATEGY_LIFECYCLE](../motore/metodo/STRATEGY_LIFECYCLE.md) §8, "Ingresso dall'hub". Rimandi: gatekeeper (G1,
  punto 10), `Da distillare/README.md`, [mappa 01](mappa/01-ciclo-di-vita-e-gate.md). Il `CLAUDE.md` dell'hub va
  collegato dalla prossima sessione sull'hub (voce nella pending).
- **Prima prova:** insider pesati con la geopolitica: componente geopolitica **rimandata all'hub** (nessuna misura),
  insider **parcheggiato** (BACKLOG D9). [Intake](../magazzino/registro/referti/idee_matteo_hub_intake_2026-10-25.md).
- **0 trial.** Contatore non toccato.
- **Da decidere (Matteo)**, elencati nel §8: se un'idea dell'hub consuma uno slot esterno; la provenienza delle idee di
  Matteo con razionale scritto da Claude; il peso di una fase 1 positiva; se le esclusioni geopolitiche sono una
  famiglia di `trad` o un test del pilastro investing; se le idee rimandate all'hub si tracciano in `_INTAKE.md`.

---

## 2026-10-25 — Idee di Matteo dall'inbox dell'hub: **smistate all'intake, 0 trial**; nessuna famiglia aperta o chiusa

Prima sessione su `trad` dopo la nascita del ponte con l'hub (`../CLAUDE.md`, "Lavorare su `trad` dall'hub"). Dieci
idee di Matteo, depositate dall'hub in `Da distillare/` con un controllo preliminare, ricontrollate voce per voce contro
il repo: [nota di intake](../magazzino/registro/referti/idee_matteo_hub_intake_2026-10-25.md); fonte in
`fondamenti_tecnici/_sorgenti/appunti_matteo_hub_2026-10-24/`.

- **Tre correzioni al controllo dell'hub.** Le chiusure delle sessioni non sono nuove: H1 e' CLOSED (2026-10-12 (2)),
  e prima ancora London Breakout (2026-05-30) e l'oro notturno (03/10). L'insider non e' testabile con i soli Form 4:
  servono prezzi di azioni singole senza survivorship (BACKLOG G6) e il perimetro azionario. Il quadrante di liquidita'
  e' il framework Fed gia' distillato nei moduli 03 e 06: una occorrenza, non una conferma.
- **Stati.** Candidato: coppie correlate (quarantena; famiglia da decidere alla G1, slot esterno non prima del 2027-Q1
  se poggia sulla letteratura). Bloccate: order flow (D1), insider (**nuova D9**), insider con geopolitica (ponte, voce
  2026-10-25 (2)). In attesa: news e previsioni ("world monitor", chiarimento di Matteo). Gia' risposte dalle regole esistenti:
  strategie on/off (LIFECYCLE §4bis), indicatori EMA, SAR, TMO (stessa grandezza = stessa famiglia), quadrante.
  Respinta nella forma attuale: la ricerca di pattern su aperture e chiusure (ricerca per elenco, modulo 09).
  Rinviata da Matteo: il workspace "tipo Bloomberg".
- **Contabilita'.** 0 trial, contatore non toccato, nessuna pre-registrazione, nessuno slot usato.
- **Priorita' fra i candidati: le fissa Matteo** (decisione del 25/10 sulla divisione del lavoro).

---

## 2026-10-13 (5) — Pacchetto VTOB del socio (order block su XAUUSD): **NON DIMOSTRATO**, chiuso all'intake a 0 trial

**Decisione di Matteo (13/10): strada A.** Il socio ha letto la [nota di intake](../magazzino/registro/referti/vtob_socio_intake_2026-10-11.md),
concorda con i rilievi e aveva proposto lui stesso di chiudere cosi': per i suoi test non aveva le nostre
configurazioni (controllo dei dati, baseline casuale, conteggio delle prove).

**Verdetto.** Non dimostrato, **non refutato**. Il codice e' pulito (nessun look-ahead, fill ottenibili) e i suoi
numeri si riproducono; manca una misura che separi la regola dalla salita dell'oro e dalla selezione fra almeno 46.080
varianti, e sui suoi dati non si puo' piu' fare. Quanto vedevano i suoi campioni: MDE a un solo test 0,32 R (A), 0,55
(B), 0,42 (C), 0,50 (D), contro medie lorde di 0,49, 0,72, 0,42 e 0,41 R, prima di contare le prove. Numeri e fonte
nella nota (misure dell'11/10, `analysis/vtob_intake/descrittivi.py`).

**Contabilita'.** 0 trial. Stessa grandezza di `livelli` (CLOSED) e `nxt` (KILL): nessuna famiglia nuova, contatore non
toccato, nessuna pre-registrazione, nessuno slot esterno usato.

**Cosa lo riapre:**
1. un **registro forward** del socio (demo o reale) con data d'inizio e numero di trade dichiarati **prima**: 109
   trade indipendenti per vedere l'effetto dichiarato per intero (0,465 R), 438 per la meta';
2. oppure il test unico pre-registrato di ablazione della zona (strada B della nota, §6): una decisione esplicita su
   STRATEGY_LIFECYCLE §7 e uno slot esterno, che nel 2026-Q4 non c'e'.

Un backtest nuovo sugli stessi dati, con parametri, filtri o strumenti diversi, **non** lo riapre: sono altre prove
della stessa ricerca.

**Secondo pacchetto (datato 12/10, letto il 13/10): rientra in questa chiusura.** Uscite parziali su A e B e una
strategia sul Nasdaq (US_M30): 535 trade che si riproducono, stesso motore pulito, stessa lettura (490 trade long per
+194,1 R, stesso errore di unita' nello spread dell'oro, "molte varianti provate" senza numero). 0 trial. Dettaglio
nella nota, §8.

**Aperti, dal socio:** campo Digits di XAUUSD sul suo terminale e data del cambio (l'errore di unita' dello spread e'
un'inferenza dai file); swap long per notte del suo conto (nella nota c'e' una stima con un 6% annuo ipotetico); i
risultati di B dal 2011 e di C dal 2018, che il suo pacchetto permette e il report non mostra; l'esito del suo
controllo a ingressi casuali (`controllo.py`).

---

## 2026-10-13 (4) — `agents/` e `skills/` alla radice **ritirati** dopo verifica: nessuno strumento li carica, nessun codice li legge

**Decisione dell'utente (13/10):** si cancellano, **a condizione di verificare prima** che non servano al workspace.

**Verifica (13/10, sola lettura):**
- **Claude Code** carica solo `.claude/agents/` (`quant-gatekeeper`, `mql5-converter`) e `.claude/skills/`;
  `.claude/settings.json` non aggiunge altre cartelle, e nella sessione le voci alla radice non compaiono.
- **Codice**: nessun file `.py`, `.yaml`, `.json`, `.toml`, `.mq5` o notebook li legge. Due sole menzioni, in
  commenti (`notifiers/telegram.py`, `strategies/confluence_levels/__init__.py`).
- **Automazioni**: nessun workflow nel repo, nessuna cartella di configurazione di altri strumenti alla radice.
- **Contenuto**, voce per voce:

| Ritirato | A cosa serviva | Perche' non serve |
|---|---|---|
| `skills/strategy-designer/` | disegnare una strategia e iterare sul backtest finche' "i risultati sono coerenti" | e' il ciclo che [STRATEGY_LIFECYCLE](../motore/metodo/STRATEGY_LIFECYCLE.md) vieta: nessuna pre-registrazione, nessun baseline |
| `skills/backtest-runner/` | lanciare una strategia su piu' backtester | i backtester non esistono (`backtesters/` ha solo l'interfaccia, mai importata); le regole di referto che conteneva sono nel gatekeeper (G2, Checklist 9) e nel modulo `05` |
| `skills/stock-selector/`, `agents/stock_selector.md` | istruzioni per costruire il modulo dal notebook; copia in prosa delle regole di punteggio | il modulo esiste (`strategies/stock_selector/`), la specifica sono notebook e `scoring.py`; selettore archiviato a giugno 2026 |
| `agents/consensus/` (4 personas) | secondo parere sulle scelte del selettore (Stage 4) | mai costruito; selettore archiviato |
| `skills/telegram-notifier/` | configurazione del bot e formato del messaggio | il formato e' nel codice (`notifiers/telegram.py`, con i suoi test), la configurazione in `.env.example` |

**Non verificabile dal repo:** se esiste ancora la routine pianificata che pubblicava lo Stock Selector sul ramo
`claude/weekly-stock-selector` (ultimo commit 2026-05-31), e se il suo testo cita questi file.

**Recupero:** `git checkout 30198f4 -- agents skills`. Da ora skill e agenti nuovi vanno solo in `.claude/`
([CONVENTIONS](../motore/CONVENTIONS.md)).

---

## 2026-10-13 (3) — **Un solo revisore**: il primo e la sua skill ritirati, resta il gatekeeper; regola sui documenti superati

**Decisioni dell'utente (13/10)**, dopo l'healthcheck dell'hub del 12/10:
1. **Il revisore e' uno.** Dal 23/08 ne convivevano due: `agents/quant_reviewer.md` (voce del 24/05, con la skill
   `skills/quant-review/`, in cartelle che Claude Code non carica) e
   [`.claude/agents/quant-gatekeeper.md`](../.claude/agents/quant-gatekeeper.md), nato come file nuovo invece che come
   aggiornamento del primo. Il guasto era scritto dal 02/10 in [mappa 01](mappa/01-ciclo-di-vita-e-gate.md). Il primo
   revisore e la skill sono **cancellati** (recupero: `git show 8f0ca54:agents/quant_reviewer.md`). Le sue domande
   ancora valide sono la **Checklist 9** del gatekeeper, **non bloccante**; la sua letteratura e' in
   [RIFERIMENTI](../magazzino/fondamenti_tecnici/RIFERIMENTI.md). [QUANT_REVIEW_PROTOCOL](../motore/metodo/QUANT_REVIEW_PROTOCOL.md) e
   [STRATEGY_LIFECYCLE](../motore/metodo/STRATEGY_LIFECYCLE.md) §9 nominano il gatekeeper.
2. **Un documento superato si cancella; resta, con "⚠️ Superato" e rimando, solo cio' che serve come storico.**
   Concilia la regola dell'hub del 09/10 con quella di [mappa 02](mappa/02-stato-canonico-e-decisions.md), dove ora
   e' scritta. Un componente che ne sostituisce un altro aggiorna lo stesso file, o ritira il vecchio nella stessa
   sessione.

**Non cambia:** nessun gate e nessuna soglia. Il formato GO / NO-GO / RAFFINA del primo revisore non e' passato: il
verdetto lo dichiara l'utente, e lo Step 7 del protocollo ora lo dice. Le review di maggio e giugno restano nel loro
formato.

**Deciso lo stesso giorno (Matteo):** le quattro domande della Checklist 9 **non bloccano il verdetto**. La risposta
era gia' nel repo: il verdetto si da' sul binario 1R e la taglia non crea vantaggio (LIFECYCLE §4quater; con attesa
positiva la crescita e' positiva sotto il doppio del Kelly, modulo `05`); lo Sharpe sopra 2 e' un campanello, e un
blocco sul numero alto fallirebbe il controllo positivo (voce 2026-10-07); del regime blocca gia' la parte misurabile
(§6a.3, baseline appaiato per anno), il taglio dopo l'esito e' un filtro (§4bis); il contributo al book e' una regola
di allocazione e oggi non e' misurabile, perche' non c'e' un flusso operativo. Prima del capitale tornano la 1
(scelta del rischio; la frazione di Kelly che fa da tetto **non e' ancora fissata**) e la 3 (pre-mortem).
Nello storico (contatore, queste voci, `docs/reviews/`) nessun verdetto e' dipeso solo da una delle quattro.
Il resto di `agents/` e `skills/` alla radice e' stato ritirato lo stesso giorno: voce (4).

---

## 2026-10-13 (2) — Copier XAT: la demo su PC2 **non parte**; test di esecuzione **CLOSED** a 0 trade

**Decisione dell'utente (13/10):** la demo del copier su PC2, prevista da lunedi' 05/10 (voce del 02/10), non e'
partita e non parte: *"non ne vale la pena e il tempo"*.
[COPIER_EXECUTION](../magazzino/registro/documenti/COPIER_EXECUTION_PREREGISTRATION.md) passa da `IN AVVIO` a **`CLOSED`**.

**Cosa dice e cosa non dice.**
- E' una chiusura **per costo, non un verdetto**: nel conteggio N = 60 ci sono **0 trade**, nessun esito e' stato
  visto e nessuna soglia toccata. Non c'e' un MDE da scrivere perche' non c'e' una misura.
- Non dice niente sul segnale di XAT ne' sull'esecuzione col gate (b), il cui E[R] resta non misurato (voce del
  30/09, sera).

**Conseguenze:**
1. Il **forward su cui rimisurare XAT** (voce del 02/10, notte) **non esiste**. `mentor_signals` resta
   `IN REVISIONE` **senza una misura in programma**: frontmatter di
   [MENTOR_SIGNALS_OOS](../magazzino/registro/documenti/MENTOR_SIGNALS_OOS_PREREGISTRATION.md) e contatore aggiornati. Nessun numero di XAT e'
   citabile come edge: lo storico e' selezionato dalle cancellazioni.
2. La **variante del socio** (bracket fisso 1:1 e 1:2), da rigiocare sui segnali del forward, resta non testata:
   0 trial.
3. I monitor a parametri fissi del §8bis e la misura storica del gate (b) non si fanno: servivano prima del capitale.
4. `signal_copier/` resta nel repo; `gold_5tp` resta disattivato in config.

**Per riaprire** servono un host acceso 24 ore su 24 e la finestra di N = 60 segnali eseguiti, come dichiarato il
02/10. La pre-registrazione si riusa com'e', perche' nessun dato e' stato visto.

**Deciso lo stesso giorno (Matteo):** `mentor_signals` **resta `IN REVISIONE`**, senza una misura in programma.

---

## 2026-10-13 — Financial Freedom 101: fonte ricorrente del pilastro investing; due video distillati, il PAC non cambia

**Richiesta di Matteo (13/10):** distillare due video sull'investimento passivo e tenere il canale fra le fonti
ricorrenti, anche per il materiale sulle agevolazioni fiscali.

**Esito.** Letti per intero, uno alla volta, col flusso gia' validato (`yt_fetch.py` → lettura → `rule_extract.py`).
Zero strategie, zero pre-registrazioni, 0 trial. **Nessuna modifica al PAC.** Claim con stato e numeri nella
[scheda](../magazzino/fonti/sorgenti/insight_da_yt/_triage/financial_freedom_101.md); conti rifatti in
[`analysis/pac_intake/verifiche_ff101.py`](../magazzino/registro/codice/pac_intake/verifiche_ff101.py).
- **Il canale era gia' una nostra fonte, senza nome**: il blocco 4 degli appunti del 04/08 e' un suo video. Le due
  occorrenze dell'allocazione 70-80% S&P 500 contano **una**. Corretta in `08_asset_allocation_passiva` la frase
  sull'auto-contraddizione, che dava per scontato un autore unico per quattro video diversi.
- **Mandato** ([`_INTAKE.md`](_INTAKE.md), Fonti ricorrenti): ordine delle operazioni di un caso
  concreto, leve fiscali come domande da tradurre sull'Italia, lettura degli indicatori con previsioni da misurare.
  **Vincoli**: i suoi rendimenti non entrano nel prior (un caso, sopravvissuto, 2009-2025); la lettura macro non
  tocca il PAC; allocazione USA e norme fiscali USA non si importano.
- **Aperti, decide Matteo**: il primo blocco di 5 video (scheda §8) e, alla revisione di settembre 2027, la regola
  dell'aumento della rata a ogni scatto di reddito (scheda §6, [piano §0](../esercizio/pac/INVESTING_PILLAR_PLAN.md)).

---

## 2026-10-12 (2) — H1 momentum dell'ultima mezz'ora: **CLOSED** al train, primo e unico trial; holdout sul DAX **mai aperto**

**Esito** (esecuzione unica del 12/10 sul commit `2b66e65`, dopo l'approvazione;
[esito](../magazzino/registro/referti/esiti/ultima_mezzora_train.txt), fonte dei numeri di questa voce dove non e' indicato altro;
G2 del gatekeeper = **PASSA CON RISERVE**, 0 bloccanti sul verdetto, lettura corretta:
[qui](../magazzino/registro/referti/ultima_mezzora_G2_2026-10-12.md)). SPX500 + NAS100, 1.537 sedute dal 01/06/2020 al 16/07/2026.
Divario fra la posizione proporzionale con tetto e la stessa taglia con direzione casuale: **−0,51 pb a seduta
[−2,01; +0,99], MDE 2,15**. L'effetto atteso dalla fonte, nelle stesse unita', era 4,56 pb; la soglia di CLOSED e' la
meta', 2,28. Il limite alto sta sotto: **con l'intervallo al 95% sono esclusi, su questi dati, il divario che la
correlazione pubblicata produrrebbe con questa posizione (formula del §6 della pre-registrazione) e la sua meta'**
(tutte le otto righe della tabella di esclusione). Regge su 10 semi (limite alto da +0,92 a +1,03) e con blocchi da 1
a 120 sedute (al piu' +1,46; `analysis/ultima_mezzora/verifiche_g2.py`, 12/10). Contro l'altro numero della fonte, il
rendimento della strategia di solo segno (2,72 pb a seduta), la taglia fissa esclude l'effetto pieno; la meta' solo al
margine (+1,28 contro 1,36).

- **Nessuna condizione di PASSA e' soddisfatta**: attesa netta −0,97 pb [−2,43; +0,50], −1,71 a costi tripli; divario
  negativo su entrambi gli indici; guardia a taglia fissa −0,07 pb [−1,38; +1,28], a −0,10 errori standard (soglia
  +1,645). Nemmeno il solo segno passa: con la formula del §6 tradotta in taglia fissa (3,69 pb, meta' 1,84: calcolo
  della G2, non pre-registrato) anche il verdetto a taglia fissa sarebbe stato CLOSED.
- **Controlli prima del verdetto**: numeri noti riprodotti (deviazione dell'ultima mezz'ora 26,4 e 30,7 pb, 1.538
  sedute), 2 sedute escluse su 1.539 per ciascun indice, fill non ottenibili 0 per costruzione, p dagli spostamenti
  0,77 [0,75; 0,80]. Sui 10 semi il limite basso e' stabile; il limite alto, che e' quello che decide, va da +0,92 a
  +1,03 (`verifiche_g2.py`).
- **Ampiezza**: divario positivo in 2 anni su 7 e su 0 indici su 2.

**Cosa dice e cosa non dice.**
- Dice che **su questi CFD, dopo il campione del paper, un effetto della grandezza pubblicata, o della sua meta', e'
  escluso al 95%**. Sul sintetico il CLOSED scattava a torto nel 2,7% dei casi con un effetto dimezzato
  (pre-registrazione §9).
- Non dice che l'effetto e' zero: un divario fino a circa +1 pb a seduta non e' escluso (limite alto +0,99). Ai costi
  usati nel test, 0,37 pb a seduta in media, **non** starebbe sotto i costi: il limite alto dell'attesa netta e'
  +0,50 pb. Un netto positivo e' escluso solo a costi tripli: −1,71 [−3,17; −0,23] (`verifiche_g2.py`, 12/10).
- Non smentisce il paper sul suo campione (futures, 1974-2020). Il test non distingue fra le spiegazioni: decadimento
  dopo la pubblicazione; cambio di regime dopo il 2021 (opzioni a scadenza giornaliera, gia' scritto nella scheda H1
  del backlog); CFD lato denaro al posto dei futures; un difetto della nostra lettura dei dati, che un solo stadio non
  puo' escludere (pre-registrazione §8). Sull'ultimo punto la G2 ha confrontato i rendimenti con un secondo fornitore
  sul 2025-2026 e coincidono.
- **Il 2022** e' l'unico anno con un divario grande e positivo: +4,89 pb, cioe' +1,80 errori standard di quell'anno
  (il 2023 e' a +0,14). E' un descrittivo guardato dopo, il migliore di sette. Sotto il nullo del test l'anno migliore
  dei sette arriva a +4,89 pb nel 6,7% dei casi e a +1,80 errori standard nel 23,8%; fra le 12 celle di sottocampione
  dell'esito la migliore arriva a +1,80 nel 31,1% (`analysis/ultima_mezzora/descrittivo_anno_migliore.py`, 12/10).
  Non si distingue da cio' che il caso produce quando si guardano sette anni. Un filtro di regime scelto adesso
  sarebbe un filtro scelto sull'esito (LIFECYCLE §3 e §4), su una famiglia chiusa.
- **I due controlli del meccanismo** (intervalli da `verifiche_g2.py`, 12/10). L'effetto non cresce col movimento: la
  stima va al contrario (solo segno lordo +1,02 pb nei giorni di movimento piccolo, −1,23 nei grandi; grande meno
  piccolo −2,25 [−5,08; +0,57]). L'inversione il giorno dopo ha il segno atteso (−3,59 pb [−8,75; +1,24]). Nessuno dei
  due si distingue da zero: il meccanismo non lascia impronte misurabili in questo campione.

**Conseguenze.** Famiglia `momentum_ultima_mezzora` **CLOSED** nel contatore, 1 trial su 1, nessun round di
rifinitura. I file europei restano in casa ma **sigillati**: usarli e' una riapertura. La sezione H del backlog non ha
piu' strade vive. Le pre-registrazioni da fonte esterna del 2026-Q4 sono 3 su 2-3: quota piena
(`python -m core.trial_ledger`).

**Riapre** solo con evidenza esterna nuova (LIFECYCLE §7): una replica pubblicata **dopo il 2020** che mostri
l'effetto contro un controllo a direzione casuale, o dati di futures veri con un motivo dichiarato prima per cui il CFD
lo nasconde. Per la regola "stessa grandezza = stessa famiglia" non la riaprono un'altra finestra, il segnale della
prima mezz'ora (Gao et al. 2018) o un filtro di volatilita' sugli stessi indici.

**Revisione G2 (12/10, chiesta da Matteo).** Passata indipendente del gatekeeper fatta dopo la prima stesura di
questa voce: verdetto confermato, lettura corretta in sette punti. Cosa e' cambiato rispetto alla prima stesura
(commit `8f0ca54`):
- avevo scritto che un effetto sotto 1 pb "sta sotto i costi": **falso** sui numeri dell'esito, tolto;
- avevo messo "barre a 5 minuti" fra le spiegazioni senza un numero: tolto; aggiunte le due scritte prima del test;
- "nettamente positivo" per il 2022 era un'impressione: sostituito dalla misura;
- aggiunti i due controlli del meccanismo e la tenuta del limite alto.

**Debito di protocollo emerso** (uno solo l'elenco: G2 §6 e §8): niente percorso per un'ipotesi nata dai descrittivi
di un test chiuso; il §7 non dice come si contabilizza una riapertura; i descrittivi escono senza incertezza; la
ripetizione sui semi copre il limite che non decide; bozza e passate G1 non erano in git prima dell'approvazione.
Tracciato nel [backlog, sezione E](BACKLOG_RICERCA.md). **Nessuna modifica al protocollo e' stata fatta:**
decide Matteo.

---

## 2026-10-12 — H1: pre-registrazione **APPROVATA**, trial speso, esecuzione del train autorizzata

**Decisione di Matteo (12/10).** Approvato il testo della [pre-registrazione](../magazzino/registro/documenti/ULTIMA_MEZZORA_PREREGISTRATION.md)
uscito dalla seconda passata G1, con l'ordine: stato ad APPROVATA, trial segnato come speso, commit, esecuzione del
primo stadio una volta.

- Il trial e' **speso da questo commit**, prima di vedere un solo rendimento (`python -m core.trial_ledger`): la
  famiglia `momentum_ultima_mezzora` e' a 1 di 1.
- L'eccezione a STRATEGY_LIFECYCLE §4quater (strada B, voce dell'11/10) e' **registrata** e vale solo per questa
  famiglia.
- Testo, codice (`analysis/ultima_mezzora/`) e contatore sono congelati da questo commit. Lo script rifiuta di partire
  se uno dei tre ha modifiche, e non riesegue uno stadio che ha gia' un verdetto.
- L'holdout sul DAX resta sigillato: si apre solo se il train da' PASSA, una volta.

Esito del train: voce 2026-10-12 (2).

---

## 2026-10-11 — H1: pre-registrazione in **BOZZA** (terzo slot del 2026-Q4), metrica **proporzionale con tetto**, holdout sul **DAX**

**Decisioni di Matteo (11/10).** (1) Scaricare gli indici europei per l'holdout. (2) Metrica che decide il verdetto:
**posizione proporzionale al movimento della giornata, con un tetto**; il solo segno resta come controllo. (3)
Pre-registrare **adesso**: e' la terza pre-registrazione da fonte esterna del 2026-Q4, che con questa e' pieno
(`python -m core.trial_ledger`).

**Cosa ne e' uscito** ([pre-registrazione](../magazzino/registro/documenti/ULTIMA_MEZZORA_PREREGISTRATION.md), stato BOZZA: non e' approvata e
nessun dato reale e' stato toccato):
- **Due stadi dello stesso trial**: train su SPX500 + NAS100 da 06/2020; solo se PASSA, holdout sul DAX (sigillato,
  scaricato e verificato l'11/10). Massimo esito **LEAD**, gate finale forward.
- **Holdout sul DAX e non sull'Euro Stoxx 50**: su FP Markets l'Euro Stoxx costa 2,58 pb a operazione, quasi tutto il
  lordo stimato; il DAX 0,20 ([referto](../magazzino/registro/documenti/ULTIMA_MEZZORA_FATTIBILITA.md)). Scelta fatta sui costi, prima di
  qualunque rendimento. Euro Stoxx e FTSE restano repliche descrittive.
- **Conflitto con la regola del 06/10, dichiarato e risolto nella bozza.** STRATEGY_LIFECYCLE §4quater dice che il
  verdetto sul vantaggio si da' a taglia fissa e che la taglia "per convinzione" e' un pezzo del segnale. La scelta
  (2) di oggi e' proprio una taglia per convinzione, e io l'avevo consigliata senza controllare quella regola. Nella
  bozza le due stanno insieme cosi': **la proporzionale decide, ma non promuove se il divario a taglia fissa e'
  negativo**. Vale solo per questa famiglia; se Matteo approva la bozza, questa voce e' l'eccezione registrata.
- Codice del test validato **solo sul sintetico** (controllo negativo e positivo, §9 della bozza).

**Revisione G1 del gatekeeper (11/10 sera): BLOCCA**, due bloccanti, nove riserve; nessun difetto che promuova il
rumore (PASSA a torto 1,3-2,0% sui nulli provati). (1) La soglia di CLOSED era in unita' sbagliate: si corregge senza
decisioni. (2) La guardia a taglia fissa non protegge come dichiarato, e sul sintetico la taglia fissa ha **la stessa
potenza** della proporzionale: il motivo con cui avevo consigliato la proporzionale non era misurato. Tre strade (A
verdetto a taglia fissa, B proporzionale con guardia vera, C eccezione dichiarata): **decide Matteo**. Dettaglio nel §9
della bozza. Nessun dato reale toccato.

**Decisione di Matteo sul bloccante 2 (11/10): strada B.** La proporzionale decide, ma con una **guardia vera**: il
divario a taglia fissa deve essere positivo al 5% a una coda (sopra 1,645 errori standard). E' l'eccezione registrata a
STRATEGY_LIFECYCLE §4quater, valida solo per questa famiglia: il verdetto non si da' sul binario a taglia fissa, ma il
binario a taglia fissa deve reggere da solo perche' ci sia un LEAD. Io consigliavo la A (verdetto a taglia fissa).

**Seconda passata G1 (12/10): PASSA CON RISERVE, 0 bloccanti.** I due bloccanti sono chiusi e rimisurati dal
gatekeeper sul codice corretto; le cinque riserve residue (guardia che partiva se git non rispondeva, ripresa non
fatta rispettare, tre di testo) sono chiuse lo stesso giorno. Dettaglio nel §9 della bozza. Nessun dato reale toccato.

Prossimo: **approvazione di Matteo sul testo**; solo dopo, contatore e commit, poi l'esecuzione (una volta per stadio).
Approvazione arrivata il 12/10: voce 2026-10-12.

---

## 2026-10-09 — PAC: budget fissato, rata **confermata a 100 €/mese**, il margine va in top-up; partenza a ottobre

**Fatti (dichiarati da Matteo il 09/10).** Matteo ha atteso l'ultima rata dello stipendio estivo per fissare il budget
dell'anno: con la rata da 100 €/mese **resta margine**. IBAN del conto Trade Republic **italiano**; promo 3% per nuovi
clienti **attiva** (interessi gia' accreditati per due mesi); il conto Trade Republic serve **solo al PAC**, le spese
passano da un altro conto, quindi il vincolo del serbatoio e' separato per costruzione.

**Nessuna decisione nuova: si applica il §0 del 07/08** ([INVESTING_PILLAR_PLAN §0](../esercizio/pac/INVESTING_PILLAR_PLAN.md)).
- La rata resta **100 €/mese**. Il margine e' calcolato su entrate ormai note ma su spese ancora **pianificate**: la
  rata si rivede solo alla revisione di settembre, su surplus **verificato** da un anno di spese reali, e solo per reddito.
- Il margine entra come **top-up** quando il mese lo permette, cioe' a consuntivo e non in anticipo sul budget, in
  ordini manuali da **almeno €150** (l'ordine manuale costa €1).
- Gli interessi, compresi i due mesi gia' maturati, entrano come top-up a fine ciclo.

**Partenza slittata** da fine settembre a ottobre: costo nullo. Il ciclo diventa ott 2026 – set 2027, 12 rate = €1.200,
e la revisione resta a settembre 2027.

**Aperti** (checklist del §0): creazione del piano in app con pagamento dal saldo, scadenza della promo, costi ex-ante e
sede di esecuzione al primo ordine, bollo sull'estratto. Il regime amministrato resta `verificabile` fino alla prima
certificazione fiscale (2027): l'IBAN italiano e' necessario, non sufficiente.

---

## 2026-10-09 — H1 (momentum dell'ultima mezz'ora) e' una **famiglia nuova**; costi e dati verificati a 0 trial

**Decisione di Matteo (09/10):** H1 e' una famiglia nuova, `momentum_ultima_mezzora`, non una riapertura di
`opening_range`: *"si assomiglia per principio all'ORB"*, ma e' un'altra ipotesi. La mia raccomandazione era la
riapertura via §7 (backlog H1, passo 1); la decisione e' sua.

**Perche' e' coerente con la regola del 08/10 (stessa grandezza = stessa famiglia).** La regola impedisce di aprire
una famiglia cambiando **indicatore**. Qui cambia il **meccanismo**: l'ORB poggiava sull'asta d'apertura, H1 sulle
coperture obbligate di chi e' corto di gamma a ridosso della chiusura (classe 2, Baltussen et al. 2021), con una
finestra di segnale diversa. E' l'ultima riga della tabella di STRATEGY_LIFECYCLE §3: nuova ipotesi con razionale
economico indipendente, quindi nuova pre-registrazione.

**Le due condizioni che tengono in piedi la regola** (il gatekeeper le verifica alla G1):
1. la pre-registrazione **dichiara la parentela** con `opening_range`;
2. i dati gia' attraversati dall'ORB (SPX500 e NAS100 Dukascopy 2012-2026, US100 e US500 MT5) **non possono fare da
   holdout sigillato**: al massimo da campione di sviluppo. L'holdout va su strumenti mai usati dall'ORB, o su un forward.

**Fatto a 0 trial (09/10)**, numeri in [ULTIMA_MEZZORA_FATTIBILITA](../magazzino/registro/documenti/ULTIMA_MEZZORA_FATTIBILITA.md):
- **passo 2, costi**: sotto la soglia dichiarata l'08/10 su US500 e US100;
- **passo 3, dati**: i file in casa reggono; l'oro M1 Dukascopy (2020-2026) e' l'unico strumento in casa sia fuori dal
  campione della fonte sia mai usato dall'ORB. **Il server FP Markets non ha uno scarto fisso** (New York + 7 ore, ma +6
  dal 10 al 13 marzo 2025): il fuso si verifica **giorno per giorno** con la pausa dei futures, mai con una regola fissa.

Restano: potenza (passo 4) e slot (passo 5). Nessun trial speso; la famiglia entra nel contatore con la bozza G1.

---

## 2026-10-08 (4) — Candidato A: **NON DIMOSTRATO (MDE 0,446%)** al primo e unico trial; famiglia **CLOSED** per potenza

**Esito** (esecuzione unica del 08/10 dopo l'approvazione di Matteo, committata con trial e apertura prima del test;
[referto](../magazzino/registro/referti/rsi2_indici_esito_2026-10-08.md), G2 = CORREGGI la lettura, 0 bloccanti sul verdetto,
[qui](../magazzino/registro/referti/rsi2_indici_G2_2026-10-08.md)). Divario reale − casuale a durata copiata, netto: **+0,307% a trade
[−0,009; +0,615]**, 233 trade in 142 episodi. LEAD mancato sul solo limite basso del divario (soglia B_NULL 0,09),
CLOSED come etichetta mancato perche' il limite alto supera 0,50. Per il §8 della pre-registrazione la famiglia si
chiude, **senza round di rifinitura**: **non refutata**, il test non poteva distinguere un eccesso sul caso fra 0 e ~0,6%.
- **Nessuna fonte confermata**, nessuna smentita sulla regola testata: Murtazin non escluso ne' nel suo metro ne'
  tradotto; QuantifiedStrategies 0,95% escluso al margine, ma la sua variante esce piu' tardi (referto §3).
- **Attesa netta +0,462% e win rate ~80% sono contro zero**: contengono la crescita degli indici (il casuale fa
  +0,155%). Non si citano come vantaggio (voce **M1**).
- **Doppio binario non interpretabile su questo test**: l'overlay ha visto trade sovrapposti fra indici (look-ahead di
  informazione, falsi AGGIUNGE 36% nei sintetici). L'AGGIUNGE di O3 non si cita. Errore mio nella pre-registrazione,
  non visto nelle passate G1.

**Riapre** solo con evidenza esterna nuova (LIFECYCLE §7): un eccesso pubblicato **contro un ingresso casuale a durata
copiata**, su dati indipendenti. Il forward su questi due indici non e' praticabile: ~17 trade l'anno, MDE ~0,74% in
5 anni, ~18 anni per arrivare a 0,39%. Per la regola "stessa grandezza = stessa famiglia" (voce (3)) un altro
oscillatore di spostamento dalla media sugli stessi indici non la riapre. **Debito emerso** (referto §8): controllo dei
trade sovrapposti in `confronta_overlay`, unita' del runs test, NON DIMOSTRATO assente dalla tassonomia del LIFECYCLE §5.

---

## 2026-10-08 (3) — Indicatori tecnici: **stessa grandezza = stessa famiglia** (regola approvata); strade testabili nel backlog, sezione H

**Decisione di Matteo (08/10):** vale anche per gli indicatori la regola per cui due strumenti che misurano la **stessa
grandezza** sono **una sola famiglia** nel contatore. Le grandezze sono sei, piu' il tempo come condizionamento
([10_indicatori_tecnici §2](../magazzino/fondamenti_tecnici/10_indicatori_tecnici/principles.md)): tendenza, spostamento dalla media,
volatilita', volume, livelli, forma della candela.

**Cosa cambia in pratica.**
- RSI, Stocastico, Williams %R, CCI, %B di Bollinger e z-score sono una famiglia; medie mobili, MACD, Donchian, momentum
  di serie storica, Supertrend, SAR e ADX un'altra (Levine-Pedersen 2016: sono filtri equivalenti dei rendimenti passati).
- Un indicatore nuovo che misura la grandezza di una famiglia **CLOSED** non la riapre: e' un ritocco (STRATEGY_LIFECYCLE §7).
  Esempio: la pitchfork e' un livello inclinato, quindi `livelli` e B6, chiuse; senza evidenza esterna non si testa
  (backlog H4).
- Vale anche per la strada piu' promettente uscita dalla ricerca: il momentum dell'ultima mezz'ora (Baltussen et al.
  2021) usa il rendimento intraday gia' fatto, come l'ORB, quindi si tratta come possibile **riapertura di
  `opening_range` via §7** (risultato pubblicato), non come famiglia nuova che ricarica il budget. La decisione finale si
  prende alla G1, col parere del gatekeeper (backlog H1).

**Razionale.** Un indicatore e' un riassunto del prezzo: cambiare indicatore dentro la stessa grandezza equivale a cambiare
un parametro. Contarli come famiglie diverse ricaricherebbe il budget di tentativi senza informazione nuova; e' lo stesso
motivo per cui B2 non poteva essere una famiglia a se' (29/09).

**Dove e' scritta:** [STRATEGY_LIFECYCLE](../motore/metodo/STRATEGY_LIFECYCLE.md) §3 (tabella dei trial) e §7; gatekeeper (budget);
modulo 10 (Regole operative). Nessun trial speso, nessun verdetto toccato.

**Strade testabili** distillate dalla ricerca dell'08/10 in [BACKLOG_RICERCA §H](BACKLOG_RICERCA.md): una strada vera
(H1, momentum dell'ultima mezz'ora), una che dipende dal verdetto del candidato A (H2), il resto bloccato o chiuso con il
motivo.

---

## 2026-10-08 (2) — Candidato A: RSI(2) sugli indici USA, test unico sulla storia (pre-registrazione in BOZZA)

**Decisione di Matteo (08/10):** dopo il referto di potenza ([MR_INDICI_POTENZA](../magazzino/registro/documenti/MR_INDICI_POTENZA.md)), test sulla
storia *"per sicurezza e per avere una misura nostra, a prescindere dall'esito"*, accettando il costo del trial.
Famiglia `mr_indici_rsi2` nel contatore (0/1 trial, **secondo slot esterno del 2026-Q4**, `gate_finale: forward`).
Pre-registrazione: [MR_INDICI_RSI2_PREREGISTRATION.md](../magazzino/registro/documenti/MR_INDICI_RSI2_PREREGISTRATION.md).

**Supera lo scarto del 17/08**, che bocciava questa regola senza test come *"beta-trap"* (long-only su indice in
rialzo): l'obiezione vale contro zero, e il baseline primario la neutralizza (ingresso casuale long nello stesso regime,
tenuto **gli stessi giorni**: beta e deriva per giorno stanno in entrambi i bracci). **Non e' una riapertura** di
`meanrev_vol` (regola diversa, fonte esterna che sceglie gli indici indipendentemente, tetto LEAD con forward).

**Revisione G1 del gatekeeper: BLOCCA**, tre bloccanti. Corretti: cluster per episodio (quello per data lasciava fuori
il 37% di trade sovrapposti fra indici) e questa voce. **Soglia di CLOSED** (confrontava il lordo assoluto pubblicato con un
divario al netto della deriva): Matteo ha **delegato la scelta** chiedendo la massima trasparenza sui risultati; scelta
l'**opzione (c)**: CLOSED se escluso un **eccesso sul caso** di almeno 0,50%, piu' una **tabella di esclusione** che giudica
ogni fonte nel suo metro (lordo assoluto) e, solo per Murtazin, tradotta con la crescita del suo campione.
**Seconda passata G1: BLOCCA** su tre punti, corretti: la prima tabella traduceva con la nostra crescita ed era un'identita'
(errore mio); tre testi dicevano ancora la soglia vecchia; il divario a durata copiata ha una **distorsione positiva sotto il
nullo** (~+0,05%), ora misurata prima del test (`calibra_nullo.py`) e usata come soglia del LEAD (B_NULL). Corretto anche il
**PSR in `core/quant_metrics.py`** (mancava 0,5·SR²; verdetti storici invariati, effetto < 0,005 su Sharpe giornalieri).
MDE e controlli: pre-registrazione §6 e §9.

---

## 2026-10-08 — Infrastruttura chiusa per i test veri; collaudo su dati reali POSITIVO (0 trial)

**I tre punti bloccanti chiusi** (richiesta di Matteo, 08/10): (1) `prop-lab` registra ogni variante e ogni apertura
del fuori campione con l'id della famiglia, e `core.trial_ledger --check` confronta registro e contatore; (2) su dati
reali niente test senza famiglia nel contatore con pre-registrazione **APPROVATA**, fuori campione una volta,
`all` che si ferma prima della conferma (`prop-lab/lab/gate.py`); (3) gatekeeper con la checklist 8 (doppio binario,
prop). **Prova di catena** in una copia isolata: quattro dipendenze trovate e corrette (percorsi relativi, niente nome
utente nei file, giorni con barre, zero candidati: ora la famiglia muore senza aprire il fuori campione).

**Collaudo** ([referto](../magazzino/registro/referti/collaudo_prop_lab_2026-10-08.md)) con la famiglia di controllo `controllo_casuale`
(ingressi e direzione a caso) su XAUUSD H1 ed EURUSD H1 reali, criteri dichiarati prima (commit `a1259bd`, gia' `1a32307`):
**zero PROMOSSA** (2 e 3 NON_DIMOSTRATA), pipeline completa, contatore a exit 0, nessun percorso assoluto.
Due letture utili: le 36 varianti di un controllo casuale sono **3 estrazioni indipendenti** (per seme si muovono
insieme), quindi la "quota di varianti positive" non e' evidenza; e con i costi d'esempio il costo a H1 vale
~0,05-0,08R per trade.

**Annotati, non risolti:** costi del broker reale in `symbols.yaml` (mancano US100/US500); `EURUSD_H1.csv` ha 90.000 righe
esatte (probabile limite dell'export MT5) da verificare prima di un test su EURUSD. Prossimo passo: scelta del primo
candidato di ricerca con Matteo.

---

## 2026-10-07 (2) — Regolamenti prop, secondo passaggio Comet; l'ottimo di rischio del 06/10 dipendeva dal limite di tempo

**Regolamenti** (0 trial, input). Secondo passaggio di Comet portato da Matteo, salvato integrale in
[reviews/prop_regolamenti_comet_2026-10-06.md](../magazzino/registro/referti/prop_regolamenti_comet_2026-10-06.md). Ora ogni valore
ha la frase citata, ma gli "URL" sono nomi di pagina: stato **`citato_senza_url`**, per orientarsi e non per
decidere con soldi. Griglia aggiornata in [PROP_FIRM_CRITERIA §3 e §3bis](../esercizio/prop/PROP_FIRM_CRITERIA.md).
- Risolti: daily FTMO (5% del capitale iniziale dal saldo delle 00:00 CE(S)T, flottante incluso: come il
  simulatore), obiettivi FundedNext 8%/5%, **The5ers 149 = prezzo promozionale**.
- **Contraddizioni fra i due passaggi, registrate e non risolte**: FundedNext consistency e costo; FTMO 1-Step
  "nessuna consistency" contro **Best Day Rule 50%**.
- FundedNext, livello del daily: "soglia fissa a 95.000" e' una deduzione di Comet contro la frase *"in a single
  day"*. Resta `null`, ed e' l'unico campo che manca per simulare lo Stellar 2-Step.
- Per noi: FundedNext ammette EA **solo sotto i 50k**; FTMO 1-Step ha una consistency che tocca i payoff 1:3;
  FundedNext nel funded conta il 40% dei profitti attorno alle news.
- Domande mirate per il prossimo giro: [prompt_comet_regolamenti_prop.md](../esercizio/prop/prompt_comet_regolamenti_prop.md) §C.

**Correzione della voce del 06/10.** Avevo scritto che il rischio fisso che massimizza il pass rate e' ~2% anche con
E +0,10R. Quel numero veniva da un orizzonte simulato di 120 giorni, che il simulatore conta come fallimento. Sulle
regole FTMO, che **non hanno limite di tempo**, con un orizzonte di un anno: E +0,10 → **1% (77%)**, E +0,20 → **1%
(97%)**, E 0 → 1-2% (~30%), E −0,10 → 3% (13%). Era il limite di tempo a spingere verso il rischio alto; senza limite
e con un vantaggio vero vince il rischio basso. Anche il **benchmark a vantaggio zero dipende dall'orizzonte**
(all'1%: 13% con 120 giorni, 30% con un anno). L'orizzonte ora si sceglie sulla firm (`max_days_default`: 250 dove
non c'e' limite, 120 dove il limite non e' stato trovato). Corretto in STRATEGY_LIFECYCLE §4quater.

---

## 2026-10-07 — Pipeline di `prop-lab` corretta con due controlli; dati sensibili fuori dal repo pubblico; regolamenti Comet in quarantena

**Decisioni di Matteo (07/10):** (1) correzioni ai difetti 1 e 2 della pipeline del socio approvate; (2) il repo
e' pubblico e deve restarlo (i soci lo consultano), ma **senza dati sensibili**: nomi, export di chat, orari.
`prop-lab` va su GitHub; (3) la sua strategia manuale va nel workspace.

**Pipeline (0 trial, strumenti).** Il verdetto della conferma diventa PROMOSSA / NON_DIMOSTRATA / SCARTATA, deciso
dal limite basso dell'intervallo fuori campione corretto con Bonferroni per i candidati, con l'MDE accanto.
NON_DIMOSTRATA non va in demo. I dati demo diventano due controlli su un percorso a passi di un minuto: random
walk (niente da trovare) e mean reversion dichiarata (`--forza`). Esiti: **0 promosse su 9 random walk** (il
vecchio DA_OSSERVARE mandava un candidato in demo in 5 su 8), **2 su 8** con la mean reversion debole,
**8 su 8** con quella forte.
- ⚠️ **Errore mio, trovato dal controllo positivo.** Avevo proposto anche DSR ≥ 0,95 obbligatorio: con quella
  soglia la pipeline non promuoveva nemmeno un vantaggio iniettato enorme (fuori campione +0,85R, limite basso
  +0,68R, DSR 0,90). Il test fuori campione sui candidati scelti prima di guardarlo, con Bonferroni, e' gia' il
  test valido. Il DSR resta riportato come diagnostica (`min_dsr: null`).
- **Limite di `ev_vs_zero`**, misurato sui controlli: toglie il valore d'opzione della challenge ma **non il
  caso** (sul random walk e' positivo al 100% fuori campione sui candidati usciti fortunati). Decide il verdetto;
  per un candidato vero serve `evaluate_ci`. Scritto in STRATEGY_LIFECYCLE §4quater.

**Privacy.** Riscritti i 4 commit locali del 06/10 (mai pushati) per togliere due righe di chat (nomi e orari) e
due nomi di persona: non esistono in nessuna versione. Il numero del conto demo del socio era **gia' pubblico** dal
commit `c10b846`: tolto dai documenti attuali; dalla storia di GitHub solo con un force push, non fatto.

**Regolamenti delle firm (Comet, 06/10):** FTMO, FundedNext, The5ers in `prop-lab/config/prop_rules.yaml`,
`stato: da_verificare`, perche' sono arrivati senza citazioni, con un campo ambiguo per colpa del prompt (base
contro punto di misura della perdita giornaliera) e un costo sospetto (The5ers 149 per 100k). Il simulatore ora
rifiuta un regolamento incompleto con l'elenco dei campi: simulabile solo `ftmo_2step`, per il pass rate. Griglia
in [PROP_FIRM_CRITERIA §3 e §3bis](../esercizio/prop/PROP_FIRM_CRITERIA.md); prompt corretto in
[prompt_comet_regolamenti_prop.md](../esercizio/prop/prompt_comet_regolamenti_prop.md). Gia' visibile, se i dati reggono:
FTMO e FundedNext contano il flottante nel daily (criterio 1.1), ma quel criterio era nato da `nxt_fade`, oggi KILL.

**Strategia manuale di Matteo** in `fondamenti_tecnici/strategie_candidate/`: il nucleo meccanico e' la famiglia
livelli (CLOSED); le parti discrezionali si misurano solo in forward.

---

## 2026-10-06 — `prop-lab` del socio entra in `trad`; la gestione del rischio si legge su **due binari**

**Origine.** Sessione del 04-05/10 col socio **VELTRIX** (non il socio discrezionale): un'AI ha generato `prop-lab`, una pipeline
"famiglia di strategie → backtest ideale → costi → prop × 35 profili di rischio → conferma OOS", e la
sessione ha distillato due video. Valutazione del 05/10 (prove nello scratchpad, riassunte in
[`prop-lab/CHANGELOG.md`](../motore/prop-lab/CHANGELOG.md)):
- **motore sano**: nessun look-ahead; su un random walk a passi di un minuto l'attesa lorda e' −0,0004R;
- **un EV prop positivo non prova niente**: a vantaggio zero il profilo guardia giornaliera al 3% passava ~30%
  delle due fasi con EV ~+1.900 € per tentativo. La challenge e' un'opzione, e scegliere il profilo con l'EV piu'
  alto premia il rischio alto;
- **il funnel non filtra il rumore**: su 8 random walk senza vantaggio almeno un candidato arriva a
  DA_OSSERVARE in 5 serie su 8 (0 PROMOSSA, DSR massimo 0,24);
- due crash su Windows (YAML in cp1252, pool di processi).

**Decisioni di Matteo (06/10):**
1. **Il materiale del socio entra nel repo come nostro, in git.** Due repo distinti (protezione dagli errori)
   tenuti allineati come se fossero uno: ogni modifica va in `prop-lab/CHANGELOG.md`. Commit di provenienza
   con il materiale com'era arrivato, poi le nostre modifiche.
2. **Doppio binario, sempre, a prescindere dall'esito**: rischio fisso 1R (l'unico per il verdetto) piu' gli
   overlay di una libreria fissa, approvata cosi': **O1 cuscinetto, O2 guardia giornaliera, O3 serie di
   perdite, O4 avvicinamento al target** (O2 e O4 solo prop); anti-martingala esclusa. Regola completa in
   [STRATEGY_LIFECYCLE §4quater](../motore/metodo/STRATEGY_LIFECYCLE.md), step 5bis del protocollo.
3. Vale **da qui in avanti**; sulle famiglie CLOSED la domanda e' stata se l'aritmetica lasciasse un dubbio
   (sotto).

**Cosa e' stato costruito (0 trial):** `zero_edge` ed `evaluate_ci` nel simulatore di `prop-lab` (proprietario
unico della logica), ponte [`core/prop_sim.py`](../motore/core/prop_sim.py), libreria e confronti in
[`core/sizing.py`](../motore/core/sizing.py); fase 3 della pipeline ordinata per `ev_vs_zero`; correzioni Windows.
Gli EV del report demo del socio si riproducono al centesimo. Test: 247 passati, 2 saltati.

**Il principio** che regge il doppio binario: guadagno = Σ E[size]·E[R] + Σ Cov(size, R). Una size decisa dal
passato non ha covarianza con esiti indipendenti, quindi un overlay non crea vantaggio. Ha valore solo con esiti
raggruppati (si misura contro la sequenza rimescolata; falso allarme 5% per overlay, verificato su 200 sequenze)
o con un obiettivo a barriere (si misura contro il vantaggio zero). Misurato il 06/10 su due fasi 10%+5%: il
rischio fisso che massimizza il pass rate e' ~3% con E −0,10R e 1-2% con E +0,20R. Piu' il vantaggio e' scarso,
piu' l'ottimo e' audace.

**Non integrati:** i prompt del video 2 (le 9.000 sono ~300 configurazioni × 30 asset, selezione fatta sul fuori
campione, bootstrap che non puo' cambiare lo Sharpe); nautilus_trader (nessun adattatore MT5: riapre con un conto
futures); LuxAlgo prop-firm-sim (stesso punto cieco). Righe in `_INTAKE.md` e nella memoria delle repo.

**Famiglie CLOSED** ([referto](../magazzino/registro/referti/doppio_binario_closed_2026-10-06.md)): per aritmetica solo **ORB su
NAS100** (1R −0,056, MDE 0,135) e' abbastanza vicino a zero perche' una dipendenza forte possa cambiare il quadro;
le altre o non sono sequenze di trade o stanno oltre −0,11R. Misura descrittiva dichiarata prima (commit
`7458b1c`), 0 trial: **nessuna dipendenza fra gli esiti** (runs z −0,08; O1 e O3 dentro la banda del rimescolato).
Il dubbio era l'unico e si chiude: nessuna CLOSED cambia quadro. Di contorno, SPX500 (refutato, −0,094R) mostra
in prop un EV di +339…+783 € per tentativo con `ev_vs_zero` tutto sotto zero: il caso da manuale del perche' un EV
prop non si cita da solo.

---

## 2026-10-05 — Gump: **NON DIMOSTRATO (MDE 0,130R)** al primo e unico trial; famiglia **CLOSED** con due condizioni di riapertura

**Esito** (esecuzione unica del 02/10, [referto](../magazzino/registro/referti/forexgump_esito_2026-10-02.md), G2 = PASSA con riserve
[qui](../magazzino/registro/referti/forexgump_G2_2026-10-02.md)). Caso 4 del §6: d = −0,007 [−0,082; +0,069], CI a cluster per
giornata, n 1.774 su 574 giornate. MDE pre-registrato 0,130R su d, 0,171R su E[R]. **Non dimostrato non vuol dire
refutato**: il CI rende poco plausibile un d sopra ~0,07R (un divario mentore − opposto sopra ~0,14R), sotto questa
esecuzione.
- Copiato a L = 10 s con bracket ricentrato: **E[R] −0,342R [−0,431; −0,248]** (ottimistica −0,305, stress −0,636).
  La perdita e' il costo di transare, non un'abilita' negativa: il lato casuale perde quasi lo stesso. Cancellazioni
  e modifiche dell'export spingerebbero verso l'alto: il numero e' conservativo rispetto a loro.
- Ai **livelli postati** (come copia il socio): win rate 32,8%, R/R effettivo mediano **2,11** (solo il 21% dei trade
  arriva a 1:3), pareggio senza costi al 37,3%, E[R] −0,156R [−0,226; −0,082] (appendice del referto, 05/10, 0 trial).
- Step 3bis: prezzo postato gia' superato al momento d'agire nel **99,6%** dei trade, scarto mediano 1,73 $, presente
  **gia' al messaggio**. Il vantaggio del mentore e' reale ma si incassa **prima** che il segnale arrivi. Il backtest
  al prezzo postato non e' ottenibile e non si cita.
- Descrittive (latenza, varianti, anni, categorie, post-cutoff, momentum): 0 trial, descrittive **per sempre**.

**Decisione dell'utente (05/10): CLOSED**, non INSUFFICIENT DATA: quella categoria vale per n < 50 con soglia di
raccolta dichiarata prima, qui n = 1.774. CLOSED non chiude la porta: si riapre con evidenza nuova (LIFECYCLE §7),
sempre con una **nuova pre-registrazione**, se:
1. **il mentore cambia formato o tempistica** dei segnali (pubblica prima di entrare, ordine limite raggiungibile,
   feed all'istante d'ingresso): e' un generatore di segnali diverso, si misura sui segnali successivi al cambio;
2. **il journal del socio** in configurazione "come postato" arriva a **≥ 780 trade eseguiti** e il limite inferiore
   del CI 95% a cluster per giornata del suo E[R] **supera −0,156R** (la simulazione e' smentita dai fill veri).
   780 = potenza 80% per 0,156R con sd efficace 1,556: circa **2,6 anni** a ~296 segnali l'anno. Prima di quella
   soglia il journal non si legge come verdetto.

Le configurazioni 8-8 e 10-7 del socio sono geometrie non testate: un loro risultato e' un'ipotesi nuova, non una
riapertura. **La demo del socio continua** a 0 trial (spread reale, latenza, id dei messaggi per le cancellazioni).
Nessun capitale.

**Perche' non un'altra etichetta:** una famiglia aperta senza una misura in corso con una soglia scritta prima resta
aperta per sempre. L'argomento "a 1:3 basta il 25%" e' la voce **M1** del registro dei bias: aritmetica del pareggio,
non una misura; la misura c'e' e dice 32,8% contro 37,3% necessario a R/R 2,11.

---

## 2026-10-03 (5) — La fase RICERCA ha un metodo: modulo `09_fonti_di_vantaggio` (bozza B, conferma A)

**Constatazione di Matteo (03/10):** da tempo il lavoro era buono nell'**analizzare e dare verdetti**, ma
mancava del tutto la parte **produttiva**: capire da dove nasce un vantaggio, con quali strumenti e dove
costruire una strategia. Verificato nel repo: c'erano il metodo di verifica (ciclo di vita, protocollo,
gatekeeper, `core/`) e un template per documentare, **nessun metodo per arrivare a un'ipotesi**. Cercavamo
per elenco.

**Deciso:** flusso **B → A**. Bozza di Claude subito,
[`fondamenti_tecnici/09_fonti_di_vantaggio/principles.md`](../magazzino/fondamenti_tecnici/09_fonti_di_vantaggio/principles.md),
stato `quarantena`; poi ogni voce si conferma con fonti umane (Ilmanen, Pedersen, Harris, McLean-Pontiff,
Harvey-Liu-Zhu: piano nel §6 del modulo). Agganciato a `STRATEGY_LIFECYCLE` §1 e alla mappa.

**Cosa mostra gia' la griglia sui nostri verdetti:**
- quasi tutto il budget e' andato nella classe **errori comportamentali**, la piu' affollata;
- i **premi** sono bloccati dal perimetro;
- i **flussi forzati** non sono mai stati guardati;
- l'unico binario vivo (mentore, Gump) sta nella classe **informazione comprata da terzi**.

Le direzioni di lettura del §5 **non sono ipotesi**: entrano solo con una fonte umana (provenienza, §8).

---

## 2026-10-03 (4) — Ricerca nel repo: **regola dell'1% sul VIX** e **carry FX** chiusi all'intake, 0 trial

Richiesta di Matteo dopo la voce (3). Inventario completo in [reviews/ricerca_repo_2026-10-03.md](../magazzino/registro/referti/ricerca_repo_2026-10-03.md).

1. **Regola dell'1% sul VIX** (funnel B1.4, *"il test piu' economico"*), chiusa per potenza. Sono
   **35 eventi in 14,6 anni** (conteggio approssimato, 0 trial: nessun esito guardato). L'MDE sul giorno dopo
   e' **0,49%**. Macroption (1990-2013) trova **+0,01% / −0,07%** sui giorni con S&P e VIX in salita insieme.
   Il modo di fallire dichiarato dalla fonte (VIX che risale sui massimi storici per le coperture) e' il regime
   descritto da Cboe per il 2026.
2. **Carry FX** (pipeline del 02/05, voce 7), chiuso perche' il premio e' sparito dopo il 2008 secondo due fonti
   indipendenti (Fan et al. 2022; Citi via Reuters, 15/05/2026). I nostri dati FX partono dal 2012: MDE Sharpe
   **0,73** contro un premio atteso vicino a zero. Swap letti in MT5 il 03/10: il broker passa il carry sulle
   coppie con lo yen (long USDJPY circa +2,3% l'anno sul nozionale, stima mia), non sugli emergenti.

**Correzione della voce (3).** Ho scritto che i premi alla portata del retail sono *"gia' presi o fuori
perimetro"*, dimenticando il carry, che invece e' alla portata. La frase corretta e': **gia' presi, fuori
perimetro, oppure spariti dopo il 2008**. La conclusione non cambia.

**Segnalato, non corretto:** la riga *"Il piu' conveniente adesso: G1 (b)"* del backlog e' **piu' vecchia** della
voce 2026-10-02 (notte), che ha messo XAT in revisione per storico selezionato. Un replay piu' preciso di quello
storico non misura piu' l'edge. Decide Matteo se declassarla.

**Lettura d'insieme:** nel perimetro attuale (CFD retail, capitale piccolo, dati liberi) non resta un'ipotesi
testabile a potenza utile che non sia gia' chiusa. Le leve sono note: piu' strumenti indipendenti (G9), un
conto futures, e il tempo (forward XAT dal 05/10, Gump).

---

## 2026-10-03 (3) — COT / premio di copertura sulle commodity: **CHIUSO a 0 trial** (strada A)

**Decisione dell'utente (03/10):** strada A del [referto di potenza](../magazzino/registro/documenti/COT_PRESSIONE_POTENZA.md):
*"non testabile a potenza utile fuori campione, e non operabile alla nostra scala"*. **Non falsificato.**

Il calcolo e' solo aritmetica sui numeri pubblicati: nessun prezzo nostro, nessun segnale COT guardato.
MDE (Sharpe) = 2,80/√anni fuori dal campione delle fonti:
- **mensile** (Fan et al. 2020, Sharpe 0,61): **1,16** coi dati liberi (5,8 anni dopo il 2018), 0,97 a pagamento;
- **settimanale** (Kang-Rouwenhorst-Tang 2020, ~0,79 lordo, stima nostra): **0,92** coi dati liberi
  (9,3 anni), 0,82 a pagamento.

Anni necessari: 21-84 (mensile) e 12,6-49 (settimanale). Il caso migliore e' fuori scala di 1,07× e
gia' lordo dei costi. Nel premio di liquidita' di Kang et al. un terzo del rendimento matura **prima**
che il report sia pubblico (giorni 1-4): non e' ottenibile. In piu' il long-short su 20-40 futures non
e' operabile alla nostra scala (su FP Markets solo mais, grano e soft).

**Riapertura:** conto futures con capitale adeguato **e** ~20 anni fuori dal campione delle fonti,
oppure una replica pubblicata dopo il 2018 con lo Sharpe ancora vicino a 0,6.

**Esito della domanda del brainstorming** (*"premi invece di tempismo"*): i premi documentati e alla
portata del retail sono gia' presi (premio azionario, nel PAC) o fuori perimetro (copertura sulle
commodity, VRP sulle opzioni). E' un limite di perimetro, non di metodo. Nessuno slot esterno del Q4
consumato, nessuna famiglia aperta nel ledger.

---

## 2026-10-03 (2) — Oro "notte positiva, giorno negativo" (Blose et al.): **CHIUSO all'intake**, 0 trial

Candidato nato nel brainstorming del 03/10 dalla riga dell'intake del 29/09. Proposto come primo test
di un **premio per il rischio**: era un errore di lettura mio. Il meccanismo della fonte e' *"prezzo
(troppo) alto all'apertura"*, cioe' un'**anomalia di tempismo**, la categoria gia' falsificata piu'
volte nel repo.

**Criterio scritto prima del testo completo** ([nota §4](../magazzino/registro/referti/oro_notturno_blose_2026-10-03.md)),
poi applicato ai risultati di tre ricerche Comet: (a) misura senza asta d'apertura **non soddisfatta**:
tutte le misure della fonte stanno su aperture, chiusure o fixing; (b) ultimo sotto-periodo e (c) costi
netti **non verificabili**, perche' il testo completo e' a pagamento e i costi visibili sono solo
commissioni retail. Il verdetto **non dipende dal paywall**: (a) cade gia' sulla parte visibile.

**Non falsificato** (nessun dato nostro aperto): *non trasferibile al CFD continuo, in calo nella fonte
(2014), in parte artefatto d'esecuzione su altre classi* (QuantPedia su GDX, Alpha Architect su SPY).
Repliche dopo il 2015 su oro spot continuo: **nessuna** trovata. Riapertura: risultato pubblicato su spot
continuo o GC elettronico, a orari fissi, con prezzi eseguibili e al netto dello spread. Nessuno slot
esterno del Q4 consumato.

**Proposta non decisa:** rendimento per ora del giorno sull'oro spot come **misura descrittiva**
(baseline "noioso" per XAT e Gump, nota §5), con Iwatsubo-Watkins-Xu (RIETI 2017) come riferimento di metodo.

**Quello che resta del brainstorming:** la domanda *"premi per il rischio invece di tempismo"* resta
aperta. Il candidato che le risponde davvero e' la **pressione di copertura nei COT** (dati G5 scaricati
oggi): e' il prossimo, e il suo primo passo e' la potenza.

---

## 2026-10-03 — **B2 chiusa a 0 trial** (strada A), feed G9 **non acquistato**, G6 **non disponibile dal socio**

**Decisioni dell'utente (03/10):**
1. **B2 (breakout Kichev) CHIUSA a 0 trial** come *"non testabile a potenza utile nell'universo della
   fonte"*, **non** falsificata. Applica la regola fissata prima del calcolo ([referto di potenza](../magazzino/registro/documenti/B2_KICHEV_POTENZA.md)):
   con X = 5 l'MDE supera il costo a 3x in ogni universo; l'unica configurazione con potenza (X = 2, tutti gli
   strumenti) mette il 47% degli eventi su FX e indici, che Kichev esclude. **Il round 3 di `trend_momentum`
   non si spende e resta alla famiglia**: la famiglia non chiude, A1 e D4 restano in piedi. Nessuno slot
   esterno del Q4 consumato.
2. **Feed G9 (Pinnacle/Norgate) non acquistato per ora.** Il conteggio gratuito del 03/10
   ([referto A1 §8](../magazzino/registro/documenti/TREND_A1_HELDOUT_POWER.md)) dice che renderebbe finanziabile A1 punto 3 solo nello
   scenario **ottimistico**; quello onesto resta fuori scala di ~3x. Il broker FP Markets non ha storia (solo
   operabilita').
3. **G6 (fondamentali point-in-time, sorprese sugli utili): il socio non li ha.** Resta l'opzione a pagamento
   (Sharadar SF1, $39/mese letto il 29/09), non decisa; D3 (PEAD) resta nel bucket D.

**Condizioni di riapertura di B2** (scritte ora): un feed con piu' commodity indipendenti ad alta volatilita'
(G9 — stima a spanne, **non misurata**: con ~33 strumenti nell'universo della fonte X = 2 avrebbe potenza;
va ricalcolata con `analysis/trend/b2_potenza.py` sul feed vero **prima** di spendere il round), oppure il
forward (~270 eventi l'anno: anni). Il round 3 e' **uno solo** e va a B2 *oppure* ad A1 punto 3: la scelta
si rifa' quando una delle due ha potenza.

**Fatto lo stesso giorno, 0 trial:** VIX (CBOE) e COT CFTC scaricati (`data/scarica_serie_libere.py`, righe
G4/G5 del backlog): dati, non test.

---

## 2026-10-02 (approvazione) — Gump: **pre-registrazione APPROVATA**, procedura di ripresa confermata, **`gate_finale: "forward"`** nel ledger

**Decisione dell'utente (02/10), prima di qualunque esito:**
1. La [pre-registrazione di Gump](../magazzino/registro/documenti/FOREXGUMP_LATENCY_PREREGISTRATION.md) passa a **`APPROVATA`** (G1 #4 =
   PASSA con riserve, sistemate). Consuma una pre-registrazione esterna del **2026-Q4**. 1 trial, budget 1 sui
   dati storici: le varianti si validano solo sul forward, con pre-registrazioni nuove (D1).
2. **Procedura di ripresa confermata** (§0bis): se l'esecuzione unica si interrompe dopo l'apertura
   dell'holdout, il referto parziale resta, il difetto si corregge come esecuzione (0 trial), si scrive una voce
   qui **prima** del rilancio e si rilancia **una** volta con `esegui_test.py --ripresa AAAA-MM-GG`.
3. **`gate_finale: "forward"`**: con D1 il campione intero e' l'holdout, quindi l'esito positivo massimo e'
   un LEAD **con holdout gia' aperto**. `core/trial_ledger.py` lo segnalava come errore; ora lo accetta solo
   se la famiglia dichiara il campo **prima** dell'esito (ammesso solo `forward`). Senza il campo resta errore.

**Perche':** la regola del ledger difendeva da un LEAD che ha gia' bruciato il suo ultimo gate; qui il gate
finale esiste ed e' il forward. Dichiararlo prima toglie la tentazione di lasciare `holdout_aperto` vuoto per
far tornare il controllo.

---

## 2026-10-02 (notte, 2) — Tre canali del socio **CHIUSI all'intake**, 0 trial

**Decisione dell'utente (02/10):** chiusi senza replay **"Ben, Gold Trader"**, **"THE GOLD SNIPER"** e
**"ROYAL TRADING EMPIRE"**. Nessuno si avvicina a XAT o a Gump. Bastano tre numeri letti dal solo testo,
nessun esito sui prezzi:

| Canale | Id mancanti | Stop ammessi | Soldi e conti | Nota |
|---|---|---|---|---|
| Ben, Gold Trader | 3% | 104 su 1.943 | "Invest $200, get $4,000", raccolta di capitale, "recupero fondi" | [intake](../magazzino/registro/referti/ben_gold_trader_intake_2026-10-02.md) |
| THE GOLD SNIPER | 28,7% | **0 su 78** | chiede **i dati dei conti** | [intake](../magazzino/registro/referti/gold_sniper_intake_2026-10-02.md) |
| ROYAL TRADING EMPIRE | **34,6%** | 5 su 456 (44 senza esito) | "No Loss / No Risk / Recover your all loses" | [intake](../magazzino/registro/referti/royal_trading_empire_intake_2026-10-02.md) |

**Conseguenze:** `gold_5tp` (THE GOLD SNIPER, quasi certamente) resta **disattivato per sempre** nel copier.
Lo screening dei tre numeri si applica a ogni canale nuovo prima di qualunque lavoro.
Si riapre solo con un registro **live** non selezionato e un razionale.

**Obiettivo dichiarato dall'utente:** trovare una fonte che dia **piu' certezze di XAT**. La ricerca
continua.

---

## 2026-10-02 (notte) — XAT **IN REVISIONE**; il forward e' la misura

**Decisione dell'utente (02/10):** lo stato del mentore XAT passa da `CONFERMATO` a **`IN REVISIONE`**
(frontmatter di [MENTOR_SIGNALS_OOS](../magazzino/registro/documenti/MENTOR_SIGNALS_OOS_PREREGISTRATION.md) e ledger). Lo storico e'
selezionato dalle cancellazioni del canale (voce precedente). **Si rimisura sul forward del copier** da
lunedi' 05/10: il journal registra i segnali prima che spariscano.

**Conseguenze:**
1. **Nessuna misura dall'export** di XAT fa piu' da riferimento: capture ratio, monitor SPRT/CUSUM, soglie
   di ritiro e la variante del socio si calcolano sui segnali del **journal** del forward.
2. **La variante del socio non richiede una seconda demo.** Si puo' rigiocare sui segnali registrati dal
   forward, appaiata all'esecuzione reale, con la sua pre-registrazione scritta **prima** di guardare gli
   esiti. La potenza decide quando: con circa 2,7 segnali al giorno servono settimane, non giorni.
3. Il tasso di cancellazione si misura confrontando il journal con un export fatto **dopo** il periodo.
   Basta l'orario, gia' registrato. L'id dei messaggi lo renderebbe esatto, ma non e' indispensabile.

---

## 2026-10-02 (sera) — XAT **cancella i segnali andati male**; variante del socio **sospesa prima del calcolo**, 0 trial spesi

**Fatto** ([xat_cancellazioni_2026-10-02.md](../magazzino/registro/referti/xat_cancellazioni_2026-10-02.md)). Sui 31
segnali XAT registrati dal vivo (conto del socio 21-29/09, nostro journal 02-08/06), **6 non sono
nell'export** del 02/10, e 5 di questi sono **stop pieni**. Al loro posto ci sono buchi negli id dei
messaggi. Il confronto fra export successivi (tasso 0,2%) non poteva vederli. Il +0,1265 a TP1 su 629
trade si azzera se i segnali cancellati sono l'11% del totale; la stima dal vivo e' **19% (9-36%)**.
**Il segno dell'edge storico di XAT non e' piu' determinato.**
Controprova con l'export del 18/09: nessun segnale sparito fra 18/09 e 02/10, buchi negli id identici. I
segnali spariscono **prima** di qualunque export, e il cancellato del 03/06 perde anche sui livelli del mentore.

**Conseguenze applicate:**
1. La **variante del socio** (bracket fisso 1:1 e 1:2 a 200 pip) **non si e' testata** sullo storico: su un
   campione selezionato sull'esito il numero non sarebbe leggibile. Nessun esito calcolato, **ledger
   invariato**. L'approvazione dell'utente del 02/10 resta valida per quando ci saranno dati non selezionati.
2. **La misura storica del gate (b)** su cui tarare i monitor (voce precedente, punto 3) **non si fa** sullo
   storico, per lo stesso motivo.
3. Avvertenza nel frontmatter di [MENTOR_SIGNALS_OOS](../magazzino/registro/documenti/MENTOR_SIGNALS_OOS_PREREGISTRATION.md) e
   [COPIER_EXECUTION](../magazzino/registro/documenti/COPIER_EXECUTION_PREREGISTRATION.md). **Lo stato non e' cambiato.**

**Non cambia:** la demo da lunedi' 05/10. Diventa l'unica misura non selezionata, perche' il copier esegue
prima che il canale cancelli.

**Aperto (Matteo):** stato di XAT (`CONFERMATO` → `in revisione`?); registrare l'id Telegram dei messaggi
ricevuti prima dell'avvio di domenica; variante del socio in forward parallelo o rimandata.

---

## 2026-10-02 — Demo XAT: **parte lunedi' 05/10 su PC2**, conteggio N = 60 da li'; Gump: **D1 decisa, D3 non misurabile**

**Decisioni dell'utente (02/10):**
1. **Il conteggio N = 60** di [COPIER_EXECUTION_PREREGISTRATION](../magazzino/registro/documenti/COPIER_EXECUTION_PREREGISTRATION.md)
   **parte dal primo segnale XAT eseguito dal nostro copier col gate (b)**, da lunedi' 05/10 (avvio del
   copier domenica 04/10). I **22 trade del socio** (21-29/09) restano **dati descrittivi**, fuori dal
   conteggio. Chiude l'"Aperto" della voce del 30/09 (sera).
   - **Finestra di misura** (buco Quant Guild 41, LIFECYCLE §8bis): dal primo segnale eseguito fino al
     60esimo (~2 settimane al ritmo di ~2,7 segnali al giorno), dichiarata **prima** del primo trade.
   - **Host**: secondo PC acceso 24 ore su 24. Necessario, non comodo: da giugno il **27%** dei segnali XAT
     arriva fra le 00 e le 06 UTC, e spegnere di notte toglierebbe sempre la stessa sessione (campione
     selezionato).
   - **Conto**: `.env` ripulito dai demo vecchi, resta 7396683 per lo scarico di tick e barre. Il conto su
     cui gira il copier si registra nel §8 della pre-registrazione **all'avvio**, prima del primo trade.
2. **`gold_5tp` disattivato** in `signal_copier/config.yaml`: il §2 prevede solo XAT; attivo, i suoi segnali
   entrerebbero nel conteggio o chiuderebbero trade XAT col flip.
3. **Monitor**: per la demo bastano le soglie degli Stadi 1-2 gia' fissate (§4). I monitor a parametri fissi
   del §8bis (SPRT, CUSUM) diventano obbligatori **prima del capitale**, tarati sulla misura storica del
   gate (b) (0 trial, ancora da fare).
4. **Gump**: **D1 decisa** — valutazione unica, holdout = 100% del campione, TRAIN vuoto, 0 round, esito
   massimo LEAD. **D3 non misurabile**: non esiste un export piu' vecchio, quindi cancellazioni e modifiche
   del passato non si possono verificare; resta un bias dichiarato, con direzione verso l'alto. **D2**: lo
   slot esterno si attribuisce alla data d'approvazione, ormai nel **Q4**.

---

## 2026-09-30 (sera) — Mentore XAT: **gate anti-ritardo riattivato alla riconciliazione**, la raccolta live passa a noi

**Nome.** Da qui il canale XAU/USD ANALYSIS TEAM (il mentore XAU) si chiama **XAT**.

**Stato trovato.** L'export MT5 del conto demo del socio (22 segnali, 21-29/09) e' analizzato in
[analysis_team_live_2026-09-30.md](../magazzino/registro/referti/analysis_team_live_2026-09-30.md). Il fatto che cambia
una decisione: **il gate C5 del 18/09 non agiva su XAT**, perche' il canale entra sul "NOW" e quel
percorso lo spegneva. Gli esiti (n = 22) non decidono niente.

**Decisione 1 — gate (b)** (utente, 30/09). Si entra sul NOW come prima. Al messaggio coi livelli, se il
prezzo e' oltre **20 pip sfavorevoli** dall'entrata postata, le gambe si chiudono a mercato. Stessa
regola e stessa soglia del 18/09, spostata sul percorso giusto: correzione d'esecuzione, **0 trial**.
Implementata (`planner.late_gate` + `Executor.on_reconcile`, [mappa](mappa/_modifiche.md)).
⚠️ La (b) **non e' l'esecuzione misurata da C5**, che entrava ai livelli: il suo E[R] storico non esiste
ancora.

**Decisione 2 — la raccolta su XAT la facciamo noi** (utente, 30/09), su un VPS o su un secondo PC
sempre acceso. Il 01/10 l'utente fornisce l'export Telegram aggiornato di XAT.

**Aperto.** Da quando parte il conteggio N = 60 di
[COPIER_EXECUTION_PREREGISTRATION](../magazzino/registro/documenti/COPIER_EXECUTION_PREREGISTRATION.md). Proposta di Claude: dal
primo segnale eseguito dal nostro copier col gate (b), con i 22 del socio come descrittivi
pre-correzione. La variante del socio (bracket fisso 1:1 e 1:2 a 200 pip, ignorando i livelli) e' in
valutazione e non e' adottata.

---

## 2026-09-30 — Bucket B deciso: **round 3 del trend a B2**, **B5 nel bucket D**, **B6 chiusa**; buchi Quant Guild di **priorita' 1 approvati**

**Contesto.** L'utente (29/09) non vuole parcheggiare le voci B: si spendono gli ultimi trial disponibili
per poterle riaprire o chiudere ufficialmente. Il quant-gatekeeper (parere di contabilita' del 29/09, 0
trial) ha stabilito quali trial esistono davvero: B2 = 1, B5 = 0, B6 = 0 sull'universo gia' testato
(dettaglio nel [backlog](BACKLOG_RICERCA.md), sezione B).

**Decisioni dell'utente (30/09):**
1. **Il round 3 di `trend_momentum` va a B2** (breakout Kichev). A1 punto 3 rinuncia a quel round.
   Conseguenza accettata: se B2 fallisce la famiglia chiude per budget, e con lei **A1 (LEAD → CLOSED)** e
   **D4**; A1 resterebbe riapribile solo via §7 (feed nuovo, riga G9). Prima del round: **passo di potenza
   a 0 trial**, poi pre-registrazione (slot esterno del Q4) e G1.
2. **B5 (low volume node) → bucket D** come *"non falsificabile coi nostri dati"*, **non** falsificata.
   Condizioni di riapertura confermate: volume vero intraday da borsa (fonte dati nuova, §7) o risultato
   pubblicato con campione. Oggi bloccata.
3. **B6 (trend line inclinate) CHIUSA**, 0 trial spesi. La via §7 sulla classe commodities non si prende.
   Si riapre solo con evidenza esterna nuova ai sensi del §7.
4. **Quant Guild: si implementano i buchi di priorita' 1**, poi gli altri in ordine di priorita'
   ([SINTESI](../magazzino/fonti/sorgenti/insight_da_yt/_triage/quantguild/SINTESI.md) §8). Cambia la
   decisione del 17/09 ("nessuno approvato").

**Non cambia:** nessuna approvazione di pre-registrazione nel Q3 (nessuna bozza pronta): il terzo slot del
Q3 decade inutilizzato.

---

## 2026-09-28 — **Forex Gump in quarantena**, live demo come raccolta dati, **BE silenzioso del copier corretto**

**Stato trovato (dati del socio, 21-28/09).** Il socio fa girare **in demo**, da una settimana, due
fonti: **XAU Analysis Team** (log del copier, 20 segnali eseguiti; secondo l'utente probabilmente una
vecchia versione del nostro `signal_copier`, perche' formato e magic non combaciano col repo) e
**Forex Gump GOLD VIP** ("Gump", fonte nuova). I 4 trade MT5 di Gump confrontati col suo export
Telegram: la copia entra in media **0,79R peggio del prezzo postato** (il mentore scrive "ho venduto
a X" dopo essere entrato). Il backtest della webapp del socio (1.969 segnali) **non e' un risultato**:
codice non visto, fill probabilmente al prezzo postato.

**Decisione 1 — la live demo continua come raccolta dati.** Entrambe le fonti restano in demo per
raccogliere i numeri che mancano (fill reali, spread del broker, latenza). Nessun verdetto dalla
settimana osservata: 4 segnali Gump e nessun esito per l'Analysis Team (il log non contiene chiusure).
Il conto FTMO del socio e' lavoro suo, fuori da questo repo (utente, 28/09).

**Decisione 2 — Gump entra in `quarantena` con una pre-registrazione.** La proposta del socio:
misurare le entrate in ritardo sui **dati storici**, come fatto per il mentore XAU (C5), invece di
aspettarle dal live. Bozza in [FOREXGUMP_LATENCY_PREREGISTRATION.md](../magazzino/registro/documenti/FOREXGUMP_LATENCY_PREREGISTRATION.md);
passo successivo approvato dall'utente: **revisione G1 del gatekeeper**. Preparazione gia' fatta,
senza alcun esito: parser (1.899 bracket), prezzi Dukascopy M1 BID/ASK 2020-09 → 2026-09, e il
**fuso**: l'export etichetta tutto `UTC+01:00` ma e' **ora italiana con l'ora legale** (entrate
postate nel range dei 5 minuti precedenti: 98,9% con Europe/Rome, sotto il 23% con ogni altro
offset). Credere all'etichetta avrebbe spostato di un'ora ogni segnale estivo.

**Decisione 3 — trade2sync: la prova non e' mai partita** (utente, 28/09). Al suo posto il copier ha
girato sul PC del socio. La voce del 15/09 resta come storia; il piano B non e' piu' in prova.

**Correzione (0 trial) — il BE rifiutato non passa piu' in silenzio.** Il log del socio del 24/09
mostra un BE rifiutato 78 volte in 25 minuti (`10016`, prezzo gia' oltre l'entrata). Il nostro
`executor` aveva lo stesso difetto in forma peggiore: registrava il rifiuto come "gamba gia' chiusa"
e marcava il piano protetto, lasciando la gamba sullo SL pieno. Ora: livello gia' oltrepassato →
**chiusura a mercato** (e' l'uscita che lo stop avrebbe prodotto); altro errore → si riprova al poll
successivo, fino a 5 volte, poi allarme. 4 test di regressione, verificati **rossi sul codice
vecchio**; suite 170 passati, 2 saltati. Correzione di esecuzione, non scelta dopo l'esito
([[feedback_correggere_non_e_cercare]]).

---

## 2026-09-21 (3) — **B3 chiusa a 0 trial.** La condizione di struttura non è trasferibile, e il motivo è aritmetico

**Cosa è stato fatto.** Prossimo punto operativo del backlog dopo lo stop di A1: **B3**, l'unica
voce aperta che non costa budget (B2 spenderebbe l'ultimo round del ramo trend, B5 e B6 una
pre-registrazione esterna, e ne resta una sola nel trimestre). Protocollo — soglie, celle,
direzione attesa e significato di un mancato rifiuto — scritto **prima** di misurare:
[docs/B3_EXTENSION_STRUCTURE_PROTOCOL.md](../magazzino/registro/documenti/B3_EXTENSION_STRUCTURE_PROTOCOL.md).
Motore: [analysis/extension/structure.py](../magazzino/registro/codice/extension/structure.py). **Costo: 0 trial.**

**L'oggetto.** Non *"l'estensione estrema si inverte"* — lo dicono in cinque ed è infalsificabile
così. Ma **quale** estensione: Marius (C3.4) e Kyle (C3.5), indipendenti e su mercati diversi,
convergono su *"poche candele grandi con volume in espansione"*, scartando le **"formiche"**
(tante candeline) e il volume calante.

### Esito: H1 NO, H2 non valutabile

1.733 eventi a `E ≥ 3 ATR` su 27 strumenti, baseline random matched su strumento, direzione, anno
**e orizzonte** (durata identica per costruzione: il confonditore trovato su A1 non si presenta).

| | n | differenza vs random | BCa95 | MDE |
|---|---|---|---|---|
| tutti gli eventi, h=2 (primario) | 1.733 | **+0,011** | [−0,061; +0,090] | **0,106** |
| **cella attesa** range+ / vol+ | 517 | **+0,007** | [−0,145; +0,168] | 0,221 |
| range+ / vol− | 126 | +0,011 | [−0,218; +0,224] | 0,323 |

Nessun orizzonte (1, 2, 3, 5) si distingue dal random. Le due celle misurabili danno **lo stesso
numero**: la gamba volume non separa niente. Robustezza sulla soglia: `E≥2,0` +0,041 → `E≥4,0`
+0,001, **monotona verso zero al crescere dell'estensione** — il contrario di quanto prevede
l'ipotesi.

### Il risultato vero: le celle non esistono, e non per mancanza di campione

| L | n | range **+** | range **−** |
|---|---|---|---|
| 2 | 236 | **97,0%** | 1,3% |
| 3 | 450 | **93,6%** | 1,3% |
| 5 | 513 | 59,5% | 9,9% |

**È aritmetica.** Un'estensione di 3 ATR in 2 barre impone barre da ≥1,5 ATR; il range è almeno
quanto il movimento, quindi il range **è già in espansione per costruzione**. Normalizzando la
soglia sulla volatilità, *"estensione estrema"* e *"candele grandi"* diventano **la stessa cosa**,
e le "formiche" scendono all'1,3% degli eventi.

> La distinzione delle fonti vive di soglie in **percentuale** applicate a strumenti con
> volatilità molto diversa: lì un +200% può arrivare in venti candeline. **Non è che non riusciamo
> a misurarla: su un universo normalizzato non è una distinzione.**

### Il gate sul volume esclude proprio gli strumenti che servivano

Dichiarato prima (zeri <5%, `corr(volume, |rendimento|)` ≥0,15, mediana ≥10): **17 strumenti su 27
passano**. Non passano COCOA, COTTON, SUGAR, SOYBEAN (corr da −0,03 a −0,00), BTCUSD (0,02),
ETHUSD (0,05), NATGAS (**20,6% di barre a volume zero**), BRENT, COPPER, UKGILT. Sono **agri,
bond, crypto, energy, metal**: l'estremo ad alta volatilità, dove il fenomeno dovrebbe esserci.
La gamba volume resta testabile solo su un sottoinsieme dominato dall'FX. ⚠️ È la seconda volta in
due giorni che il vincolo mordente è la **composizione dell'universo**, non il metodo.

### Breadth: moneta, e il segno più forte è quello sbagliato

**4 gruppi su 8** vanno nella direzione attesa. Il valore più grande è **crypto +0,248**, cioè
**continuazione** — l'opposto della predizione, sullo strumento dove il fenomeno dovrebbe essere
più forte. Coerente con la misura indipendente di B1 (17/09): crypto **continua**, non ritorna.

### Formulazione del verdetto

Come imponeva §6 del protocollo: le fonti **non sono falsificate sul loro universo**. Operano
small/mid cap USA con float ristretto, squeeze, halt e locate — meccanismi che su CFD e FX non
esistono. Il test dice che la condizione **non è trasferibile**, per una ragione **strutturale**
(normalizzazione) e non statistica.

**Riaprirebbe la casella**: un universo dove volatilità e dimensione della candela si separano
davvero (azionario con normalizzazione su market cap = bucket D2, bloccato per dati) e **volume
vero**, non tick volume di CFD. ⚠️ **Non** è condizione di riapertura inseguire il +0,248 della
crypto: segno opposto all'ipotesi, non pre-registrato, un gruppo su otto visto **dopo** la tabella.

**Contabilità invariata**: 0 trial, round trend 2 di 3, pre-registrazioni esterne 2 di 2-3.
Restano aperte **B2, B5, B6** — tutte e tre costano budget, quindi sono decisioni dell'utente.

---

## 2026-09-21 (2) — **A1 punto 2: il test held-out non è finanziabile con i dati che esistono.** Fuori scala da 2,1× a 19,6×

**Cosa è stato fatto.** Secondo dei tre passi concordati, eseguito perché il punto 1 era passato.
Calcolo di **potenza** + **inventario degli strumenti disponibili**, entrambi *prima* di aprire
qualunque pre-registrazione. Referto: [docs/TREND_A1_HELDOUT_POWER.md](../magazzino/registro/documenti/TREND_A1_HELDOUT_POWER.md).
Motori: [power_two_groups.py](../magazzino/registro/codice/trend/power_two_groups.py) e
[heldout_pool.py](../magazzino/registro/codice/trend/heldout_pool.py). **Costo: 0 trial.**

**Esito: la condizione NON è rispettata.** Il punto 3 non si apre.

### Quanti strumenti servono

Unità di inferenza = lo **strumento**, non il trade: è lo strumento che si tiene fuori, e i trade
dentro uno strumento condividono la serie. Misurato: ICC 0,011–0,022 con cluster da 43 trade →
design effect **1,5–1,9**, cioè i 1.169 trade raccolti valgono **791** trade indipendenti.
Contarli per trade darebbe 246/588 per braccio: comodo e sbagliato.

| effetto ipotizzato | durata appaiata | durata fissa 20g |
|---|---|---|
| osservato +0,61 / +0,65 R (ottimistico) | **7,3** | **16,7** |
| **dimezzato** (winner's curse) | **29,3** | **66,8** |

### Quanti ce ne sono davvero

Dukascopy espone 1.380 strumenti, quasi tutti azioni. Fuori dall'azionario restano **liberi**:
58 cross FX, 20 indici, 19 crypto, 1 agricolo, 1 energia. Bond, FX major e metalli **esauriti**.
Disponibilità **verificata scaricando** (18 su 19; XMRUSD non ha dati).

Ma i ticker non sono informazione. Con ρ **misurato** sui rendimenti D1:

| insieme | ρ medio | liberi | **valgono** |
|---|---|---|---|
| **crypto** | **+0,698** | 19 | **1,40** |
| indici | **+0,791** | 20 | 1,25 |
| cross FX | +0,050 | 58 | 15,07 |

E la volatilità dice dove finiscono: **nessun cross FX raggiunge il 20%** (il massimo è USDZAR a
13,0%); DAX 17,8%, N225 19,7%, DJIND 16,5% stanno **sotto** la soglia. Capacità effettiva del
braccio ad **alta volatilità: 3,4 strumenti** nuovi indipendenti (crypto 1,40 + agri 1,00 +
energia 1,00), contro 16,3 del braccio basso — e la stima è **generosa**, perché somma categorie
diverse come se fossero indipendenti.

| scenario | servono | ALTA ha | esito |
|---|---|---|---|
| appaiata, effetto osservato | 7,3 | 3,4 | **fuori scala 2,1×** |
| fissa 20g, effetto osservato | 16,7 | 3,4 | 4,9× |
| appaiata, effetto dimezzato | 29,3 | 3,4 | 8,6× |
| fissa 20g, effetto dimezzato | 66,8 | 3,4 | **19,6×** |

### Perché non è un problema di dati, ma di struttura del mercato

**L'estremo alto della volatilità è una sola classe di attivi.** Le 19 crypto libere si muovono
insieme e portano 1,4 strumenti di informazione. Un confronto a due bracci costruito su quel pool
non misurerebbe *"alta contro bassa volatilità"*: misurerebbe **"crypto contro cross FX"** — una
differenza di classe di attivi, e per giunta sulla classe che è **l'unica positiva nel campione di
scoperta**. Sarebbe circolare **per costruzione**.

**Le tre vie d'uscita che sembrano disponibili e non lo sono**: (a) abbassare la soglia fa entrare
strumenti meno volatili → **riduce Δ** e alza il fabbisogno; (b) una regressione continua è più
efficiente di uno split ma resta dominata dai ~3 punti indipendenti sopra il 20%; (c) allungare la
finestra all'indietro non aiuta, la crypto non esiste prima del 2017.

### Decisione

**Il punto 3 non si apre**, e il terzo round del ramo trend **non si spende**. Condizioni di
riapertura scritte ora (§7 del referto): una fonte dati con **più classi ad alta volatilità** e
storia lunga; un effetto più grande misurato da un disegno diverso; oppure il **forward**, che non
consuma holdout — ma a **4,8 trade per strumento-anno** arrivare a ~30 strumenti indipendenti per
braccio è questione di anni.

⚠️ **Non** è condizione di riapertura scegliere la crypto perché è l'unica casella positiva: dopo
aver visto la tabella, è eleggere un vincitore dalla mappa.

**Contabilità invariata**: 0 trial, round trend **2 di 3**, pre-registrazioni esterne 2 di 2-3.
Sottoprodotto riutilizzabile: 18 serie D1 nuove in
`analysis/trading-bot-eval/data/dukascopy_d1/_pool_candidati/`.

---

## 2026-09-21 — **A1, diagnostico di durata**: il gradiente regge, ma a parità di tempo in mercato la regola **perde dal random**

**Cosa è stato fatto.** Primo dei tre passi concordati sul playground (A1). Protocollo e soglie
scritti **prima** di eseguire: [docs/TREND_DURATION_DIAGNOSTIC.md](../magazzino/registro/documenti/TREND_DURATION_DIAGNOSTIC.md).
Motore: [analysis/trend/duration_diagnostic.py](../magazzino/registro/codice/trend/duration_diagnostic.py).
**Costo: 0 trial** — verifica dell'integrità di un confronto già fatto, non una regola nuova.

**Da dove nasce.** Il 19/09 `check_matching` (primitiva nuova, debito E1) ha mostrato che i due
bracci del confronto **non stanno in mercato per lo stesso tempo**: holding mediano **7 giorni
contro 2**. Il controllo C1 di `q2_checks.py`, quello che doveva neutralizzare il canale
meccanico, era costruito proprio su quella differenza.

### Esito 1 — il gradiente SOPRAVVIVE, ed è più netto di prima

| | rho(vol, differenza) | rho(vol, E[R] del random) |
|---|---|---|
| **come oggi** (durata non appaiata) | +0,786 p=0,0135 | **+0,619** p=0,062 |
| **durata appaiata** al trade reale | **+0,929** p=0,0009 | **+0,048** p=0,46 |
| **durata fissa** 20g (E3, già pre-registrata) | **+0,881** p=0,0041 | +0,429 p=0,15 |

Il braccio random mostrava da solo un gradiente di **+0,619**: era la spiegazione meccanica da
battere. A durata controllata **crolla a +0,048**. Il gradiente non è la normalizzazione in unità
di ATR e non è il tempo in mercato. Due controlli indipendenti, stesso segno.

### Esito 2 — ma il livello si ribalta, ed è la cosa più importante

| confronto | reale | random | divario | BCa95 |
|---|---|---|---|---|
| come oggi | +0,037 | +0,118 | −0,081 | [−0,215 ; **+0,071**] — contiene lo zero |
| **durata appaiata** | +0,037 | +0,275 | **−0,238** | [−0,363 ; −0,098] |
| **durata fissa 20g** | +0,135 | +0,587 | **−0,451** | [−0,661 ; −0,219] |

A parità di tempo in mercato, **un'entrata casuale dello stesso lato e dello stesso anno batte il
breakout Donchian**: in aggregato, con CI che escludono lo zero, e con differenza positiva su
**1 gruppo su 8** a durata fissa (solo crypto). Il vantaggio che la regola sembrava avere era
**tempo in mercato**, non scelta del momento: il trail teneva le posizioni aperte quasi il doppio
del controllo, e in un mercato con deriva il tempo paga. Tolto quello, dell'entrata resta un costo.

⚠️ Non è "assenza di prova": è una misura positiva con segno sfavorevole.

### Il dettaglio che cambia la lettura del primario

`rho(holding, E[R])` sui gruppi = **+0,976** (p=0,0001), più forte del primario `rho(vol, E[R])`
= +0,857. Al netto della durata, la parziale `vol → E[R]` scende a **+0,525** (p=0,12, non
rilevato). ⚠️ Ma volatilità e durata sono **collineari** (+0,810): con n=8 **non sono separabili**,
quindi questa riga da sola non decide — è per questo che il protocollo aveva dichiarato *prima* il
confronto controllato come test decisivo, e non la parziale.

### Limiti dichiarati

1. **La durata appaiata condiziona su un esito**: `rho(hold, E1)` sui singoli trade = **+0,836**,
   quindi il controllo riceve un orizzonte più lungo proprio quando il reale ha funzionato. Per
   questo esiste D3b a **durata fissa decisa prima**, che non è esposta all'obiezione e dà lo
   stesso segno, più forte.
2. **n = 8 resta n = 8**: partenze scaglionate (bond dal 2016-17), **nessun holdout sigillato** —
   lacuna dichiarata nella pre-registrazione originale, non scoperta dopo.
3. Il lato è **ereditato** dal trade reale: il confronto misura *quando* entrare, non *se* essere
   long o short. Resta valido il controllo C2: solo **3/8** gruppi positivi su entrambi i lati.

### Conseguenza per la decisione (punto 3, che è dell'utente)

A1 non si chiude qui, ma **cambia oggetto**: non più *"più volatile = più edge"* bensì *"più
volatile = l'entrata danneggia meno"*. Una pre-registrazione su strumenti held-out dovrebbe
misurare la **differenza contro random a durata controllata** (è il grezzo che conteneva il canale
meccanico) e dichiarare come ipotesi un **divario negativo che si attenua**, non un edge positivo.
⚠️ Inseguire l'unica casella positiva (crypto) dopo aver visto questa tabella sarebbe **eleggere un
vincitore dalla mappa**, e costerebbe il terzo e ultimo round del ramo trend.

**Contabilità invariata**: 0 trial spesi, round trend fermo a 2 di 3, pre-registrazioni esterne
ferme a 2 di 2-3 nel trimestre.

---

## 2026-09-19 — **Debito di protocollo ESTINTO** (E1-E6). Le regole erano prosa; ora sono codice che blocca

**Decisione.** Chiuse tutte e sei le voci del bucket E di
[docs/BACKLOG_RICERCA.md](BACKLOG_RICERCA.md). Non e' ricerca e non consuma trial: e' la
differenza fra avere un protocollo e **avere un protocollo che si applica da solo**.

**Il problema, detto una volta sola.** Ogni voce del guardiano nasce da un errore realmente
accaduto qui — e **ogni errore e' accaduto dopo che la voce era stata scritta**. Una regola che
funziona solo se qualcuno si ricorda di applicarla non e' una regola: e' un auspicio. Le sei voci
avevano tutte la stessa forma, non sei forme diverse.

### Cosa esiste adesso

| debito | cosa e' stato costruito | cosa impedisce |
|---|---|---|
| **E6** | [`QUANT_REVIEW_PROTOCOL.md` **Step 3bis**](../motore/metodo/QUANT_REVIEW_PROTOCOL.md), gate **bloccante prima delle metriche** + Checklist 3.0 del guardiano + `LIFECYCLE §6a.1` + red flag del reviewer | un verdetto su **fill non ottenibili** |
| **E1** | [`core/random_baseline.py`](../motore/core/random_baseline.py) (`BarSampler`, `PoolSampler`, `check_matching`, `gap_ci`) | baseline riscritto a mano, matching mai verificato, CI i.i.d. su controlli non indipendenti |
| **E3** | [`core/data_checks.py`](../motore/core/data_checks.py) | monotonia, duplicati, barre/anno, partenze scaglionate, **file corto accanto a quello lungo**, % di fill fantasma, gap oltre lo stop |
| **E2** | [`core/trial_ledger.py`](../motore/core/trial_ledger.py) + [`docs/trial_ledger.json`](trial_ledger.json) | contatore trial tenuto a memoria, budget sforati in silenzio |
| **E4** | campo `provenienza_ipotesi` nel registro + `LIFECYCLE §8` + `PROTOCOL` Step 2 | contaminazione da knowledge cutoff scritta **in un posto solo** |
| **E5** | `core/resolve_trade.py` (gia' fatto il 17/09) | 5 convenzioni d'uscita implicite in 4 copie |

### La prova che la primitiva non e' una primitiva in piu'

E' la stessa pretesa di E5: **equivalenza bit-identica** con le implementazioni storiche, o non
serve a niente. `core/tests/test_random_baseline.py` ricopia il campionamento di `analysis/nxt/stops.py`,
`analysis/nxt/excursion.py`, `analysis/trend/backtest.py` e `analysis/level_research/engine.py`
e verifica che escano **gli stessi identici indici**. `analysis/trend/backtest.py` e' stato migrato:
**output identico riga per riga**, tranne il nuovo blocco di verifica.

`core/tests/test_data_checks.py` non testa funzioni: **riproduce gli incidenti**. Il `cumsum`
invertito del 14/08, `XAU_spot_M5.csv` accanto a `_ext.csv`, il **46,1%** di fill fantasma del FADE,
il **12,7%** di gap oltre lo stop, i bond dal 2016 accanto a FX dal 2012 — piu' un test che verifica
che su dati puliti **non gridi**, perche' un guardiano che segnala sempre smette di essere letto.

### Quattro cose che i controlli hanno trovato appena accesi

Nessuna era nota. E' il motivo per cui il debito andava pagato adesso e non "quando serve".

1. **Il playground (A1) confronta reale e random a durate diverse**: holding mediano **7 giorni
   contro 2** (−71%). Il divario *reale vs random* e' quindi **in parte un confronto fra durate**.
   Coerente con la regola (un'entrata casuale con trailing SMA10 viene troncata subito), ma **va
   dichiarato nella pre-registrazione**: e' una riserva sul lead vivo, non una sua refutazione.
   Tutti gli altri assi — asset, lato, anno, numerosita' — risultano matchati.
2. **La "stessa durata di holding" della checklist non e' matchabile.** Con le stesse regole
   d'uscita la durata e' un **esito**, non un input. Si matcha la **regola**, si **verifica** la
   durata, e se diverge si dichiara. La riga della tabella del guardiano e' stata corretta.
3. **Il CI i.i.d. sui controlli random e' il 28% piu' stretto** di quello a cluster sull'evento,
   misurato sui dati sintetici del test. Gli `m` controlli di uno stesso evento condividono strato,
   lato e rischio: un CI che li tratta da indipendenti e' **finto**.
4. **Tre famiglie hanno il contatore trial non ricostruibile** (`opening_range`, `trend_momentum`,
   `london_breakout`) e **due la provenienza dell'ipotesi non dichiarata** (`meanrev_vol`,
   `london_breakout`). Nel registro valgono `null`, non un numero plausibile: per il DSR di quelle
   famiglie si applica Bailey-LdP (100 × N_params) **e lo si dichiara**.

### La regola di futilita' e' diventata un numero

`python -m core.trial_ledger --futilita 250`. Su 250 osservazioni servono Sharpe **1,65** con 1
trial, **3,12** con 8, **4,64** con i **384** della ricerca livelli — cioe' arrivati a v3 nessun
risultato raggiungibile avrebbe potuto essere significativo, e il libro andava chiuso a v2. E' un
**pavimento gaussiano**: con skew negativo o code grasse la soglia sale.

### Cosa NON e' stato fatto, e perche'

I motori storici (`analysis/nxt/*`, `analysis/level_research/*`, `analysis/round_grid/*`) **non**
sono stati migrati alla primitiva. Sono il **registro** di verdetti gia' emessi: riscriverli non
cambia un numero e introdurrebbe rischio su risultati che non si possono piu' verificare contro
nulla. La primitiva e' obbligatoria per i test **nuovi**, ed e' il guardiano a farla rispettare.

**Costo: 0 trial.** Nessuna ipotesi aperta, nessuna chiusa, nessun budget toccato. Budget FADE
fermo a 2 di 3, pre-registrazioni esterne ferme a 2 di 2-3 nel trimestre.

---

## 2026-09-18 (5) — **A5: audit dei verdetti early-stage.** Nessuno era sbagliato; due dicevano **meno** di quello che gli abbiamo fatto dire

Protocollo scritto e committato **prima** di aprire i motori
([EARLY_STAGE_AUDIT_PROTOCOL.md](../magazzino/registro/documenti/EARLY_STAGE_AUDIT_PROTOCOL.md)), referto completo in
[EARLY_STAGE_AUDIT_REPORT.md](../magazzino/registro/documenti/EARLY_STAGE_AUDIT_REPORT.md). **0 trial spesi.**

### L'asimmetria da cui e' partito

Sono quasi tutti **NO-GO**, e questo ribalta quale difetto e' pericoloso. Un difetto che **gonfia**
(look-ahead, fill fantasma) rende il NO-GO piu' difficile: se non passa nonostante il regalo, il
verdetto regge a maggior ragione. Il difetto pericoloso e' quello che **deprime** il risultato o che
**toglie potenza** — ed e' invisibile, perche' un numero peggiore sembra prudenza. Un NO-GO falso
non si autocorregge mai: la strategia non esiste piu' e non genera dati che lo contraddicano.

### Il risultato

**Nessun verdetto era sbagliato. Il difetto sistematico sta nel passaggio dal test al verdetto.**
Le review tecniche sono oneste — scrivono *"non distinguibile dal caso"*, *"INSUFFICIENT DATA"*. In
DECISIONS e in memoria diventano *"NO-GO pulito"*, *"null"*, *"l'edge non esiste"*. **Su quelle
formulazioni compresse abbiamo poi costruito il bilancio del pivot.**

| famiglia | esito | cosa cambia |
|---|---|---|
| **Livelli** (384 trial) | ✅ CONFERMATO, **piu' solido** del dichiarato | niente; CI larghi **meno di 1 punto** su base 30% |
| **NXT continuazione** | ✅ CONFERMATO, **numero sbagliato** | E[R] vero **−0,118**, non −0,444 |
| **ORB** | 🟡 MISTO | SPX500 refutato · **NAS100 mai misurato** |
| **TSMOM** | ⚠️ **NON MISURATO** | MDE Sharpe **0,59** contro un atteso di **0,3-0,5** |

### NXT: il difetto c'era, valeva 0,326R, il verdetto regge lo stesso

Fade e continuazione entrano allo **stesso livello**: il fade **vende**, la continuazione **compra**.
Il fill fantasma **regala** un prezzo migliore a chi vende e **impone** un prezzo peggiore a chi
compra — cioe' poteva **aver prodotto lui** il NO-GO della continuazione.

Rimisurata con i soli fill ottenibili (`analysis/nxt/continuation_obtainable.py`): da **−0,444**
[−0,470 ; −0,417] a **−0,118** [−0,161 ; −0,076]. **Tre quarti dell'effetto erano artefatto.** Ma
l'intervallo esclude lo zero in entrambe le convenzioni, **0/6** strumenti e **2/15** anni positivi.

🔧 **Il fatto che vale piu' del verdetto**: misurate onestamente **entrambe le direzioni dello
stesso ingresso perdono** — fade **−0,250**, continuazione **−0,118**. Non e' un edge col segno
sbagliato: e' **un livello che non contiene informazione**, piu' costi. E' la stessa conclusione dei
384 trial sui livelli, raggiunta da una strada indipendente.

### ORB: una mia ipotesi refutata, e un buco vero

Sospettavo che il verdetto dipendesse dalla convenzione intrabar (il motore calcola `R_pess` e
`R_opt` ma stampa solo la pessimistica). **Misurata: forbice +0,001R.** Ipotesi mia, sbagliata — con
RR 1:3 e stop ampio le barre ambigue sono rare.

Il buco vero e' la **potenza**. NAS100: **ogni** intervallo contiene lo zero e arriva a **+0,078** /
**+0,203**, territorio tradabile; MDE **0,135R**. SPX500 TRAIN '12-'19 e' invece **genuinamente
negativo**: −0,267 [−0,391 ; −0,121]. E il criterio pre-registrato era *"E[R] > 0 con lower bound >
0"*, che puo' produrre solo "dimostrato" / "non dimostrato" — e il "non dimostrato" e' diventato
*"anche il filone scalping single-asset e' null"*, generalizzando da **uno strumento su due**.

### TSMOM: il test non poteva vedere quello che cercava

Sharpe +0,21, BCa95 [−0,18 ; +0,59] → NO-GO per regola. Ma la review **cita nella stessa pagina**
l'atteso a priori: **Sharpe 0,3-0,5**. Con `SE(SR) ≈ sqrt((1+SR²/2)/T)` e T=23 anni, l'**MDE e'
Sharpe 0,59**: per rilevare 0,4 servivano **53 anni**, 2,3× quelli disponibili; per 0,3 ne servivano
91. **L'intervallo osservato contiene per intero la fascia attesa.**

Stessa forma del difetto che il 17/09 ha smontato il "secondo test" del FADE (fuori scala 40×):
una giustificazione plausibile, mai tradotta in un numero. ⚠️ Non autorizza a riaprire — autorizza a
**smettere di citarlo come prova**. E la casella non e' riempibile: 53 anni non esistono.

### Regola nuova

**Un verdetto si scrive con la forza del test che lo produce.** Se il criterio era *"dimostra che
> 0"*, il fallimento si scrive **"non dimostrato"**, non "refutato", e si accompagna con l'**MDE**.
`STRATEGY_LIFECYCLE` chiede gia' di dichiarare prima cosa significhera' un mancato rifiuto:
**non lo stavamo facendo**.

### Contabilita'

0 trial. Nessuna famiglia riaperta, nessun holdout toccato. I due verdetti declassati **non**
ricevono un trial nuovo: tornano allo stato precedente col budget residuo di allora. Restano chiusi,
ma **smettono di valere come prova** nel bilancio *"niente edge meccanico own robusto"* — che e' la
frase su cui poggia il pivot al passivo.

---

## 2026-09-18 (4) — **La correzione dell'ora era applicata due volte.** Il copier non e' piatto: E[R] **+0,127**, sorvegliabile in **54 giorni**

Voce di **correzione**: annulla e sostituisce i numeri del **§8** del documento soglie e del commit
`Copier: dati completi e verificati` (in DECISIONS non erano ancora entrati).

### Il difetto, mio, introdotto oggi stesso

La correzione di fuso di +1h **esisteva gia' da agosto** dentro `oos_validation.to_engine()`
(`TZ_SHIFT_H = 1`, commit `a845a32`). Non l'ho cercata prima di aggiungerne una seconda dentro
`backtest.replay()`. Ogni analisi che passa dal loader **e poi** dal motore — soglie di ritiro,
validazione OOS, report al socio — ha applicato la correzione **due volte**, cioe' **+2h**.

Non e' look-ahead (quello era il difetto del mattino): e' l'opposto, il fill cercato **un'ora piu'
tardi del vero**. Produce numeri **peggiori e plausibili**, che e' il motivo per cui non si e' visto.

Scarto mediano |entry dichiarato − prezzo al timestamp|, criterio indipendente dagli esiti, 699 segnali:

| shift aggiuntivo | −2h | −1h | **0h** | +1h | +2h |
|---|---|---|---|---|---|
| scarto mediano | $17,42 | $12,10 | **$3,98** | $9,39 | $13,30 |

### I numeri veri (629 trade, 2026-01-22 -> 2026-09-18)

| | §8, **nullo** | **corretto** |
|---|---|---|
| **E[R] a TP1** | +0,026 (indistinguibile da zero) | **+0,1265** BCa95 **[+0,0756 ; +0,1736]**, t = **+5,06** |
| differenza appaiata | +0,2821 | **+0,2939** [+0,2572 ; +0,3291], **9/9 mesi positivi** |
| maxDD 95esimo (blocchi) | 29,1 R | **11,7 R** |
| costo dell'indipendenza | +9,1R (+46%) | **+1,09R (+10%)** |
| serie negativa 95esimo | 9 | **5** |
| finestra minima su E[R] | ~5.300 trade (~5 anni) | **199 trade (~54 giorni)** |

**Si ribalta la conclusione del §8.** E[R] **non** e' indistinguibile da zero e **non** e'
ingovernabile: e' positivo con margine e si sorveglia in due mesi. La validazione OOS, che non era
contaminata (era gia' allineata), rifatta sulla finestra estesa a oggi conferma: differenza appaiata
**+0,274** [+0,209 ; +0,333], E[R] **+0,173** [+0,083 ; +0,244] su 218 segnali.

Il pareggio e' al **69,1%** (TP1 +0,46R contro SL −1,03R) e lui sta al **77,4%**: **8,3 punti** di
margine.

> ⚠️ **Correzione, mia, entro la stessa sera.** Avevo scritto che la geometria pubblicata "spreca"
> l'edge perche' il vantaggio appaiato vale **+0,294** e a TP1 se ne incassa **+0,127**. Il confronto e'
> **sbagliato: unita' diverse**. Il +0,294 e' una differenza di **win-rate** (29,4 punti percentuali),
> il +0,127 e' un E[R] **in R**. In R il vantaggio sul lato casuale vale **+0,597** a TP1 e **+0,588**
> a 1R: **la stessa cosa**. Nessuna geometria ne spreca meta'. Vedi §10 del documento.

### Decisione strutturale: la correzione ha **un solo proprietario**

`load_signals()` e `to_engine()` restituiscono timestamp **gia' allineati**; `replay()` e
`market_replay()` non toccano piu' l'orologio; il valore vive solo in `backtest.TS_OFFSET_H`.
Effetto collaterale: si chiude un secondo buco mai notato — `market_replay()` non applicava **nessuna**
correzione, quindi la tabella "robustezza al ritardo di copia" girava un'ora in anticipo.

`coverage.verifica()` adesso ricalcola quella tabella **a ogni esecuzione** e **solleva** se il minimo
non cade a 0. Una convenzione applicata in due posti non e' una svista da correggere guardando meglio:
e' una proprieta' del codice, e va resa impossibile ([[feedback_convenzioni_implicite]]).

Corretto anche il default di `backtest.M5`, che puntava ancora al feed corto (fino al 2026-06-12) e
tagliava in silenzio gli ultimi tre mesi di segnali.

### C5 implementata: il gate anti-ritardo diventa **asimmetrico**

Il divario fra modello e realta' operativa resta **il fatto piu' grande**: replay con fill a `entry`
**+0,124**, copier con fill **a mercato** +5 min e nessun gate **−0,184**. Lo scostamento e'
sfavorevole nel **72%** dei casi e i due lati hanno segno opposto: **favorevole +0,209** (n=195),
**sfavorevole −0,337** (n=501). Il gate sul valore assoluto buttava via proprio i migliori.

Applicando **la soglia gia' scritta in `config.yaml` (20 pip)** al **solo lato sfavorevole**:
**293 segnali su 696 (42%), E[R] +0,159** [+0,076 ; +0,239] — meglio del replay a limite, con
esecuzione realistica. Implementato in `signal_copier/planner.py` con test di regressione.

> ⚠️ **La soglia non e' stata scelta dalla tabella.** A 5 pip si legge +0,195: prenderlo sarebbe
> eleggere un vincitore dopo aver visto gli esiti, e costerebbe un trial. L'unica modifica e'
> **simmetrico -> asimmetrico**, correzione di esecuzione, **0 trial** ([[feedback_correggere_non_e_cercare]]).

### Igiene del repo

`.gitignore` non copriva `_export_telegram/`: il commit delle 17:xx aveva inglobato **4.384 file /
184 MB** di chat privata (foto e video del canale). **Mai pushato**; regole aggiunte, indice ripulito,
commit riscritto. Estratto inoltre in un commit proprio il fix `_build_broker` dell'utente, finito per
sbaglio nel commit del gruppo C per un `git add -A` di troppo.

### B7 (uscita a 1R) chiusa la sera stessa, **0 trial**

L'uscita a 1R **era gia' dentro i numeri**: la "win-rate simmetrica (+1R prima di −1R)", metrica
**primaria** della pre-registrazione di agosto, **e'** l'uscita a 1R — bastava convertirla in R.
Confronto appaiato sullo stesso segnale (n=627): TP1 **+0,1247** [+0,0737 ; +0,1712], 1R **+0,1246**
[+0,0480 ; +0,2011], **differenza −0,0001 BCa95 [−0,0633 ; +0,0596]**. Identiche — e 1R porta
**+58% di deviazione standard** a parita' di rendimento, quindi e' **peggiore**.

Non costa un trial perche' **non si adotta niente**: il contatore si muove quando si adotta una
regola scelta dopo averne visto l'esito, non quando la si rifiuta. Se fosse uscita positiva, allora
sarebbe servita una pre-registrazione.

⚠️ **Limite che resta, e vale piu' di B7**: il lato casuale a TP1 vale **−0,487** in convenzione
pessimistica e **+0,333** in quella ottimistica — forbice di **0,82R**, contro i 0,05R del mentore.
Il "+0,59R contro il caso" e' **condizionato alla convenzione pessimistica**. Si stringe solo con
dati M1/tick, non con altra statistica sugli stessi dati.

Documento: [MENTOR_COPIER_WITHDRAWAL_THRESHOLDS.md §9-§10](../magazzino/registro/documenti/MENTOR_COPIER_WITHDRAWAL_THRESHOLDS.md).

---

## 2026-09-18 (2) — **Gruppo C chiuso**. E cercando una soglia abbiamo trovato **un'ora di look-ahead** sull'unico binario positivo

Il bucket C del [backlog](BACKLOG_RICERCA.md) e' chiuso per intero (C1-C2 gia' decadute, **C3,
C4, C5, C6** oggi). Il risultato che conta non era nella scaletta.

### Il difetto: i timestamp dei segnali erano indietro di un'ora

Cercando la soglia anti-ritardo (C5) e' saltato fuori che lo scostamento mediano fra il prezzo di
mercato al momento del segnale e l'`entry` dichiarato valeva **$12,92 = 1,27R**, piu' dell'intero TP1
nel **79,5%** dei casi. Troppo per essere latenza.

Test dell'offset costante: minimo **netto a +1h** (mediana da $12,69 a **$4,23**) e **stabile su tutti
e sei i mesi**, senza salti DST → disallineamento **fisso** di orologio fra export dei segnali e feed M5.

⚠️ `replay()` cercava il fill da `searchsorted(T, ts)`, cioe' **un'ora prima che il segnale
esistesse**: poteva riempire su prezzi **precedenti alla pubblicazione**. **Look-ahead di prezzo**,
stessa famiglia del fill fantasma del FADE ([[feedback_fill_ottenibile]]).

| | fill eseguiti | win-rate simmetrica | E[R] a TP1 |
|---|---|---|---|
| ts grezzo (come tutto e' stato validato) | 88% | **67,3%** | **+0,2025** |
| **ts corretto (+1h)** | 78% | **56,1%** | **+0,1015** [+0,037 ; +0,159] |

**E[R] dimezzato, win-rate −11 punti.** Il "67-72%" citato ovunque nel repo era misurato col difetto.

### L'edge sopravvive, e il motivo e' il disegno appaiato

La metrica primaria del verdetto OOS era la **differenza appaiata** contro lo stesso segnale con lato
casuale. Il difetto gonfiava **entrambi i lati**:

| | mentore | random | differenza appaiata |
|---|---|---|---|
| ts grezzo | 67,4% | 35,3% | +0,3214 [+0,2794 ; +0,3613] |
| **ts corretto** | 56,2% | 30,8% | **+0,2541** [+0,2118 ; +0,2941] |

> 🔧 **Il verdetto non si ribalta: l'edge era sovrastimato del ~21%, non inventato.** E non si
> ribalta **perche' era misurato contro un baseline appaiato** invece che contro una soglia assoluta
> ([[feedback_r_multiple_ceiling_baseline]], qui a nostro favore). Correzione applicata come
> `TS_OFFSET` in `backtest.py`: **bug fix, 0 trial** (§3).

### C5 — il gate non e' un dettaglio, e non deve essere simmetrico

Il replay riempie a `entry`; il copier piazza `order_type="market"`. **Due esecuzioni diverse**:

| esecuzione | E[R] |
|---|---|
| replay (fill a `entry`, attesa 6h) | +0,101 |
| **copier senza gate (mercato, +5 min)** | **−0,256** |

Senza gate l'esecuzione a mercato **trasforma l'edge in una perdita**. E lo scostamento ha due segni
molto diversi: **favorevole +0,183**, **sfavorevole −0,423**. Il gate di oggi li tratta uguali, quindi
scarta proprio i trade migliori.

| configurazione | tenuti | E[R] |
|---|---|---|
| simmetrico 20 pip (oggi) | 103 (22%) | +0,085 [**−0,045**; +0,192] |
| **asimmetrico, 20 pip solo sullo sfavorevole** | **197 (41%)** | **+0,130** [**+0,037**; +0,236] |

Stesso numero gia' dichiarato, si toglie solo una restrizione dannosa. ⚠️ **Da implementare in
`signal_copier/planner.py`**: oggi il codice e' ancora simmetrico.

### C3 — soglie rifatte coi numeri corretti

**DD 13,7R · serie negativa 5 · finestra minima 310 trade (~73 giorni)**, dal ricampionamento **a
blocchi sui giorni** (gli esiti non sono indipendenti: runs test z=−2,55, +25% di drawdown rispetto
al rimescolamento i.i.d.). La finestra minima **quintuplica** rispetto alla prima stesura: serve
$npprox(2{,}80\sigma/E)^2$ e con E[R] dimezzato il fabbisogno quadruplica.
La prima stesura (DD 12R, serie 6, finestra 62) e' **nulla e non va citata** (§6a n.1).

### C4 — era gia' corretto, verificato

`suggested_lots` calcola `lots = (equity × risk%) / (distanza_SL_pip × valore_pip)`: rischio fisso in
valuta, size derivata dallo stop, come raccomandano le 3 fonti. Usa **equity**, non balance
(`__main__.py:214`), e l'1% per segnale e' **diviso fra le gambe**, quindi non cresce col numero di
TP. **Nessuna modifica.**

### C6 — decaduta, con condizione scritta

Il livello di portafoglio richiede ≥2 strategie vive e poco correlate: col KILL del FADE ne resta
**una**. Si riapre **quando esistono due binari con capitale contemporaneamente**.

### Cosa resta aperto
Rifare la **validazione OOS** col `TS_OFFSET` corretto (finche' non e' rifatta, il verdetto va letto
come **sovrastimato del ~21%**, non annullato) e **implementare il gate asimmetrico** prima del
capitale.

---

## 2026-09-18 — **C3 fatta**: soglie di ritiro del copier mentore. L'ipotesi di indipendenza valeva **5,3R**

Prima voce di §8bis mai compilata, e arriva **prima del capitale**: il copier non e' ancora operativo
(il deploy VPS del 15/09 era fallito). Documento vincolante:
[`MENTOR_COPIER_WITHDRAWAL_THRESHOLDS.md`](../magazzino/registro/documenti/MENTOR_COPIER_WITHDRAWAL_THRESHOLDS.md), motore
[`analysis/mentor_signals/withdrawal_thresholds.py`](../magazzino/registro/codice/mentor_signals/withdrawal_thresholds.py).

**Il profilo che rende le soglie necessarie.** 477 trade, 101 giorni: E[R] **+0,2025**, sd 0,571,
**82,6% di vincenti**, payoff **+0,46 / −1,03**. L'equity sale quasi sempre e scende di colpo, e
servono **2,2 vincite per recuperare una perdita**: e' il profilo in cui la tentazione di spegnere nel
mezzo e' massima proprio quando non andrebbe fatto.

### Il risultato che ha cambiato i numeri

Il Monte Carlo standard rimescola i trade, cioe' **assume che siano indipendenti**. Non lo sono:

| diagnostica | valore |
|---|---|
| runs test vinta/persa | **z = −3,37** |
| autocorrelazione lag 1 / lag 10 | **+0,136** / +0,085 |
| segnali al giorno | 4,7 (max 9), stesso strumento |

Quando la lettura del mentore e' sbagliata, **sbaglia per tutta la sessione**: le perdite arrivano in
grappoli, e il rimescolamento distrugge proprio quello.

| simulazione (95° pct, 20.000 percorsi) | maxDD | serie negativa |
|---|---|---|
| i.i.d. (rimescola i trade) | **6,84 ± 0,06 R** | 4,88 ± 0,35 |
| **a blocchi (giorni interi)** | **12,15 ± 0,12 R** | 5,38 ± 0,52 |

> 🔧 **L'ipotesi di indipendenza valeva 5,31R: il 78% di drawdown in meno.** Col metodo standard
> avremmo messo la soglia a 6,8R e ritirato il copier durante un drawdown che gli capita
> **normalmente una volta su venti**. E' il **buco 29** del distillamento Quant Guild applicato, e da
> solo ha quasi raddoppiato la soglia. Gli errori standard sono riportati perche' un percentile e' una
> stima (**buco 37**).

### Le soglie

| | valore |
|---|---|
| **DD di ritiro** | **12 R** |
| **Serie negativa** | **6 consecutive** |
| **Finestra minima** | **62 trade** (~13 giorni) |

**12R e non 20R** (il valore che si otterrebbe con E[R] al limite inferiore OOS +0,079): la soglia
manda in **incubazione**, non in pensione. Un falso allarme costa poco ed e' reversibile; una soglia
larga fa bruciare capitale vero mentre si aspetta. Si accetta che scatti piu' del 5% se il vero E[R]
e' basso.

**Criterio di rientro, dichiarato ora**: si torna LIVE quando in simulazione la curva **recupera il
picco precedente** *e* sono passati almeno **62 trade** dall'ingresso in incubazione. Entrambe.
Seconda uscita dopo un rientro → **ritirata definitiva**.

### Una buona notizia sulla potenza, per contrasto col FADE
Il degrado che conta — **da +0,20 a zero** — si vede in **62 trade (~13 giorni)**. Sul FADE ne
servivano oltre 1.000 anche per la domanda grossa. La differenza e' la deviazione standard:
**0,571R contro 1,8R**. E' questo che rende il binario governabile. (Un degrado *piccolo*, 0,05R,
resta invisibile per ~216 giorni: dichiarato, non nascosto.)

### Limiti dichiarati
Campione **in larga parte in campione** (la OOS e' successiva e su export diverso; la sensibilita' del
§3 compensa solo in parte) · il **replay non e' il copier**: assume fill entro 6h e la **soglia
anti-ritardo (C5) e' ancora aperta** · un solo strumento, un solo mentore, cinque mesi.

**Costo: 0 trial.**

---

## 2026-09-17 (6) — **B1 CHIUSA** sul criterio dichiarato prima. Ma il nullo non e' piatto: e' **bimodale**

Ultimo tassello della giornata, fatto invece di lasciare B1 al 90% con una "condizione di
riapertura" — che sarebbe stato un parcheggio travestito da decisione
([[feedback_un_lavoro_iniziato_si_finisce]]).

**Perche' serviva.** La passata descrittiva misurava una **pendenza lineare**, ma la fonte parla delle
**code** (*"deviates significantly far"*), e pendenza e code avevano segni opposti su alcuni gruppi.
La pendenza era il riassunto sbagliato per la domanda.

**Criterio dichiarato nel commit PRIMA di eseguire** (`analysis/meanrev/tails.py`): effetto di coda
(decile alto di |z|) aggregato per gruppo, contro un nullo **matched** ottenuto ri-allineando z ai
rendimenti futuri con spostamento circolare — conserva autocorrelazione, volatilita', calendario e
numerosita', rompe **solo** l'accoppiamento. 300 permutazioni. Un gruppo conferma se eff > 0 **e**
sopra il 95esimo percentile del nullo. **Soglia: ≥ 5 gruppi su 8.**

| gruppo | eff osservato | percentile nel nullo | |
|---|---|---|---|
| energy | **+0,0527** | 100,0% | ✅ ritorno alla media |
| index | **+0,0466** | 99,7% | ✅ ritorno alla media |
| fx_cross | **+0,0377** | 100,0% | ✅ ritorno alla media |
| bond | −0,0079 | 30,7% | no |
| metal | −0,0508 | 38,3% | no ⚠️ nullo instabile (p95 = +0,77) |
| fx_major | −0,0146 | 3,7% | no |
| agri | −0,0720 | **0,0%** | **continuazione** |
| crypto | **−0,2507** | **0,0%** | **continuazione netta** |

**3 su 8. Sotto la soglia. → B1 CHIUSA.**

### Cosa dice davvero questo risultato

Non e' "non c'e' niente": e' **struttura con segni opposti per gruppo**, che si annulla in aggregato.
Crypto sta allo 0° percentile sul lato continuazione con la stessa forza con cui energy sta al 100°
sul lato ritorno alla media.

> ⚠️ **E questo e' esattamente il motivo per cui la soglia era dichiarata prima.** La tentazione ora
> e' *"tre gruppi confermano, inseguiamo quelli"*. Sarebbe **eleggere un vincitore dalla mappa dopo
> averla vista** — il p-hacking che il criterio esisteva per impedire. Il claim della fonte era
> *"mean reversion"* senza condizioni: quel claim e' **falso sui nostri dati**. Un claim
> **condizionato al gruppo** e' un'ipotesi diversa, che nessuno ha formulato prima di guardare, e che
> costerebbe un trial.

### Terza corroborazione indipendente del lead playground, nella stessa giornata
La continuazione e' netta dove la volatilita' e' alta (**crypto −0,25**, agri −0,07) e assente sui
major FX. Terzo strumento diverso, stesso ordinamento del rho +0,857
([[project_trend_playground_lead_2026_08_14]]). Non e' conferma statistica — e' convergenza di segno,
e vale come prior per quando si aprira' A1.

⚠️ **Nota tecnica**: il nullo del gruppo metal e' instabile (p95 = +0,77 contro p50 = +0,004),
segno che almeno uno strumento del gruppo produce valori estremi. Non cambia il verdetto — metal non
confermava comunque — ma va guardato se si torna su quel gruppo.

**Costo: 0 trial.** Budget della famiglia FADE ancora 2 di 3, budget pre-registrazioni esterne ancora
2 di 2-3 nel trimestre.

---

## 2026-09-17 (5) — B1 (mean reversion Kichev): la fonte dice **molto meno** di quanto le attribuivamo, e la misura descrittiva e' **nulla**

Misura descrittiva, **0 trial**: [`analysis/meanrev/descriptive.py`](../magazzino/registro/codice/meanrev/descriptive.py),
dichiarata come descrittiva **nel commit precedente all'esecuzione**. Nessuna soglia, nessuno stop,
nessun GO/NO-GO. Output in [`docs/health/b1_meanrev_descriptive_2026-09-17.txt`](../magazzino/registro/referti/audit/b1_meanrev_descriptive_2026-09-17.txt).

### 1. La fonte e' molto piu' sottile di come l'avevamo registrata

Il backlog attribuiva a B1 una spec precisa: *"|close − SMA5| oltre una soglia normalizzata sullo
scostamento storico"*. Andando a leggere la trascrizione, Kichev dice **esattamente questo**:

| Mean Reversion | Price deviates significantly far from mean | Exit after reversion or fixed period (1-4 days) | Days |

**Tutto qui.** Nessun periodo della media, nessuna soglia, nessuno stop. **`SMA5` e la
normalizzazione erano nostri**, non suoi. Quindi B1 non era *"la forma canonica del FADE scritta da
una fonte esterna"*: la fonte fornisce una **famiglia** e un **orizzonte**, e ogni parametro in piu'
lo scegliamo noi — cioe' e' li' che entrerebbe la molteplicita' che credevamo di aver evitato.
⚠️ Riga del backlog **corretta**.

### 2. La misura: nessun ritorno alla media su D1

Pendenza di (rendimento a h giorni / ATR) sullo scostamento normalizzato z, su **30 strumenti,
8 gruppi, 2012-2026**, per periodi di media 3/5/10/20 e orizzonti 1-4 giorni (l'unico numero che la
fonte fornisce). Negativa = ritorno alla media.

- L'intera mappa sta fra **−0,02 e +0,008** in unita' di ATR: livello rumore.
- **16 strumenti su 30** e **4 gruppi su 8** hanno pendenza negativa: testa o croce.
- Correlazioni |r| quasi tutte sotto **0,03**.

**Non c'e' niente da pre-registrare.** Raccomandazione: **non spendere il trial su B1** cosi' com'e'.

### 3. Le due cose che valgono, e non erano la domanda

| gruppo | pendenza | lettura |
|---|---|---|
| **crypto** | **+0,0796** (corr +0,069) | **continuazione netta**, il segnale piu' forte della tabella |
| agri, bond, metal | +0,013 / +0,008 / +0,005 | continuazione debole |
| fx_major | −0,007 | ritorno alla media debolissimo |
| index, fx_cross | −0,036 / −0,021 | ritorno alla media, ma **2 e 3 strumenti** |

1. **Il crypto va nella direzione opposta**, e con il segnale piu' forte: contraddice la stessa fonte,
   che al §7 raccomanda *"mean reversion on crypto"*. Registrato come **claim della fonte falsificato
   sui nostri dati**.
2. 🔧 **Corroborazione indipendente del lead playground**: la continuazione e' forte dove la
   volatilita' e' alta (crypto, agri, metalli) e assente o invertita dove la liquidita' e' massima
   (fx_major). E' lo stesso ordinamento di [[project_trend_playground_lead_2026_08_14]] (rho +0,857),
   misurato con **uno strumento completamente diverso** — deviazione da media invece di regola di
   trend. Non e' una conferma statistica, e' una convergenza di segno che vale come prior.

⚠️ **Anomalia da non inseguire stasera**: per alcuni gruppi la pendenza complessiva e il
comportamento **nelle code** (decile alto di |z|) hanno **segni opposti** — possibile non linearita'
(ritorno alla media al centro, continuazione agli estremi). E' un'ipotesi generata dai dati: se si
vuole guardare, si guarda **dichiarandolo prima**.

---

## 2026-09-17 (4) — **FADE: KILL della famiglia.** EA spento. Il +0,31R era per intero fill fantasma

Decisione dell'utente dopo la misura onesta. Chiude la famiglia **NXT/FADE**, aperta a luglio.

**Il numero che chiude la questione.** Con la primitiva unica
[`core/resolve_trade.py`](../motore/core/resolve_trade.py) e soli **fill ottenibili**, su 10.218 setup / 14 anni / 6 asset:

| campione | n | E[R] | BCa 95% |
|---|---|---|---|
| **fill ottenibili (SKIP)** | **5.506** | **−0,250** | **[−0,287 ; −0,210]** |
| fill ottenibili, convenzione ottimista | 5.506 | −0,186 | [−0,226 ; −0,146] |
| tutti i setup, col fill fantasma | 10.218 | +0,409 | [+0,370 ; +0,443] |

**Il 46,1%** dei setup aveva il livello gia' oltrepassato. Il segno positivo del lead veniva **per
intero** da quei fill: +0,409 col fantasma, **−0,250** senza. Non un aggiustamento, un ribaltamento —
e misurato **sui dati da cui la strategia era stata derivata**, cioe' nelle condizioni piu'
favorevoli possibili.

**Base regolamentare**: kill duri [`STRATEGY_LIFECYCLE`](../motore/metodo/STRATEGY_LIFECYCLE.md) §6a **n. 1**
(difetto metodologico conclamato: i vecchi numeri sono **nulli**, rifatti da zero danno −0,25) e
**n. 3** (fallimento di breadth). Nessun ramo di rifinitura disponibile (§4.4 della pre-registrazione).

**Contabilita' finale della famiglia**: trial **2 di 3**. La riparazione dell'EA e la ri-misura con
la primitiva **non hanno consumato trial** (§3: bug fix + esecuzione piu' realistica). **Il trial #3
non e' stato speso e resta disponibile** per un'ipotesi con razionale indipendente.

**Cosa succede all'infrastruttura.**
- **EA spento** dall'utente. Il fix v1.10 (`bbea38e`) resta in repo: e' codice corretto, se un giorno
  servira' quella meccanica e' gia' giusta.
- I **90 ingressi live** valgono **zero**, come i 36 del 27/08: l'audit di esecuzione aveva gia'
  stabilito che non erano la strategia pre-registrata.
- La famiglia e' **CLOSED**: si riapre solo con evidenza esterna nuova (§7), non con un parametro.

**Cosa resta, e vale.** La primitiva `resolve_trade` con le **cinque** convenzioni esplicite e la
prova di equivalenza con le quattro implementazioni storiche. E' il pezzo che sopravvive alla
strategia: qualunque backtest futuro parte da li' invece di reimplementare la logica una quinta volta.

---

## 2026-09-17 (3) — FADE: il motivo per cui l'EA era lasciato rotto **non sopravvive a un calcolo di potenza**

Primo lavoro fatto **applicando** i buchi del distillamento invece di catalogarli. Documento vincolante:
[`FADE_LIVE_AUDIT_PROTOCOL.md`](../magazzino/registro/documenti/FADE_LIVE_AUDIT_PROTOCOL.md), scritto **prima di guardare qualunque esito**
(nessun P&L, nessun R, nessuna interrogazione dello storico MT5 in questa sessione).

**Il fatto verificato nel sorgente, non nei resoconti.** `mql5/nxt_fade.mq5` righe **432-451**: l'EA **entra ancora a
mercato** quando il prezzo ha superato l'entry pre-registrata (`else ok = g_trade.Sell(...)`), con volume dimensionato
sulla distanza **teorica** `entry - sl` (riga 427). Il difetto del 27/08 **non e' stato riparato**: la patch di allora
sistemo' i pendenti orfani, non questo ramo.

**Il calcolo che nessuno aveva fatto.** Con SD = 1,8R per trade (numero gia' nostro, dichiarato il 2026-08-04):

| | n | effetto minimo rilevabile (80%) |
|---|---|---|
| ramo onesto | ~46 | **0,744R** — un win rate del **43,5%** su una 1:3, che nessuno ha mai proposto |
| tutto il campione | ~82 | 0,557R |

E per il **confronto fra i due rami** — la seconda motivazione del 2026-09-15, quella per cui l'EA non andava
riparato — la differenza prevista e' **0,123R**, che richiede **3.362 trade per ramo**, cioe' **circa dodici anni**.

> 🔧 **La motivazione n. 2 del 2026-09-15 non era sbagliata come ragionamento: era non verificata come numero.**
> E' fuori scala di un fattore ~40. E' il buco 2 del distillamento Quant Guild applicato per la prima volta **contro
> una nostra decisione**, non contro una fonte esterna.

**Il problema piu' grave non e' la potenza, e' la selezione.** Il vincolo *una posizione per strumento* fa si' che un
ingresso a mercato **occupi lo slot** e blocchi i setup successivi su quello strumento — e l'ingresso a mercato avviene
**quando il prezzo si e' mosso in fretta contro il ritracciamento atteso**, cioe' per una ragione non casuale. Il ramo
onesto non e' un sottoinsieme casuale dei setup: e' il complemento di una selezione sistematica.
**Raccogliere piu' trade con l'EA in questo stato rende la stima piu' precisa attorno al valore sbagliato.**

**Costo in tempo, mai calcolato prima.** Al ritmo del ramo onesto (0,77 trade/giorno): **~11 mesi** per rilevare
+0,31R, **~1,4 anni** per |E| = 0,25R, **~3,6 anni** per un KILL statistico onesto. Il FADE non e' solo non
dimostrato: **non e' risolvibile in meno di circa un anno**, qualunque sia la risposta.

**Decisioni.**
1. **Nessun verdetto su E[R] da questo campione**, ne' GO ne' KILL — e il mancato rifiuto del fantasma +0,31R
   (potenza ~52%) **non conta come evidenza a favore**, dichiarato prima di vedere il dato.
2. **Il trial #3 resta chiuso.** Delle 4 condizioni del §11 della pre-registrazione, **tre sono non soddisfatte**
   (primitiva `resolve_trade`, backtest a fill ottenibili con E[R] positivo, EA che rifiuta il setup). Aggiunta la
   **condizione 5**: N dichiarato sulla base della potenza.
3. **Si esegue un audit deterministico** (0 trial): tipo di ordine, prezzo di fill, rischio reale, RR, doppioni,
   e conteggio dei setup persi per slot occupato. Sono verifiche **binarie per trade**, dove n=46 abbonda perche' non
   si stima un effetto, si controlla una conformita'. **L'audit non guarda il P&L.**
4. **Aperta all'utente**: riparare l'EA (rifiutare il setup invece di entrare a mercato) oppure spegnerlo. La ragione
   per lasciarlo com'e' e' decaduta con il §2.3 del protocollo. Se si ripara, il campione raccolto finora **non si
   somma** a quello nuovo (§4.3, che vale contro di noi come il 27/08).

### Esito dell'audit, eseguito lo stesso giorno

EA portato a **v1.10** (commit `bbea38e`): il ramo a mercato **non esiste piu'**, il setup si salta,
fedele alla definizione della variante SKIP in `entry_fill_audit.py` righe 131-132. **Zero trial**
(§3: bug fix + esecuzione piu' realistica). Poi audit con
[`analysis/nxt/execution_audit.py`](../magazzino/registro/codice/nxt/execution_audit.py) su **90 ingressi**:

| verifica | non conformi | esito |
|---|---|---|
| V1 ordine pendente | **40 su 90 (44%)** | ❌ |
| V2 fill al prezzo pre-registrato | 0 su 50 pendenti | ✅ |
| V3 rischio reale = inteso | **39**, fino a **4,01×** | ❌ |
| V4 rapporto 1:3 | **39**, fino a **1:0,00** | ❌ |
| V5 un setup per strumento | 1 | ❌ |

**Verdetto per la tabella dichiarata prima di guardare**: V1 fallita → i trade **non sono la
strategia pre-registrata**, il ramo pendente resta **selezionato**, il campione **non e' utilizzabile
per stimare E[R], ne' ora ne' mai**. I 90 ingressi valgono **zero**, come i 36 del 27/08.

Il **44%** e' peggiore del 40% misurato allora: non un peggioramento del codice — quel ramo non era
mai stato toccato — ma la conferma che il difetto era **stabile e continuo** (23 su 45 anche dopo il
fix del 27/08). Unica nota positiva, isolata: **V2 passa su tutti e 50 i pendenti**, quindi il
meccanismo dell'ordine pre-registrato funziona; era rotto solo il **ripiego**.

⚠️ **Correzione a mio carico**: la prima versione di V3 non valutava gli ordini a mercato
(`price_open = 0`) e la tabella degli outlier mostrava solo `1,00×`, leggibile come *"va tutto
bene"*. Il rischio inteso si ricostruisce esattamente da `|tp - sl| / 4`. Corretto prima di
pubblicare il report.

**Serve ricompilare e ridistribuire l'EA sulla VPS** perche' il fix abbia effetto.

---

---

## 2026-09-17 (2) — Passata mirata sulle opzioni: la **gamba di copertura e' CHIUSA**. Il conto torna solo con la leva

Unica coda aperta del distillamento Quant Guild: il claim della "gamba di copertura con monetizzazione del drawdown",
parcheggiato **tre volte** senza mai essere deciso. Letti **7 video** del gruppo 2 scelti perche' toccano il claim
(non e' l'apertura del gruppo 2, che resta chiuso), con i **criteri di qualifica/chiusura dichiarati prima** della
lettura: [`copertura.md`](../magazzino/fonti/sorgenti/insight_da_yt/_triage/quantguild/copertura.md).

**Esito: CHIUSO.** Il claim forte — *"la copertura migliora il CAGR di lungo periodo"* — cade per tre motivi:
il costo non e' mai prezzato in 10 video; la regola di monetizzazione e' **dichiaratamente non pubblicata**
(*"stavo pensando di pubblicare le note... non so bene cosa farne"*, il resto e' in un corso a pagamento);
l'unica dimostrazione numerica e' **sbagliata** (dichiara crescita geometrica 0% con mu=15% e sigma=30%: ricalcolata
vale **+10,5%**, e per azzerarla servirebbe **sigma=54,8%**).

🔧 **Il risultato riusabile — la condizione di pareggio**, che nessuna delle fonti enuncia e che vale anche per la
variante KMLM gia' nel repo: una gamba che costa `c` all'anno e porta la volatilita' da `sigma` a `k*sigma` si ripaga
con la sola riduzione dell'erosione **solo se `sigma > sqrt(2c / (1 - k^2))`**. Con c=2,5% e k=0,5 serve
**sigma > 25,8%**; un azionario diversificato sta a 15-20%, dove l'erosione totale vale **1,1-2,0%/anno** — cioe'
**meno di quanto costa la gamba**, anche azzerando tutta la volatilita'. **Il conto torna solo a volatilita' alta**, ed
e' esattamente per questo che entrambe le fonti accoppiano la gamba alla **leva** senza trarne la conseguenza: la
proposta reale non e' "aggiungi protezione al tuo ETF", e' un **pacchetto azionario-con-leva piu' copertura**.

**Cosa sopravvive, con condizione dichiarata.** L'argomento della **perdita tripla** (in una crisi lavoro, casa e
portafoglio crollano insieme perche' condividono il fattore macro; *"serve liquidita' quando serve a tutti"*) e'
valido, ma **non e' un argomento sul CAGR**: e' sulla correlazione col **capitale umano**. Condizione operativa:
*la gamba serve quando il capitale finanziario e' grande rispetto al capitale umano residuo*. **Oggi non si applica**
(capitale ~0, decenni di reddito davanti, e il drawdown si ricompra con i versamenti del PAC — la monetizzazione
gratis). Torna seria **a ridosso del decumulo**, e solo con costo dichiarato e regola scritta prima.

**Aggiornati**: la nota in `08_asset_allocation_passiva` (da "da verificare" a **chiusa**, con la disuguaglianza e la
condizione), la Mappa dei modelli, la memoria. **Nessuna azione operativa**: non abbiamo un broker opzioni e non
serve averlo.

**Nota di metodo, a mio carico**: avevo scelto `#65` ("Why Hedging Ruins Everything") aspettandomi la contraddizione
interna della fonte. **Ipotesi sbagliata**: e' un video motivazionale su startup e relazioni, non sulla copertura
finanziaria. Contiene pero' un difetto che vale la pena registrare — presenta come matematica un argomento
**infalsificabile** (due diagrammi di Venn e nessun dato), cioe' lo stesso difetto che il canale rimprovera ai guru.

---

## 2026-09-17 — Distillamento Quant Guild **CHIUSO**: 81 video letti per intero, **48 buchi di metodo**, zero strategie, zero pre-registrazioni

**Cosa è stato fatto.** Secondo distillamento del canale **Quant Guild** (Roman Paolucci), a **cattura ampia**
([[feedback_distillazione_cattura_ampia]]): gruppo 1 = **81 video letti integralmente** dalle copie di lettura, in
otto blocchi tematici, più 2 video scaricati per risolvere un'attribuzione. Output:
[`fondamenti_tecnici/_sorgenti/insight_da_yt/_triage/quantguild/SINTESI.md`](../magazzino/fonti/sorgenti/insight_da_yt/_triage/quantguild/SINTESI.md)
(catalogo per dominio + buchi + conflitti), schede per video in `quantguild/blocco-A..H.md`, diario di lavoro in
`quantguild/PIANO.md`. Registrato in [`_INTAKE.md`](_INTAKE.md).

**Natura della fonte, che cambia cosa ci si può aspettare.** A differenza del funnel Chart Fanatics (che cercava
strategie e ne ha trovate zero), questa è una fonte di **metodo statistico**. Non c'era nulla da importare come
strategia e infatti **nessuna pre-registrazione è stata aperta**: il budget esterno resta intatto. Ciò che ha prodotto
sono **48 buchi** nel nostro impianto e **14 conflitti** da mappare.

### Le sei cose che cambiano un verdetto, e costano poco

1. **Potenza e dimensione campionaria** $n\approx(z\sigma/E)^2$. Senza, un NO-GO non distingue *"non c'è edge"* da
   *"non potevo vederlo"*. Con un effetto di +0,04R servirebbero **~36.000 trade**: la maggior parte dei nostri NO-GO
   non ha mai dichiarato quale effetto era in grado di rilevare.
2. **Filtraggio vs lisciamento** come criterio **generale** contro il look-ahead. Oggi il repo copre un caso singolo
   ([[reference_regime_timeline_lookahead]]); la regola è che **ogni finestra centrata** e ogni stima che usa il futuro
   del campione (Baum-Welch, medie centrate, smoother) è look-ahead se usata come segnale.
3. **L'errore standard delle nostre stime Monte Carlo non viene mai riportato.** Con 1.000 permutazioni il SE di un
   p-value vicino a 0,05 vale ~0,7 punti percentuali: **"p = 0,048" e "p = 0,062" non sono distinguibili** dal numero
   di repliche scelto. Tocca ogni verdetto vicino alla soglia e la regola di futilità DSR.
4. **La finestra di misura del conto live non è pre-registrata.** La fonte esibisce, sullo stesso conto e sullo stesso
   anno, **Sharpe 0,88** (da inizio anno) e **6,28** (partendo dal minimo): è il *look-elsewhere* applicato alla **data
   d'inizio**. Per le strategie il periodo è pre-registrato; per il conto no, e il conto oggi mescola attività diverse.
5. **Nessuna correlazione nei nostri documenti dichiara frequenza e finestra.** Esempio misurato dalla fonte:
   JNJ/CMG stanno a **0,01** su rendimenti annuali, **0,13** su mobile mensile, **0,17** su mobile a 60 giorni
   **con punte a 0,73**. Due attivi "scorrelati" possono essere quasi identici **proprio nella finestra in cui si
   subisce il drawdown**. Riguarda `TSMOM_PREREGISTRATION`, `TREND_EXIT_PLAYGROUND_PREREGISTRATION`,
   `INVESTMENT_ALGO_DESIGN`, `INVESTING_PILLAR_PLAN`. **Costo: una riga per documento.**
6. **Backtest per eccedenze** delle soglie dichiarate e **test di indipendenza degli esiti**: tutte le nostre soglie
   i.i.d. poggiano su un'ipotesi mai verificata.

### Numeri ricalcolati — più volte **contro** la fonte
Dove si poteva ricalcolare, si è ricalcolato. La rovina del giocatore nel suo esempio è **88,4%**, non *"certa anche
con un vantaggio"* come afferma. Il vantaggio della roulette americana (**−5,26%**) è invece corretto. Le statistiche
dichiarate sui mercati sono quasi tutte **in campione e senza costi** (Sharpe 2,72 del long-short; 3,01 in
addestramento, che lui stesso dichiara sovradattamento) → registrate come **non-evidenza**.

### Tre conferme esterne di decisioni già prese — **nessuna riapertura**
- **Stock Selector archiviato** ([[project_stock_selector_eval_2026_06]]): il beta non si elimina scegliendo bene
  (VRT: beta **2,22**, drawdown **61%** contro **20%** del mercato). Arriviamo alla stessa conclusione per due strade
  indipendenti, la nostra empirica e la sua strutturale.
- **I due secchi del PAC**: *"e se fra sei anni ti servissero i soldi e ci fosse un −30%?"* è esattamente la ragione del
  secchio cuscinetto in `docs/INVESTING_PILLAR_PLAN.md`.
- **Decenni persi**: già nel repo (`08`) con numeri migliori e con la risposta strutturale (i decenni persi di Italia e
  Giappone furono **locali** → All-World).

### Conflitti per la mappa dei modelli (i tre che contano)
- **"L'analisi tecnica non si può confutare"**. *Condizioni*: vero per l'**abilità discrezionale** di chi sceglie
  **quando** applicare una regola; falso come affermazione generale. *Stato*: **il NULL a 384 trial sui livelli resta**
  ([[project_level_research_v1_null_2026_07_06]]) — falsificava regole **meccaniche**, che era il bersaglio. Si aggiunge
  la precisazione che quel NULL **non copre il discrezionale**, e che il discrezionale si misura con il **track record
  prospettico pre-registrato**: strada che abbiamo già percorso con successo sui segnali del mentore
  ([[project_mentor_signals_edge_2026_07_08]]). **La confutabilità che la fonte dichiara impossibile, noi l'abbiamo
  già esercitata.**
- **"Non è la domanda se l'alpha sia consistente e statisticamente significativo"** (analogia del fuoricampo).
  *Condizioni*: coerente per un **allocatore con mandato**, che opera comunque e deve solo restare in posizione.
  *Contraddice* frontalmente `docs/STRATEGY_LIFECYCLE.md` e [[feedback_mass_search_vs_preregistration]] per chi deve
  **decidere se accendere**. *Stato*: **la nostra posizione resta**; si registra la distinzione fra problema di
  **selezione** (nostro) e di **esecuzione** (suo).
- **Gamba di copertura con monetizzazione**: ora a **tre occorrenze** (E2, G6, #29), sempre presentata come corso a
  pagamento, **mai** con un fuori campione, i costi o i parametri. *Stato*: **invariato** — resta la nota
  "speculativo/promozionale, da verificare" in `08_asset_allocation_passiva`. **Tre video della stessa fonte con lo
  stesso conflitto d'interesse non fanno tre conferme.**

### Un'attribuzione risolta, e l'errore che l'aveva bloccata
Il blocco di appunti orfano *"Comprehensive Guide to Investing"* (`Nuove nozioni teoriche 2026-07-16.txt`, righe
331-491) è di **#29 `LX4Ugaxx9n0` — The Ultimate Guide to Quant Portfolio Management**, cioè dello **stesso video**
già attribuito per `quantportfolio managernotes.txt` righe 1-249: **un video, due serie di appunti in due file
diversi**, che coprono metà video ciascuna. L'ipotesi registrata nel piano (*"uno fra #24, #131, #162"*) era
**sbagliata**: i tre candidati sono stati letti per intero, **zero marcatori**.
**Regola che ne esce**: un blocco di appunti orfano va cercato **per contenuto sull'intero canale**, non fra i video
"non ancora distillati" — un video già distillato può aver prodotto **più blocchi**, e il titolo del riassunto è
generato dal sintetizzatore, quindi **non coincide** con quello del video. I già distillati restano **9**.

### Cosa NON è stato fatto, di proposito
**Nessuno dei 48 buchi è stato implementato.** Sono identificati e ordinati per priorità in `SINTESI.md`; la decisione
su cosa installare si prende con l'utente. Nessuna strategia importata, nessuna pre-registrazione aperta, nessuna
decisione esistente riaperta.

---

## 2026-09-15 — Ripresa dopo 19 giorni: il fade resta acceso **per scelta**, trade2sync **in prova**, secondo distillamento Quant Guild a **cattura ampia**

**Stato trovato — verificato in MT5, non nel repo.**
- L'EA fade ha continuato a girare: da 36 a **80 trade chiusi in universo**, tutti a valore **zero**
  per la decisione del 27/08. Dopo il 27/08 **19 ingressi su 39 (49%)** sono entrati a mercato
  (rischio fino a 3,84×, RR fino a 1:0,04): la patch del 27/08 aveva sistemato i pendenti orfani,
  **non** il ramo a mercato.
- `analysis/ops/weekly_healthcheck.py` riportava *"Stadio 2: N valido = 80/200"* per un test
  **azzerato**. Corretto, insieme a due difetti: il blocco `silent` che la patch del 27/08 non aveva
  mai toccato (lo `str.replace` senza `assert` era fallito in silenzio) e `--stdout` sulla console
  cp1252. Report in [`docs/health/2026-09-15.md`](../esercizio/sorveglianza/report/2026-09-15.md).
- Il copier del mentore (magic 27050) **non ha mai operato** sul conto 7396683: il deploy su VPS non è
  andato a buon fine per problemi tecnici e di tempo. **Resta aperto.**

**Decisione 1 — il fade resta acceso, per una ragione precisa.** Scelta dell'utente: VPS già pagato,
e con l'holdout della famiglia bruciato **i trade live sono gli unici dati fuori campione** che il
fade avrà mai. Il campione è in realtà **due campioni, separabili ex-ante dal tipo di ordine**:

| | trade finora | misura | previsione già scritta il 27/08 |
|---|---|---|---|
| riempiti da pendente | ~46 | il fade onesto (variante SKIP) | E[R] fra −0,250 e −0,027 |
| entrati a mercato | ~36 | il ramo rotto (variante LIVE) | E[R] fra −0,319 e −0,204 |

Il secondo confronto verifica anche **il nostro modello del fill**, qualunque sia l'esito del primo.
Per questo l'EA **non si ripara**: i pendenti arriverebbero allo stesso ritmo e si perderebbe il
secondo test. Limite da dichiarare: una sola posizione per strumento, quindi un trade a mercato
aperto blocca i setup successivi e assottiglia il campione onesto.

⚠️ **Condizione**: la regola di valutazione va scritta **prima** di guardare gli esiti. **Nessuno ha
guardato equity o P&L** (utente, 2026-09-15; da parte mia nessun esito mai calcolato) → la finestra
pulita è ancora aperta. La rivalutazione è il **trial #3, l'ultimo** della famiglia: pre-registrazione
da scrivere.

**Decisione 2 — trade2sync in prova, non adottato.** Copier Telegram→MT5 interamente in cloud (niente
VPS, EA o terminale). Rischi: tiene una **sessione Telegram completa** e la **password master MT5**;
elimina il nostro gate anti-slippage e il registro dello scarto in pip; gestione dei messaggi
successivi non documentata; versione cloud uscita a maggio 2026. Prova: **un mese di Basic mensile**
($39,99) su **conto MT5 demo dedicato** (lo storico MT5 diventa il log autorevole e lo scarto lo
calcoliamo noi) e **account Telegram dedicato**. Criteri fissati prima: quota di segnali copiati su
quelli pubblicati · scarto in pip · gestione dei messaggi successivi · mappatura dei suffissi. Il
nostro `signal_copier` resta il piano B.

**Decisione 3 — Quant Guild: cattura ampia.** Principio dell'utente: nelle distillazioni **non si
cerca solo ciò che serve a quello che abbiamo** — sarebbe superficiale, non sappiamo quali strumenti
serviranno. L'output è un **catalogo** (definizione, domanda, assunzioni, limiti, stato nel repo,
rilevanza), dove la rilevanza **classifica e non esclude**. Perimetro: 248 video + 2 live; **8 già
distillati** (#14, #29, #31, #32, #41, #43, #44, #76); gruppo 1 (81 video, nucleo matematico)
distillato; gruppo 2 (calcolo stocastico e opzioni, ~45) **scaricato, non distillato ora**; gruppo 3
(programmazione) letto per strumenti; video personali e reaction esclusi.

**WIP**: `docs/VPS_COPIER_SETUP.md` tolto dal repo (resta sul disco, aggiunto a `.gitignore`).

---

## 2026-08-27 (2) — **Il fill fantasma**: il +0,31R del FADE e il −0,44R della continuazione sono lo **stesso artefatto con due segni**. Forward **azzerato**, i 36 trade contano **0**

> **La voce più importante del mese.** Non boccia una strategia: **invalida il modo in cui abbiamo
> misurato un'intera famiglia per due mesi**, in entrambe le direzioni.

### 1. Da dove è partito: un'osservazione dell'utente su un ordine live

L'utente ha notato un ordine GBPUSD aperto con **RR rovesciato, 3:1 invece di 1:3**. Verificando
tutti gli ingressi del forward in MT5:

| tipo di ordine | n | rischio reale / inteso | RR reale |
|---|---|---|---|
| `BUY_STOP` / `SELL_STOP` | 26 | **1,00×** | **1:3** — corretto |
| `BUY` / `SELL` a mercato | 17 | **1,3× – 4,0×** | da 1:2,1 fino a **1:0,00** |

**17 su 43 ingressi in universo (40%).** Esposizione aperta misurata **2,00% dell'equity** contro
l'1,00% da specifica. Causa in [`mql5/nxt_fade.mq5`](../esercizio/mql5/nxt_fade.mq5) (~430-450): se al momento
dell'arm il livello è già stato superato, l'EA rinuncia al pending ed entra **a mercato**, ma
mantiene SL/TP calcolati sull'entry **teorica** e il volume da `ComputeVolume(|entry - sl|)`.

Nei casi peggiori il TP risulta **già praticamente toccato** (1:0,00): una vincita quasi certa con
una perdita da 4R attaccata dietro. **Skew negativo che fabbrica un win-rate alto.** L'aritmetica
che l'utente ha messo in chiaro: a 1:3 il break-even è **25%**, a 3:1 rovesciato serve **75%**.

### 2. Perché succede: 6 ore di cecità obbligatoria

Lo swing di fine è un **frattale a K=5 barre per lato**: è noto solo alla **chiusura** della barra
`b+K`, quindi la prima barra azionabile è `b+K+1`. In quelle ~6 ore il prezzo fa **esattamente il
ritracciamento al 50% che vogliamo tradare**. Misurato: **il 46,1% dei setup ha il livello già
oltrepassato** quando abbiamo il diritto di guardarlo.

### 3. Il difetto NON è dell'EA: è del backtest

[`analysis/nxt/closure.py`](../magazzino/registro/codice/nxt/closure.py) concede il fill al prezzo `entry` ogni volta
che una barra successiva lo **tocca**. Se il prezzo è già oltre, il fill viene concesso
**comunque, al livello** — un prezzo che il mercato aveva lasciato indietro prima che potessimo
agire.

> **Non è look-ahead di INFORMAZIONE** (il pivot è confermato correttamente): **è look-ahead di
> PREZZO.** Si transa a un livello disponibile solo *prima* di poter agire.

Il ramo a mercato dell'EA è il **tentativo goffo di gestire un caso che il backtest cancellava**.
Il backtest si regala il fill migliore esattamente dove il live prende il peggiore.

### 4. La misura — [`analysis/nxt/entry_fill_audit.py`](../magazzino/registro/codice/nxt/entry_fill_audit.py)

E[R] in unità di rischio **inteso**, **intervallo su 4 convenzioni** (pess/opt × la barra di fill
può stoppare o no). Mai un punto: la terza convenzione vale più delle altre due insieme.

| variante | n | E[R] intervallo | BCa95 agli estremi |
|---|---|---|---|
| **BASE** — com'è oggi | 10.218 | **[+0,409 ; +0,521]** | [+0,373;+0,444] · [+0,484;+0,558] |
| **SKIP** — solo i riempibili | 5.506 | **[−0,250 ; −0,027]** | [−0,287;−0,209] · [−0,073;+0,017] |
| **LIMIT** — aspetta il ritorno al livello | 9.189 | **[−0,191 ; −0,039]** | [−0,222;−0,160] · [−0,075;−0,002] |
| **RECENTER** — a mercato, geometria ricentrata | 10.218 | [−0,241 ; −0,075] | |
| **LIVE** — quello che fa l'EA | 10.218 | **[−0,319 ; −0,204]** | |

Finestra comune 2020→ (i sei feed non partono insieme: FX dal 2012, indici e oro dal 2020):
**identici**. Non è un effetto di periodo.

**LIMIT è il maggiorante della famiglia ottenibile** — costruito apposta per dare alla strategia
la sua occasione: se il livello è già passato, metti un limit e aspetti che il prezzo torni, fill
esatto a `entry`, geometria 1:3 intatta, finestra più generosa della spec. **Negativo in tutte e
quattro le convenzioni.**

**La corroborazione decisiva**: BASE è positivo in **15 anni su 15** e **6 asset su 6**; SKIP è
positivo in **0 su 15** e **0 su 6**. Un edge presente in ogni singolo anno e ogni singolo
strumento, che sparisce togliendo i fill non ottenibili, è **meccanico** — nessuna anomalia di
mercato rende lo stesso ammontare nel 2013 e nel 2020, su FX e su indici.

### 5. Il riesame del 2026-08-14 — [`analysis/nxt/excursion_recheck.py`](../magazzino/registro/codice/nxt/excursion_recheck.py)

`excursion.py` usa **lo stesso identico fill** nel braccio reale, ma il suo controllo random entra a
`C[k]`, la chiusura di una barra: **un prezzo sempre disponibile**. Il fantasma sta da un solo lato
del confronto. Seconda asimmetria indipendente: il reale cammina da `j = f` (la barra di fill può
stopparlo col range **pre-ingresso**), il random da `k+1`.

| | R terminale | gap vs random a convenzione omogenea |
|---|---|---|
| **BASE** (riproduce il −0,405 registrato) | **−0,410** [−0,484; −0,332] | −0,316 |
| **SKIP** (solo fill ottenibili) | **−0,056** [−0,177; +0,072] | **+0,038** |
| **SKIP+SYM** (entrambe le asimmetrie tolte) | **−0,006** [−0,137; +0,130] | **−0,027** |

R terminale dei fill **non ottenibili**: **−0,824**. Dei fill **ottenibili**: **−0,056**.

> **La lettura (2) del 14/08 è falsificata.** *"L'entrata distrugge ~0,4R rispetto alla moneta, è
> alpha negativo misurato"*: no. Con fill ottenibili l'entrata è **indistinguibile dal random**.

> **La lettura (3) è falsificata, ed è la più grave.** Il 14/08 presentava come *"due misure
> indipendenti"* il −0,4R della continuazione e il +0,35R del fade. **Non sono indipendenti: sono lo
> stesso artefatto visto dai due lati.** Il fade vende al livello dove la continuazione compra, quindi
> il fill non ottenibile che penalizza l'una avvantaggia l'altra **per costruzione**. Invertire la
> posizione inverte il segno del fantasma — non scopre un edge.

### 6. La sintesi

> Continuazione **−0,44R** (NO-GO 2026-07-17) e fade **+0,31R** (LEAD) sono **lo stesso fantasma con
> due segni opposti**. Sotto, con fill ottenibili, ci sono **zero e zero**.

Ne consegue che anche il NO-GO del 17/07 era **troppo pessimista**, per lo stesso motivo per cui il
LEAD era troppo ottimista. Non è che avevamo un edge e l'abbiamo perso: **non abbiamo mai misurato
l'entrata**, in nessuna delle due direzioni.

### 7. Decisioni dell'utente (2026-08-27)

1. **Forward AZZERATO.** Non "fermato per via del backtest": l'EA **non stava eseguendo la strategia
   pre-registrata sul 40% dei trade** — il ramo a mercato viola simultaneamente i tre parametri
   congelati del §2 (SL 1R, TP 3R, R=28,6%). È il caso previsto dal
   [§4.3 della pre-registrazione](../magazzino/registro/documenti/NXT_FADE_FORWARD_PREREGISTRATION.md): *"qualunque modifica
   azzera il test e ne apre uno nuovo"*. **Vincolo speculare**: riparare l'EA e proseguire lo stesso
   contatore di Stadio 1 è **vietato dalla stessa clausola**.
2. **I 36 trade contano 0.** Non entrano in nessun verdetto. Lo Stadio 1 non esiste più.
3. **Trial annullato.**
4. **La famiglia si chiama FADE**, non NXT: il forward live era a tutti gli effetti solo fade.
   ⚠️ **Il rinominare non azzera il contatore**: il fade è nato **invertendo** la continuazione sugli
   stessi dati, stesso albero di ricerca. Restano **2 trial su 3** e l'**holdout già aperto**.

### 8. Contabilità e cosa resta aperto

**Trial consumati: 0.** Entrambi gli audit sono verifiche di integrità dell'esecuzione
([`LIFECYCLE §3`](../motore/metodo/STRATEGY_LIFECYCLE.md), riga *"modellazione più realistica di
costi/slippage/esecuzione → No"*), stessa classificazione che il 14/08 si era già dato.
⚠️ **Clausola sospensiva**: nel momento in cui una variante venisse **scelta** per proseguire
("mettiamo il LIMIT nell'EA"), quello sarebbe un cambio di regola dopo aver visto l'esito →
**trial #3, l'ultimo del budget**.

**Non rimisurato, e va detto**: (a) il confronto **oracolo/MFE** del 14/08 (+1,709 vs +3,149) usa lo
stesso braccio reale contaminato — l'ho falsificato solo sull'R terminale; (b) **né +0,354 né
+0,308 sono verificati sotto una convenzione unica** — quattro motori (`backtest.py`, `closure.py`,
`weekend.py`, `entry_fill_audit.py`) implementano quattro convenzioni diverse sullo stop; (c) l'EA
gira ancora e continua a produrre trade che non contano.

**Debito di protocollo aggiornato** (vedi [`BACKLOG_RICERCA §E`](BACKLOG_RICERCA.md)): serve
**una** primitiva `resolve_trade()` in `core/`, con la convenzione sulla barra di fill e sul gap
oltre lo stop come **parametri espliciti**. La quadrupla reimplementazione è precisamente il
meccanismo che ha generato questa ambiguità.

**Metodo che ha funzionato, e va ripetuto**: la misura è stata sottoposta al
[`quant-gatekeeper`](../.claude/agents/quant-gatekeeper.md) **prima** di essere registrata. Ha emesso
**BLOCCA** con 4 bloccanti — fill del gap oltre lo stop non modellato, asimmetria intrabar sulla
barra di fill, look-ahead residuo di una barra, copertura confondata col periodo. Tutti e quattro
fondati, tutti riparati. La **direzione** ha retto; la **magnitudo** no: la prima stesura diceva
−0,246R, il valore onesto è un intervallo che arriva a −0,027.

**Link:** [`analysis/nxt/entry_fill_audit.py`](../magazzino/registro/codice/nxt/entry_fill_audit.py) ·
[`analysis/nxt/excursion_recheck.py`](../magazzino/registro/codice/nxt/excursion_recheck.py) ·
[`docs/NXT_FADE_FORWARD_PREREGISTRATION.md`](../magazzino/registro/documenti/NXT_FADE_FORWARD_PREREGISTRATION.md) §11

---

## 2026-08-27 — **ORB spento** (A3 chiusa in F1) · e il difetto che teneva **US500 congelato da 27 giorni**

### 1. ORB: spento dall'utente, A3 chiusa

Verificato in MT5: **zero posizioni, zero pendenti** con magic 26052, ultimo ordine 2026-08-25
20:33. Chiusura pulita. La scelta F1/F2 di [`BACKLOG_RICERCA §F`](BACKLOG_RICERCA.md) si
risolve in **F1 — lasciare chiuso**, per una via diversa da quella scritta: non *"non lo avviamo"*
ma **"era acceso a nostra insaputa e lo spegniamo"**. Razionale invariato: famiglia **NO-GO su
14,5 anni** (NAS100 −0,056, SPX500 −0,137), **holdout gia' bruciato**, e la domanda che il forward
doveva risolvere ha ricevuto il 2026-08-14 una risposta piu' economica (lo stesso salto pre/post-2020
compare **col segno opposto** su una strategia scorrelata).

**I 10 trade chiusi non vengono letti, ed e' una scelta.** Il forward non era pre-registrato: non ha
regola di stop, quindi non c'e' optional stopping da violare — ma non c'e' nemmeno nulla da
imparare. **n=10 non ha potere contro un verdetto su 14,5 anni**; se il P&L fosse positivo
produrrebbe solo pressione a riaprire una famiglia con l'holdout esaurito. Il numero non e' stato
calcolato. Le **condizioni di riapertura** (Cimbali vs Siento, con predizioni divergenti su
lato/epoca/ora/calendario) restano in `§F` e sono l'unica porta.

### 2. Il difetto trovato mentre si spegneva l'ORB: **un riavvio dell'EA congela lo strumento**

**Come e' emerso.** L'utente ha cancellato a mano un pendente US500 fermo dal 2026-07-31 per vedere
se lo strumento si sbloccava: **si e' sbloccato**, l'EA ha piazzato un nuovo ordine tre minuti dopo.
Non era una stranezza: era il sintomo.

**Il meccanismo, verificato nel sorgente.** In [`mql5/nxt_fade.mq5`](../esercizio/mql5/nxt_fade.mq5) la scadenza
del pending (**48 barre H1**, parametro CONGELATO della pre-registrazione) si calcola da
`g_pending_swingend`, una variabile che **vive solo in RAM** e che `OnInit()` **non ripristinava**.
Dopo ogni riavvio — ricompilazione, restart del terminale, **spostamento sul VPS Windows** — tornava
a `0`. La catena:

1. `iBarShift(symbol, H1, 1970-01-01)` ritorna **−1**;
2. la condizione `-1 > 48` e' **falsa** -> il pending orfano **non scade mai**;
3. la riga successiva e' `return;  // un solo setup attivo per volta` -> **nessun nuovo setup viene
   mai armato su quel simbolo**.

Un solo ordine non riempito, dopo un riavvio, **spegne lo strumento in modo permanente e silenzioso**.

**Impatto misurato sul forward in corso.**

| strumento | congelato da | a | durata | effetto |
|---|---|---|---|---|
| **US500** | 2026-07-31 20:00 | 2026-08-27 13:57 (sblocco manuale) | **27 giorni** | 0 trade: **non erano segnali mancanti, era lo strumento spento** |
| **XAUUSD.cyr** | 2026-08-21 04:00 | **tuttora** | **6 giorni** | pendente vivo adesso, oro fermo |

**Cosa NON tocca.** I riempimenti avvenuti restano dentro la finestra: su 72 ordini riempiti in
universo, attesa **mediana 0,0h**, solo 3 oltre le 24h di calendario e tutti spiegati dal weekend
(le 48 sono **barre**, non ore). Il difetto **sottrae** trade, non ne aggiunge di spuri: colpisce
**breadth e composizione**, non i valori di R gia' raccolti. **N valido resta 36/50.**

**Aggravante di metodo.** Il difetto si attiva **quando interveniamo** — ogni nostra riparazione
(il riaggancio `.r` del 12-13/08, il trasloco sul VPS) creava un orfano. Il caveat di composizione
gia' in prereg §9 va quindi letto piu' duro: la copertura non e' solo disomogenea, e' **correlata
alle nostre manutenzioni**.

**La correzione** (`mql5/nxt_fade.mq5`, 2026-08-27): `OnInit()` ricostruisce `g_pending_swingend`
dall'ordine vivo usando `ORDER_TIME_SETUP` come proxy dello swing (scarto <= 1-2 barre su 48, mai in
difetto); e il test di scadenza tratta `age < 0` come **scaduto**, mai come *"tienilo per sempre"*.
Richiede **ricompilazione in MetaEditor e riattacco dell'EA**.

**Trial consumati: zero.** Spegnere un forward su famiglia NO-GO non e' una modifica di regole; la
correzione dell'EA e' un **bug fix** che riporta l'esecuzione **dentro** la spec congelata invece di
allontanarla ([`LIFECYCLE §3`](../motore/metodo/STRATEGY_LIFECYCLE.md)).

### 3. Anche il mio health-check leggeva una fonte parziale

`weekly_healthcheck.py` usava solo `history_orders_get()`, che **non vede i pendenti vivi**: US500
risultava *"in universo ma senza alcun ordine"* mentre ne aveva uno attivo. Ora conta anche
`orders_get()`/`positions_get()`, calcola la breadth includendoli e **segnala i pendenti fermi da
oltre 3 giorni** — che e' esattamente la firma di questo difetto. **Breadth corretta: 6/6.**

**Link:** [`docs/health/2026-08-27.md`](../esercizio/sorveglianza/report/2026-08-27.md) ·
[`docs/NXT_FADE_FORWARD_PREREGISTRATION.md`](../magazzino/registro/documenti/NXT_FADE_FORWARD_PREREGISTRATION.md) §10 ·
[`docs/BACKLOG_RICERCA.md`](BACKLOG_RICERCA.md) §A2/§A3/§F

---

## 2026-08-24 — Bucket A verificato voce per voce. Il forward FADE **gira ma il campione è contaminato**; il test mentore era **già superato**; il forward ORB **non esiste**

**Origine.** Dopo aver scoperto il 23/08 che il forward ORB era citato come "in corso" senza essere
mai stato implementato, ho verificato **uno per uno** gli altri binari del bucket A invece di
fidarmi del registro. Due voci su sei erano descritte male, in direzioni opposte.

**A4 — segnali mentore: era GIÀ CHIUSA e SUPERATA.** Il mio backlog diceva *"da verificare se il
forward è partito"*. Falso: il test OOS pre-registrato è stato **eseguito e superato il 2026-08-07**
(131 segnali 15/06→07/08, win-rate 63,0% vs 35,0% del lato casuale, differenza appaiata +0,277
BCa95 [+0,193; +0,353], E[R] +0,194 BCa95 [+0,079; +0,289]). È il **primo verdetto positivo su un
test pre-registrato** del workspace.

**A2 — forward FADE: gira davvero, ma il campione non è pulito.** Health-check eseguito
([review](../magazzino/registro/referti/forward-fade-healthcheck-2026-08-24.md)). **N valido 29/50** allo Stadio 1,
breadth 4/6. Quattro difetti, tutti di **esecuzione**, nessuno di strategia → per
[§3](../motore/metodo/STRATEGY_LIFECYCLE.md) **non consumano trial**:

1. **197 ordini non inviati** fra il 2 e il 21 agosto — `[nxt_fade] <SIMBOLO> arm fallito, err=4756`,
   su chart a **nome semplice** (`EURUSD`, `USDJPY`, `GBPUSD`) mentre il conto negozia i simboli
   **con suffisso** (`.r`), a cadenza **oraria esatta**. EURUSD ha **1 ordine storico contro 64
   tentativi falliti**. È la **recidiva del bug che ha generato lo script stesso** (tre settimane su
   simboli non negoziabili, agosto). Effetto: il campione perde in modo **sistematico** i segnali dei
   **major FX**, cioè — per il lead del playground — proprio il gruppo con l'aspettativa peggiore →
   il campione superstite è spostato verso gli strumenti **più volatili**, che è la direzione che
   **gonfia** l'E[R].
2. **Strumenti fuori universo**: BTCUSD (7 ordini, 2 chiusi) ed EURGBP.r (2). Esclusi dal conteggio,
   ma continuano a generare ordini e consumare margine.
3. **Dropout per margine non casuale**: 8 su 92 (8,7%), `deleted [no money]`. Colpisce i setup con lo
   **stop più stretto** (a rischio costante = volume maggiore = margine maggiore), che sono anche
   quelli col miglior payoff potenziale.
4. **Rischio fuori specifica**: GBPUSD.r a **0,63% contro 0,25%** atteso. Multipli di R non
   confrontabili fra loro.

**Non guardato di proposito: il P&L.** La regola di stop è **N e data**, mai il cumulato: guardarlo
adesso sarebbe optional stopping.

**Decisione aperta (dell'utente).** Riparare è obbligatorio e gratuito in termini di trial. Resta da
scegliere cosa fare dei **29 trade già raccolti**: tenerli e dichiarare la contaminazione nel report
finale, oppure **azzerare lo Stadio 1** e ripartire pulito (~30 trade e ~un mese di costo).
La seconda è quella coerente col protocollo — il forward è l'**unica fonte rinnovabile di dati
puliti** ([§2](../motore/metodo/STRATEGY_LIFECYCLE.md)) — ma non la decido io.

**C2 non è più una decisione.** *"Reinserire BTCUSD nel FADE?"* era formulata come scelta aperta:
sta **già operando fuori universo**. Non c'è da decidere, c'è da staccare l'EA.

**Debito confermato, secondo caso in due giorni.** Lo strumento esisteva e ha trovato tutto in dieci
secondi — **ma nessuno lo eseguiva**. Come per l'ORB, il problema non è la mancanza dello strumento:
è che **lo stato reale dei binari non è osservabile senza cercarlo a mano**. Minimo indispensabile:
health-check **settimanale**, con output datato e versionato, così che N e anomalie abbiano una serie
storica invece di una fotografia.

---

## 2026-08-22 — Funnel Chart Fanatics **chiuso**: 45 video letti per intero, **zero strategie importabili**, cinque caselle vuote identificate, quattro conferme esterne del lead playground. Nessuna pre-registrazione nuova.

**Cosa è stato fatto.** Tutti i **45 video** del canale (74,7 h, ~608.000 parole) sono stati letti
**per intero, uno alla volta**, senza compressione automatica — la scelta di metodo presa il
2026-08-17 dopo che il compressore lessicale aveva perso 4 regole numeriche su 5 su una trascrizione
reale. Schede per video in
[`_triage/blocco-A1/A2/B1/B2/C1/C2/C3/C4/D.md`](../magazzino/fonti/sorgenti/insight_da_yt/_triage/),
consuntivo in [`_triage/SINTESI.md`](../magazzino/fonti/sorgenti/insight_da_yt/_triage/SINTESI.md),
riga di registro in [`_INTAKE.md`](_INTAKE.md).

**Esito complessivo.** **Nessun candidato nuovo.** Ripartizione: **19** video in famiglie già
falsificate (livelli/zone, FVG, order block, sweep, Fibonacci, numeri tondi, VWAP/POC, ORB,
stagionalità), **12** non testabili con i nostri dati (order flow = tick + book; oppure universo
small cap USA), **11** reference (metodo, rischio, contesto), **1** già testato → NULL (Okala
80/20 → round grid), **2** già distillati.

**CINQUE OGGETTI NUOVI — identificati, non proposti.**
1. **Condizione di STRUTTURA sull'estensione estrema.** Due fonti indipendenti — Marius Stamatiou
   (+291% alle US Investing Championships) e Kyle Williams (7 M$ verificati) — concordano, senza
   essersi mai parlate, che **conta la forma più dell'ampiezza**: pochi grandi movimenti con
   **range in espansione** e **volume in espansione** si invertono; tanti piccoli movimenti con
   volume calante no. Entrambe aggiungono una **finestra di invalidazione temporale** (2 giorni /
   3 tentativi). **Misurabile sui nostri dati** — servono solo range e volume — e specifica il
   candidato "estensione estrema → inversione" che avevamo dal blocco A.
2. **Le due spec mancanti di Kichev**, emerse solo dalla lettura integrale: *breakout = espansione
   di volatilità* (~2x la media delle ultime 5) con **uscita a tempo** 2-5 giorni; *mean reversion
   = scostamento dalla media a 5 giorni* con uscita a tempo 1-4 giorni. La seconda è la **forma
   canonica del nostro lead FADE**, scritta da una fonte esterna **prima** che la trovassimo — cioè
   esattamente ciò che serve per ri-pre-registrare una regola data-derived.
3. **La domanda conferma-sì / conferma-no sul FADE.** Kichev è l'unica voce del funnel, contro
   sette, a dire di **non** aspettare la conferma su una mean reversion. Non è una famiglia nuova:
   è una **variante di esecuzione** su un lead già in forward test.
4. **Casella vuota LVN, verificata nel codice.** `analysis/level_research/detectors.py:107-148` +
   `VOLUME_CONCEPTS = ["poc","vwap","avwap"]`: la ricerca v2 (48 celle, NULL) ha testato i nodi ad
   **alto** volume (POC/VAH/VAL). I **low volume node non sono mai stati testati**, e non sono una
   variante ma **l'ipotesi complementare con meccanismo opposto**. Tre fonti indipendenti (Carmine
   Rosato, Fabio Valentini, Yush).
5. **Casella vuota trend line inclinate.** I 384 trial hanno testato **solo livelli orizzontali**.
   3 fonti ci costruiscono sopra il metodo; **1 (Ariel) le rifiuta con la nostra stessa
   motivazione** — l'ambiguità del tracciamento. Buco reale, prior basso.

**DUE PORTE CHE RESTANO CHIUSE — deciso adesso.**
- **Livelli condizionati** (a un evento macro in calendario, al regime, alla struttura di timeframe
  alto): 3 fonti lo sostengono. **Non si riapre**: condizionare moltiplica lo spazio di ricerca su
  una famiglia con **384 trial di NULL**, e il calendario macro è il posto **più pubblico e più
  affollato** del mercato, cioè l'opposto del playground. Serve evidenza esterna **quantitativa**;
  aneddoti scelti a posteriori non lo sono.
- **ORB.** Andrea Cimbali afferma che *"funziona da 20 anni"* sugli indici USA — **esattamente** il
  nostro filone (`analysis/opening_range/`, apertura cash 09:30 ET, M5, 14,5 anni, NAS100/SPX500 →
  NO-GO). Non riapre nulla: nessun campione, nessun baseline, e lui lo opera **con l'order flow
  sopra**, dichiarandolo (*"non ho bisogno di aspettare il breakout"*). **Ma il suo razionale
  economico** — flusso strutturale d'acquisto sugli indici + market maker obbligati a fornire
  liquidità — **va allegato al forward ORB già in corso** come ipotesi dichiarata, a costo zero: se
  il forward risulta positivo sappiamo *perché* potrebbe esserlo; se negativo abbiamo falsificato
  anche il meccanismo, non solo il pattern.

**QUATTRO CONFERME ESTERNE INDIPENDENTI DEL LEAD PLAYGROUND** (nostro ρ = +0,857, p=0,006): Kichev
(classifica per liquidità decrescente: forex → commodities → small cap → crypto), Desi Trades
(*"funziona solo nei pochi mesi in cui il VIX è alto"*), Carmine Rosato (*"opero dove non c'è molta
liquidità, è lì che sta l'edge"*), Fabio Valentini — **top 3 Robbins Cup, +500%/12 mesi** — (*"il
breakout fallisce dentro la balance area e funziona fuori"*). Quattro vocabolari diversi, **una sola
forma**. ⚠️ Nessuna delle quattro è evidenza statistica: **spostano il prior, non i dati**. La
nostra resta l'unica con un numero.

**LE FONTI CONVERGONO SUL FADE, MAI SULLA CONTINUAZIONE.** Quattro fonti descrivono meccanismi che
coincidono con la direzione che abbiamo misurato **+0,31R**. L'unica che descrive la continuazione
(Omar / MBB Trader, 30 M$ di funding dichiarato) descrive **livello per livello — 0,62 / 0,705 /
0,79** — la strategia che abbiamo pre-registrato e misurato a **−0,44R** su 6 asset e 14 anni, con
win rate **13,3%** contro il 60-70% dichiarato dalla fonte originale.

**DISTRIBUZIONE DEI CLAIM** (raccolta prevista dal mandato d'intake, ora completa). I claim alti
(>80%, 85-90%, 74%, 70-80%, 65-70%) **non sono mai accompagnati** da campione, periodo, baseline o
taglia del rischio. I claim bassi spesso lo sono: Trader Mayne *"sono fortunato se ne vinco metà"*
con minimo 2:1 come vincolo d'ingresso; Z *"l'élite sta fra 50 e 55%"*; Desi **65% con 5-6 perdite
di fila più volte l'anno**; Carmine **30-33% con R:R 7-8:1 e rischio fisso** — l'unico caso in cui i
tre numeri necessari a verificare il conto sono pubblicati insieme. **Quattro su quattro dei claim
alti che abbiamo potuto misurare sono collassati** (60-70%→13,3%; 80-90%→~53%; 90%→~20%;
65-70%→NULL). Correlazione netta e riutilizzabile: **onestà statistica e qualità del razionale
economico vanno insieme.**

**CORREZIONE a un conteggio intermedio.** La convergenza "stop largo" registrata nei consuntivi B2
e C2 vale **2-3 fonti indipendenti, non 5-6**: tre delle occorrenze erano trader di **opzioni** che
descrivevano la **stessa** causa — la non-linearità del premio (delta + gamma + IV), spiegata nel
corso di Usman Ashraf — non tre osservazioni distinte. Il fatto resta coerente col nostro **12,7%
di stop NXT che aprono oltre il livello**, ma non ha il peso che sembrava avere sommando fonti con
causa comune.

**Nota trasversale sul formato.** Le 6 sessioni **in diretta** (~216.000 parole, il 36% del corpus)
**non hanno prodotto una sola regola** che non fosse già enunciata sulla lavagna prima
dell'apertura. La diretta mostra esecuzione e gestione, mai la formazione di una regola — che per un
processo dove le regole si scrivono **prima** di vedere i dati è la parte meno informativa in
assoluto.

**BUDGET E CHIUSURA.** Nessuna pre-registrazione nuova aperta. Il tetto di **1** previsto dal piano
di lettura resta speso dal playground; il budget esterno trimestrale resta a **2 di 2-3**.
**Il funnel è chiuso**: non si riparte su altri canali prima che i binari attivi (FADE forward, ORB
forward, copier, PAC) producano un verdetto. La prossima decisione — quali binari paralleli
configurare o avviare — è **da prendere insieme**, non implicita in questa voce.

---

## 2026-08-17 — Fonte "algo senza codice" (StrategyQuant X): **1 tassello distillato, metodo rifiutato**. Colmato il buco post-capitale del ciclo di vita.

**Fonte.** *Noel T.*, portafoglio di ~150 algoritmi costruiti con **StrategyQuant X** senza scrivere
codice — di fatto una **demo del software**. Grezzo in
[`insight_da_yt/noel_t_strategyquant_no-code_algo_2026-08-17.md`](../magazzino/fonti/sorgenti/insight_da_yt/),
triage in [`_INTAKE.md`](_INTAKE.md). Statistiche dichiarate (≈$1M di profitti)
**non entrate nel prior**, come da mandato.

**DISTILLATO — il buco che colma (l'unico tassello).** Il nostro
[STRATEGY_LIFECYCLE.md](../motore/metodo/STRATEGY_LIFECYCLE.md) copriva **solo nascita e morte prima del
capitale**: il loop finiva al verdetto e non diceva nulla su *cosa fare con una strategia già
operativa che peggiora*. Serve **adesso** (fade in forward, copier mentore verso il live) → nuovo
**§8bis: ritiro, incubazione, riattivazione**.

**Adattamento obbligatorio, non copia.** Il trigger della fonte è discrezionale — *"se perde per
qualche mese, riduci o spegni"* — ed è **optional stopping applicato al capitale**: la performance
di qualunque edge reale è rumorosa, quindi un criterio a sensazione spegne **sistematicamente dopo
il drawdown, cioè al minimo**, e riaccende dopo il recupero. Sostituito con una soglia **dichiarata
nella pre-registrazione prima del capitale**, ancorata al **percentile del maxDD della simulazione
Monte Carlo**: si ritira quando la strategia **esce dalla distribuzione attesa**, non quando "va
male". Stati: LIVE → INCUBAZIONE (gira in simulazione, continua a raccogliere dati) → rientro con
criterio dichiarato, oppure RITIRATA definitiva alla **seconda** uscita. Ritiro **immediato senza
incubazione** per razionale falsificato o difetto metodologico. **Vietato ritarare in incubazione**:
sarebbe p-hacking col capitale già in gioco.

**RIFIUTATO — il metodo.** Generare milioni di combinazioni e filtrare da **10.000 candidati a ~25**
è **mass data mining senza deflazione**. Il conto che lo mostra: con una catena di filtri di
stringenza plausibile (~0,25% di falsi passaggi complessivi) **il puro rumore produrrebbe ~25
sopravvissuti su 10.000** — cioè esattamente il numero osservato. Non dimostra che le sue strategie
siano rumore; dimostra che **il numero di superstiti, da solo, non porta informazione** se non si
conosce il tasso di falso positivo. Il flusso descritto ha OOS singolo + reshuffle e **nessun
controllo di molteplicità** (né DSR né PBO).

**CORREZIONE TECNICA** → [04_quant_metodologia §2b](../magazzino/fondamenti_tecnici/04_quant_metodologia/principles.md):
il "**Monte Carlo di robustezza**" che **rimescola l'ordine dei trade** conserva media, varianza e
ogni momento, e cambia solo il **percorso**. Misura la distribuzione del **maxDD** — utile per il
sizing e per le soglie di ritiro — e **non può rilevare l'overfitting**: se i trade sono il prodotto
di una selezione overfittata, riordinarli restituisce le stesse statistiche. Distinzione da tenere
ferma se mai valutassimo uno di questi tool.

**Strategie mostrate: SCARTATE entrambe.** *"Gold Rush"* (compra oro il giovedì) è
**calendario/stagionalità**, famiglia già **NO-GO** (TOM 2026-07-08, anomalia decaduta). La *"S&P
mean reversion"* (sopra SMA200, RSI(2)<20 in entrata, RSI>70 in uscita) è la **RSI(2) di Larry
Connors**, pubblicata intorno al 2008 e fra le più data-minate del retail — presentata come scoperta
del software; è **long-only su indice in una finestra rialzista**, cioè lo stesso **beta-trap** che
ha refutato il router momentum+MR. **Nessuna pre-registrazione**: il budget esterno resta a **2 di
2-3** usate nel trimestre.

**Tool: non adottato.** Il nostro collo di bottiglia non è "non sappiamo programmare" — abbiamo già
lo stack di validazione. SQX darebbe **ricerca di massa**, che è precisamente ciò che la nostra
dottrina evita, e senza le metriche che la renderebbero legittima.

---

## 2026-08-14 (3) — Rischio weekend sul fade: la regola "venerdì chiudo i profit" è **irrilevante**. Ma il fill dello stop era ottimista: E[R] **+0,354 → +0,308**

**Origine.** Domanda dell'utente: la sua regola manuale — *venerdì sera chiudo le posizioni in
profitto e lascio aperte solo quelle in perdita* — era mai stata analizzata sul fade? **No, mai**:
nessuna gestione weekend esiste nei motori, nella spec o nell'EA. Misurata con
[`analysis/nxt/weekend.py`](../magazzino/registro/codice/nxt/weekend.py). Diagnostica di esecuzione, **non** una variante
di strategia → **non consuma trial** ([STRATEGY_LIFECYCLE §3](../motore/metodo/STRATEGY_LIFECYCLE.md)).
Riproduzione validata: n=10.290 ed E[R] assunto **+0,355** contro il +0,354 pre-registrato.

**1. Il fade quasi non vive nel weekend.** Holding **mediano 5 barre H1** (cinque ore); solo il
**10,5%** dei trade attraversa un fine settimana. Il `MAX_HOLD` di 20 giorni è un **tetto**, non il
comportamento tipico.

**2. I gap del weekend non sono avversi** (in R, col segno della posizione):

| | n | media | mediana | BCa95 | P(gap<0) |
|---|---|---|---|---|---|
| tutti | 1.123 | **−0,008R** | 0,000 | **[−0,063, +0,046]** | 49,0% |
| in profitto il venerdì | 872 | −0,043R | −0,004 | [−0,102, +0,018] | 51,0% |
| in perdita il venerdì | 251 | +0,113R | +0,005 | [−0,033, +0,254] | 41,8% |

Il gap medio è **indistinguibile da zero**. La separazione profitto/perdita *sembra* dare ragione
alla regola, ma **nessuna delle due CI esclude lo zero** e il pattern è un **artefatto di
condizionamento**: selezionare "le posizioni in profitto adesso" seleziona quelle già mosse a
favore, e qualunque componente di ritorno alla media — o solo rumore — produce restituzione
parziale. **Si vedrebbe identico condizionando su un martedì: non è un effetto del weekend.**

**3. Verdetto sulla regola: irrilevante in aspettativa, controproducente se implementata.**
Beneficio descrittivo: evitare −37,1R sui vincenti + tenere +28,3R sui perdenti su 10.290 trade =
**+0,0036R per trade, ~1% dell'E[R]**, dentro CI che includono zero. Riaprire 872 posizioni allo
spread della strategia (~0,058R a giro, dallo stress 1×/3× già in repo) costerebbe **~50R contro
~37R di beneficio**. Ed è **strutturalmente rovesciata**: col BE a +2R un vincente ha già lo stop a
pareggio (rischio weekend ~nullo) mentre un perdente ha 1R pieno esposto → la regola **chiude ciò
che rischia meno e tiene ciò che rischia di più**, firma della *disposition effect*. Se la
preoccupazione è il gap non copribile, la risposta coerente è "chiudo **tutto** il venerdì", non
"chiudo i vincenti". **Ambito**: vale per QUESTA strategia (H1, mediana 5 ore, BE 2R, 6 strumenti
liquidi); non si trasferisce a una strategia che tiene davvero per settimane.

**4. IL PROBLEMA VERO, trovato altrove — correzione di un numero pre-registrato.** Il backtest
assume che lo stop si riempia **esattamente** al livello. Nella realtà il **12,7% degli stop apre
già oltre**: fill vero **−1,288R** contro **−0,752R** assunto (scarto −0,537R su quelli).
→ **E[R] del fade: +0,355 → +0,308** (−0,047R, **taglio del 13%** sul numero pre-registrato).
Ma solo il **4,8%** di quei salti avviene dopo un weekend: **il gap-attraverso-lo-stop è per il 95%
un fenomeno infrasettimanale.** La preoccupazione era sul posto sbagliato.
È un **fix di modellazione dell'esecuzione**, non una ritaratura: non consuma trial, e può solo
peggiorare. **Il verdetto non cambia** (resta LEAD, resta positivo), ma **stringe il margine dello
Stadio 2**, che richiede lower bound BCa > 0. Il forward va confrontato con **+0,31R, non +0,35R**.

**5. Varianza sì, aspettativa no.** Un gap oltre **0,5R nel 26,9%** dei weekend e oltre **1R nel
10,3%** — un weekend su dieci il salto supera l'intero stop. Rileva per il **daily drawdown** di una
prop, non per l'expectancy.

**6. Corretto un assunto operativo.** [PROP_FIRM_CRITERIA §1.3](../esercizio/prop/PROP_FIRM_CRITERIA.md)
classificava il fade come **swing** per via del cap a 20 giorni: la distribuzione reale dice mediana
5 ore e 10,5% di trade con weekend. Il criterio "holding weekend consentito" **resta valido ma pesa
molto meno** — una firm che obbliga a chiudere il venerdì amputerebbe ~1 trade su 10, non la
strategia. **Il forward in corso non è stato toccato**: nessun cambio di regola in corsa.

---

## 2026-08-14 (2) — Trend Donchian: coda aperta **NO-GO** · **playground = LEAD** (il campo era sbagliato)

**Decisione.** Fonte esterna *Pavel Kichev*, pre-registrata in
[docs/TREND_EXIT_PLAYGROUND_PREREGISTRATION.md](../magazzino/registro/documenti/TREND_EXIT_PLAYGROUND_PREREGISTRATION.md),
motori [`analysis/trend/`](../magazzino/registro/codice/trend/), verdetto
[docs/reviews/trend-exit-playground-2026-08-14.md](../magazzino/registro/referti/trend-exit-playground-2026-08-14.md).
Due domande in un solo esperimento: **Q1** la coda aperta (domanda dell'utente), **Q2** il claim
"l'edge retail vive sugli asset meno liquidi e più volatili".

**Dati nuovi (asset riusabile).** Feed **omogeneo** Dukascopy D1, **27 strumenti su 8 gruppi**:
per la prima volta nel workspace entrano **bond, energia, agricoli e metalli industriali** — il buco
che la pre-registrazione TSMOM aveva dichiarato ("USD-pesante, senza bond né commodities").

**Q1 — coda aperta: NO-GO.** Quattro uscite sulle **identiche** entrate, 3 lookback:

| lookback | **E1 trail SMA10** | E2 stop1R/3R | **E3 uscita a 20g** | E1 vs random |
|---|---|---|---|---|
| 50 | +0,015 | +0,067 | **+0,131** | −0,004 [−0,107, +0,098] |
| **100** | **−0,038** | +0,045 | **+0,110** | −0,076 [−0,202, +0,053] |
| 200 | −0,024 | +0,057 | **+0,137** | −0,125 [−0,269, +0,021] |

**Il trail è l'uscita peggiore o quasi in tutte e tre; l'uscita a tempo — la più stupida possibile —
è la migliore in tutte e tre.** A lookback 100 la differenza appaiata **E1 − E3 = −0,147, BCa95
[−0,285, −0,014]**. E1 non batte il random in nessuna variante → **kill-switch pre-registrato**.
Anni positivi 6/15; a 3× costi −0,100. **La risposta alla domanda sul trail non dipende dall'edge
dell'entrata**: il confronto è appaiato sugli stessi ingressi.

**W3 — il "post-2020" si ripresenta, COL SEGNO OPPOSTO.** pre-2020 E[R] +0,078 (vs random +0,010,
nulla); post-2020 **−0,208**, vs random **−0,323 [−0,487, −0,157]**. L'ORB era *negativo pre-2020 e
positivo post*; questo è *piatto pre-2020 e peggio del random post*. Due breakout della stessa
famiglia che si spezzano in **direzioni opposte alla stessa data** sono più coerenti con **due
estrazioni di rumore** che con una rottura di microstruttura → sposta il prior e **rafforza la
scelta di lasciar correre il forward ORB**, unico modo di risolverlo.

**Q2 — playground: SUPPORTATO → LEAD.** Spearman(vol di gruppo, E[R] di gruppo), n=8:
**ρ = +0,857, p = 0,0060**. Ordinamento: fx_cross −0,52 · fx_major −0,40 · index −0,12 · agri +0,24 ·
energy +0,40 · metal +0,46 · crypto +1,10. Controlli avversariali: il random da solo dà ρ +0,619
(p 0,062) → **una parte è meccanica**, ma il test **controllato** sulla differenza reale−random
tiene (**ρ +0,786, p 0,0135**); bootstrap sugli strumenti dentro i gruppi ρ mediano +0,786 CI
[+0,476, +0,952] **P(ρ>0)=100%**; senza crypto ρ +0,786 p 0,023; senza crypto+energia ρ +0,771
p 0,050 → **non trainato da un gruppo solo**.

**Perché LEAD e non GO**: (1) solo **3/8 gruppi positivi su ENTRAMBI i lati** — è in larga parte
lato lungo in una finestra di rialzo di commodities e crypto; (2) solo 2/8 gruppi individualmente
significativi; (3) n=8 punti; (4) W2 è per ~2/3 post-2020, dove il livello assoluto è cattivo;
(5) **la mia pre-registrazione non ha definito un holdout per Q2** — lacuna dichiarata, nessun gate
G2 superato.

**Cosa cambia davvero.** Non "abbiamo un edge su crypto e commodities": la regola Donchian è NO-GO.
Ma **sui major FX la stessa regola fa −0,47R PEGGIO del random, sui gruppi volatili fa meglio** →
il campo su cui abbiamo cercato per un anno (FX, indici, oro) è plausibilmente **il peggiore
possibile**, e la spiegazione arriva da una fonte che i nostri dati non li ha mai visti. Vale come
**direzione di ricerca**, non come strategia.

**Due difetti dei dati trovati e corretti PRIMA del test.** (a) Il D1 grezzo Dukascopy contiene
sessioni **parziali** di sabato/domenica (EURUSD: 761 barre domenicali a range mediano 0,137% contro
0,65% dei feriali) → diluiscono l'ATR, gonfiano ogni multiplo di R e riducono il "Donchian 100
giorni" a ~83 giorni reali; corretto fondendole nella barra feriale successiva (la crypto tratta
davvero 7 giorni). (b) Un mio bug nel fix restituiva la serie **in ordine temporale inverso**,
intercettato da un controllo di sanità. ⚠️ **Il feed broker legacy è invece PULITO** (258-260
barre/anno, zero domeniche): questo difetto **non contamina** NXT, ricerca livelli e TSMOM.

**Contabilità**: 12 trial dichiarati, famiglia trend **round 2 di 3**, **2ª di 2-3 pre-registrazioni
esterne** del trimestre.

---

## 2026-08-14 — "Grandi RR, niente TP, uscita a medie mobili": **KILL**. L'entrata è peggio del random.

**Decisione.** Idea dell'utente: individuare il minimo/massimo di un periodo (o di una sessione),
piazzare un ordine limite a una distanza fissa dall'estremo, stop sotto l'estremo, **niente TP**,
uscita all'incrocio di medie mobili. **KILL** senza arrivare alla pre-registrazione completa.
Addendum pre-registrato [docs/NXT_EXIT_CEILING_ADDENDUM.md](../magazzino/registro/documenti/NXT_EXIT_CEILING_ADDENDUM.md),
motore [`analysis/nxt/excursion.py`](../magazzino/registro/codice/nxt/excursion.py), verdetto
[docs/reviews/nxt-exit-ceiling-2026-08-14.md](../magazzino/registro/referti/nxt-exit-ceiling-2026-08-14.md).

**Perché non è servito un test nuovo.** La meccanica d'entrata descritta è **già implementata** in
[`analysis/nxt/backtest.py`](../magazzino/registro/codice/nxt/backtest.py): `zigzag()` k=5 è il "pivot confermato a N
barre" (noto solo a `i+k`, look-ahead-safe), l'entry limite al 50% della gamba è l'ordine "a tot
distanza dall'estremo", lo SL al 78.6% è lo "stop sotto il minimo". Già testata: **E[R] −0,44R,
6/6 asset e 14/14 anni negativi** (2026-07-17). L'unico elemento nuovo era **l'uscita**.

**Il test: si misura il soffitto, non una regola.** La MFE è il limite superiore invalicabile di
qualunque exit rule — nessuna regola incassa più di quanto il prezzo si sia mosso a favore. Se il
soffitto non basta, non serve costruire l'uscita a medie mobili.

**Aritmetica dichiarata prima**: con win 13,3% a stop invariato, per ribaltare il segno i vincenti
devono rendere in media **> 6,5R** invece di 3R.

**Le soglie sono passate — ed erano sbagliate.** E[R] oracolo +1,709 (CI [+1,610, +1,816]),
E[MFE | ≥3R] +10,10R, breadth 6/6 e 15/15. Ma con rischio = 0,286 × ampiezza gamba (≥1 ATR H1) e
holding fino a 20 giorni, **una MFE a doppia cifra in R è garantita per costruzione** per qualunque
geometria a stop stretto: 10R ≈ 2,9 ATR orari in 20 giorni. Zero potere discriminante. Errore di
progettazione dell'addendum, corretto aggiungendo il baseline che discrimina davvero.

**Il baseline random risk-matched ribalta il verdetto** (stesso asset, lato, rischio in unità di
prezzo e anno; entrata a **istante casuale**; 3 controlli per setup, n=30.869):

| | reale | random matched | diff | CI95 cluster |
|---|---|---|---|---|
| **E[R] oracolo** | +1,709 | **+3,149** | **−1,440** | **[−1,569, −1,314]** |
| **R terminale** (tenere fino a stop/scadenza) | −0,405 | **−0,005** | **−0,399** | **[−0,493, −0,308]** |
| P(MFE ≥ 3R) | 16,24% | 24,72% | −8,5 pt | — |
| stop-out | 95,4% | 92,7% | +2,7 pt | — |

**Breadth: 0/6 asset, 0/15 anni.** Ogni CI per asset esclude lo zero dal lato sbagliato.
→ **kill duro n. 2** (non batte il random matched) **e n. 3** (breadth).

**Le tre letture che contano.** (1) Il **soffitto** della struttura è più basso di quello del caso:
nessuna uscita può invertire l'ordine, si ottimizzerebbe dentro uno spazio più povero di quello di
partenza. (2) Il random terminale è **≈ 0** (−0,005R: una scommessa a caso con stop simmetrico rende
zero, come deve) mentre il reale è **−0,405R** → l'entrata **distrugge ~0,4R rispetto alla moneta**;
è alpha negativo misurato, non assenza di alpha. (3) **Converge col fade**: nel 2026-07-17 invertire
la stessa entrata rendeva +0,35R. Due misure indipendenti dicono che a questo orizzonte, dopo il
ritracciamento, il prezzo **prosegue nella direzione del ritracciamento**.

**Contabilità: nessun trial consumato** — rianalisi descrittiva di un test già chiuso, nessuna regola
modificata, holdout non aperto. La famiglia NXT conserva il round 3, senza nulla su cui spenderlo.

**Scope onesto.** Non è coperta la variante a scala di sessione su M5 (es. minimo della sessione di
Londra). Ma spostarsi lì sarebbe **shopping di timeframe** ([§4](../motore/metodo/STRATEGY_LIFECYCLE.md)),
costerebbe l'ultimo round, e il modo di morte è già misurato su due scale indipendenti (NXT H1;
estremi di periodo su H4/D1/W1 nella ricerca livelli). **Non falsificata l'uscita a coda aperta in
sé**: è falsificato il suo accoppiamento con questa entrata.

**Lezione metodologica riusabile.** Per una geometria a stop stretto e holding lungo, le metriche di
escursione in unità di R sono **gonfiate per costruzione**: vanno sempre lette contro un baseline
risk-matched a entrata casuale, mai contro una soglia assoluta.

---

## 2026-08-09 — Griglia a numero tondo .80/.20 sul Nasdaq: **NULL**. Famiglia CLOSED al primo trial.

**Decisione.** Prima ipotesi estratta dal mandato "insight da YouTube" (fonte: *Okala 80/20*, canale
Chart Fanatics). Pre-registrata in
[docs/ROUND_NUMBER_GRID_PREREGISTRATION.md](../magazzino/registro/documenti/ROUND_NUMBER_GRID_PREREGISTRATION.md), eseguita da
[`analysis/round_grid/test_80_20.py`](../magazzino/registro/codice/round_grid/test_80_20.py). **Esito: NULL** →
famiglia **CLOSED**, nessuna rifinitura.

**Cosa è stato testato.** Solo il **primitivo oggettivo**, non la strategia: la strategia non è
testabile (entrate *fork/H/cross-section/repair* sono **descrizioni visive**, non regole; grafico
d'ingresso a **200 secondi**, non ricostruibile da M5 e senza M1 in repo). Ipotesi isolata: i prezzi
con finale **.80/.20** (`P mod 100 ∈ {20,80}`) reagiscono più di una griglia **identica per geometria
ma sfasata**.

**Perché il null era il giusto null.** Con griglia fissa il *random distance-matched* dell'engine
originale non è applicabile — la distanza determina la posizione, quindi un livello "alla stessa
distanza" sarebbe lo stesso prezzo. Baseline usata: **sfasamento di fase**, $\{20+\delta, 80+\delta\}
\bmod 100$, che preserva esattamente la spaziatura 60/40 e cambia solo la fase.

**Risultato** (NAS100 M5, 949.241 barre 2012-2026, TRAIN 70%, `classify()` della ricerca livelli con
costanti invariate, block-bootstrap sui giorni):

| | reale | random sfasato | differenza | CI 95% |
|---|---|---|---|---|
| **POOL** | **27,5%** | **27,5%** | **+0,08 pt** | **[−0,56, +0,74]** |
| SUPPORT | 29,2% | 28,5% | +0,70 pt | [−0,19, +1,65] |
| RESISTANCE | 25,9% | 26,5% | −0,54 pt | [−1,48, +0,36] |

n = **28.745 touch reali** su **2.903 giorni**. Il CI è largo ±0,65 punti percentuali: avremmo
rilevato un effetto di ~1 punto. **Non è un null per mancanza di potenza — è un null stretto.**

**L'holdout NON è stato aperto** (TRAIN negativo → si chiude prima), quindi il 30% finale della serie
resta **sigillato** per ipotesi future. È il meccanismo di
[STRATEGY_LIFECYCLE §2](../motore/metodo/STRATEGY_LIFECYCLE.md) che fa il suo lavoro.

**Correzione a una mia stima a priori.** Avevo calcolato che i livelli .80/.20 coprono il ~40% del
territorio di prezzo, deducendone scarsa selettività. Vero **rispetto allo stop di Okala** (10 punti),
ma il test usa la tolleranza pre-registrata di **0,10 ATR**, molto più stretta: la distanza mediana dal
livello più vicino è **4,92 ATR** e solo l'**1,4%** dei punti orari è già "al livello". La critica vale
per l'uso operativo, non per il test.

**Cosa resta della fonte** (l'uso primario previsto dal mandato — il layer operativo, non le regole):
*spec drift* come modo di morte dominante di un sistema discrezionale (*"è facile prendere entrate che
**quasi** rientrano nel modello"*), overtrading auto-identificato, rischio fisso per trade con size
variabile, non rincorrere le entrate mancate — quest'ultima **converge indipendentemente** col nostro
gate anti-ritardo sui segnali mentore. **Rifiutato**: *"più contratti quando sei caldo"* — anti-Kelly,
alza la varianza proprio quando la stima dell'edge è più gonfiata dalla fortuna recente.

**Statistiche dichiarate scartate**, come da mandato: 70% win a 1,5:1 implica **+0,75R per trade**;
con "multiple entries per day" e rischio 0,25% sono **>+140% l'anno sostenuto**. Fallisce il BS-test
di [04 §8](../magazzino/fondamenti_tecnici/04_quant_metodologia/principles.md). Quarta occorrenza dopo NXT,
VELTRIX e il playbook Chart Fanatics.

**Budget**: trial **1 di 3** della famiglia, e **1 delle 2-3 pre-registrazioni esterne del trimestre**.

---

## 2026-08-07 — Segnali mentore XAUUSD: **CONFERMATO fuori campione**. Primo OOS pre-registrato superato.

**Decisione.** L'edge direzionale del mentore **regge OOS**. È il **primo verdetto positivo su un
test pre-registrato** in questo workspace. Pre-registrazione:
[docs/MENTOR_SIGNALS_OOS_PREREGISTRATION.md](../magazzino/registro/documenti/MENTOR_SIGNALS_OOS_PREREGISTRATION.md) (scritta e
committata **prima** dell'esecuzione, commit `21df57b`). Motore:
[`analysis/mentor_signals/oos_validation.py`](../magazzino/registro/codice/mentor_signals/oos_validation.py).

**Finestra**: 131 segnali completi dal 15/06 al 07/08/2026 — **mai replayati** dall'audit dell'8
luglio, che si fermava al 12/06 per copertura prezzi. 121 eseguiti (fill entro 6h dall'entry).
Serie M5 estesa col feed MT5 e validata sulla sovrapposizione (8.063 barre, corr 1.000000, offset
mediano +$0.060 sottratto).

**Esito (soglie fissate prima):**
| Metrica | OOS | Audit luglio |
|---|---|---|
| Win-rate simmetrica mentore | **63,0%** | 67-72% |
| Win-rate side casuale | 35,0% | 32% |
| **Differenza appaiata** | **+0.277** · BCa95 **[+0.193, +0.353]** | — |
| **E[R] TP1 dopo costi** | **+0.194** · BCa95 **[+0.079, +0.289]** | +0.20/+0.32 |
| TP1 hit | 81,8% | ~85% |
| Stabilità mensile | 57,1% / 65,2% / 66,7% | 60-77% |

Entrambe le condizioni pre-registrate soddisfatte (lower bound della differenza > 0; E[R] > 0) →
**CONFERMATO**.

**BUG TROVATO E CORRETTO — allineamento orario.** Il sanity-check di riconciliazione, imposto dalla
pre-registrazione, è scattato. Test di shift sui timestamp (criterio **indipendente dagli esiti**:
minimizzare lo scarto mediano |entry dichiarato − prezzo al timestamp|): −1h → $16.34; **0h → $10.53**;
**+1h → $3.16 (minimo)**; +2h → $7.15. I timestamp Telegram sono **UTC+01:00**, la serie prezzi è in
**ora server broker (~UTC+2)**: serve **+1h**. Su stop da ~$10 uno scarto di $10.53 non è
trascurabile. Correzione di **bug**, non ritaratura → non conta come trial
([STRATEGY_LIFECYCLE §3](../motore/metodo/STRATEGY_LIFECYCLE.md)). **Il verdetto regge in entrambi gli
allineamenti** (senza fix: 69,0% e E[R] +0.243); i numeri corretti sono più conservativi.

⚠️ **Conseguenza sull'audit di luglio**: usava lo stesso confronto naive → i suoi numeri (67-72%,
E[R] +0.20/+0.32) sono probabilmente **leggermente ottimistici**. Il valore realistico è quello OOS:
**~63% e E[R] ~+0.19**. Da ri-eseguire con il fix per allineare il record.

**Cosa NON autorizza.** (1) **Non** è un test di esecuzione: il forward reale del copier (2-8 giugno)
ha rifiutato **5 segnali su 12** perché il prezzo si era mosso oltre 20 pip — questo misura l'edge del
**segnale**, non quello **catturabile**. (2) **Non** cambia il divieto prop sui segnali di terzi
([PROP_FIRM_CRITERIA.md §4](../esercizio/prop/PROP_FIRM_CRITERIA.md)): resta capitale proprio. (3) Restano key-man
risk, un solo asset, un solo regime, e **survivorship confermata allo ~0,2%** (1 segnale cancellato
dal canale tra i due export).

---

## 2026-08-07 — Prop: copy-trading CHIUSO definitivamente + criteri nostri + consistency rule misurata

**1. Copy trading di segnali terzi: CASO CHIUSO.** Sesta e ultima verifica (catalogo
`propfirmtrader.com`, 18 firm, via browser dell'utente): **nessuna firm permette la copia esterna**.
La distinzione universale è **interno vs esterno** — copiare la *propria* strategia su *propri*
account è ammesso quasi ovunque, seguire segnali di terzi è vietato **anche in funded**, dove anzi è
più severo perché i programmi funded richiedono decisioni di trading indipendenti.

**Il divieto è strutturale, non commerciale**: decine di account che aprono la stessa posizione nello
stesso minuto sono il rischio concentrato che il modello prop esiste per evitare. Non è una policy
che cambia da firm a firm per marketing. → **L'edge mentore va su capitale proprio, o non va.**
Riapertura solo con evidenza esterna nuova ([docs/STRATEGY_LIFECYCLE.md](../motore/metodo/STRATEGY_LIFECYCLE.md) §7).

*Nota metodologica*: `propfirmtrader.com` espone i regolamenti per **1 firm su 18** → **non
utilizzabile a livello di rulebook**, buono solo per censire il perimetro. Conferma la regola: si
lavora sui **regolamenti primari**. L'unico frammento recuperato (Alpha Capital, *"Group hedging or
prohibited copy trading"*) sta nella sezione **Trading Activity & Risk Review legata alle richieste
di payout** → conferma che l'enforcement scatta al **payout review**, non all'apertura.

**2. Criteri nostri prima delle firm** → [docs/PROP_FIRM_CRITERIA.md](../esercizio/prop/PROP_FIRM_CRITERIA.md).
Otto eliminatori derivati da cosa tradiamo davvero. I due che nessun comparatore espone e che ci
ucciderebbero in silenzio: **(a) daily drawdown su balance, NON su equity flottante** — `nxt_fade`
tiene posizioni fino a **20 giorni di borsa** su **6 strumenti in parallelo**, quindi un flottante
negativo (che poi gira a TP) farebbe scattare la violazione; **(b) holding overnight e weekend
consentito** — `nxt_fade` è **swing, non intraday**: le firm che obbligano a chiudere il venerdì lo
rendono ineseguibile. Nel ranking il **profit split è ultimo**, il **rischio di controparte** primo.

**3. Consistency rule: MISURATA, non stimata** — motore
[`analysis/nxt/consistency.py`](../magazzino/registro/codice/nxt/consistency.py) (riproduce esattamente i numeri
pre-registrati: E[R] +0.354, win 31.3%, n=10.280). Quota del giorno migliore sul profitto della
finestra, sole finestre in utile: **14 giorni → mediana 57,2%, sfora il 40% nel 74,7% dei casi**;
30 giorni → 41,9%; 60 giorni → **15,7%**.

**Alpha Capital (payout il 14 e il 28, regola 40% best-day): SQUALIFICATA** per questa strategia —
violeremmo 3 payout su 4, e sfora già il caso mediano.

**Mitigazione trovata**: allungando la finestra la violazione crolla (75%→42%→16%) → se la regola si
calcola **dall'ultimo payout** e l'accumulo è libero, richiedere il payout ogni ~60 giorni la rende
gestibile. Nuova domanda da porre a ogni firm: *dall'ultimo payout o dall'intera storia? Payout
obbligatorio a scadenza o accumulo libero?*

**Il risultato dura più della strategia**: non dipende dall'avere edge, dipende dalla **forma** della
distribuzione (payoff 1:3, trade sparsi). **Payoff 1:3 + payout bi-settimanale + consistency 40% =
incompatibili** per qualunque strategia di questa forma, anche futura. È un vincolo di
**progettazione**.

---

## 2026-08-07 — Pilastro investing OPERATIVO: Trade Republic + VWCE, 100 €/mese da fine settembre

**Decisione.** Il PAC passa da pianificato a **esecutivo**. Piano completo in
[docs/INVESTING_PILLAR_PLAN.md §0](../esercizio/pac/INVESTING_PILLAR_PLAN.md). **Broker: Trade Republic.
Strumento: VWCE** (`IE00BK5BQT80`, Vanguard FTSE All-World UCITS **Acc**, TER 0,22%, Irlanda),
verificato presente nel piano di accumulo dell'app. **Rata 100 €/mese**, data fissa, partenza **fine
settembre 2026**. **Nessun ribilancio** (uno strumento, 100% azionario, fase 1).

**Input personali (categoria A, chiusi):** 21 anni · rata 100 €/mese (l'utente aveva calcolato 150
sostenibili e sceglie 100 per garantire di non saltare mai) · obiettivo = capitale massimo per
smettere di lavorare quando vuole, **nessuna data d'uso** → orizzonte indefinito → **fase 1, 100%
azionario** · buffer e spese mensili **fuori perimetro** (li gestisce l'utente).

**Il vincolo strutturale che governa tutto: è un serbatoio, non un flusso.** Le entrate sono 2-3
stipendi estivi che coprono ~10 mesi (fino alla laurea, target 2 anni). Il PAC è un **prelievo a rate
da un serbatoio** → contromisura: a fine settembre si **vincolano €1.200** separati dai soldi di
spesa, e il PAC è garantito per l'anno a prescindere.

**Selezione broker (deep research 2026-08-04/07, 5 candidati).** Discriminante = **regime fiscale**,
non costo. **Esclusi per regime dichiarativo**: **Revolut** (ETF restano dichiarativi anche con IBAN
IT → quadro RT+RW ogni anno) e **IBKR** (nessuna stabile organizzazione in Italia → RT+RW+IVAFE; un
commercialista per il solo RW costerebbe >10% dei versamenti annui a questa scala). **Escluso per
frazionario**: **Directa** (arrotonda per difetto → a 100 €/mese alcuni mesi comprerebbe zero quote;
sarebbe ottimo a 500 €/mese). **Alternativa valida**: **Fineco** (Replay gratis under-30, ma il
vantaggio scade a 30 anni). **IBKR è rimandato, non escluso**: da rivalutare a portafoglio grande o
quando esisterà già un commercialista per il lato trading.

**Correzioni rispetto alla prima ricerca** (verifica utente su fonti ufficiali, 2026-08-07): il tasso
sulla liquidità è **2% ordinario** (BCE-linked, accredito mensile, **senza tetto** per IBAN IT), non
3% — il 3% è una **promo per nuovi clienti** fino a 50k. Il "niente RW/IVAFE" **non è dichiarato in
modo generale** nella documentazione ufficiale: il regime amministrato si applica **dopo la
migrazione alla succursale italiana**, non per data di apertura → verificare sulla certificazione
fiscale annuale. **Custodia e trasferimento titoli in uscita: NON PUBBLICATI** nel listino.

**Interessi sul vincolo: non sono una leva.** Saldo medio ~€600 → ~**€9/anno netti** al 2%
(~€13 con promo 3%), cioè lo 0,75% dei versamenti annui, e in termini **reali** circa a pareggio o
leggermente negativo. Non giustificano un aumento della rata: servono a pagare pochissimo
un'**opzione di liquidità** che nella situazione dell'utente ha valore vero.

**⚠️ La laurea NON è un trigger di aumento della rata**: il reddito sale ma salgono anche le spese
(vita da solo). Trigger corretto = **6-12 mesi dopo che la nuova struttura di spesa si è
stabilizzata**, su surplus verificato. Revisione **una volta l'anno a settembre**, agganciata al
ciclo di reddito, non all'anno solare.

---

## 2026-08-04 — Rituale di aggiornamento: dopo OGNI verdetto si allinea il repo

**Decisione.** Ogni verdetto (GO / LEAD / NO-GO / CLOSED / INSUFFICIENT DATA) chiude con
l'aggiornamento di **DECISIONS.md + memoria di lavoro + documenti impattati**, nella stessa
sessione. Non è un'attività opzionale di fine progetto: è parte del verdetto.

**Razionale.** Il buco trovato oggi lo dimostra: il **NO-GO NXT del 2026-07-17** e il lead fade
esistevano in memoria, in `strategie_candidate/` e in `_INTAKE.md`, ma **non in questo file** — cioè
non erano visibili a una sessione pulita che sfoglia il repo. Un decision log con dei buchi produce
esattamente ciò che esiste per impedire: riproporre cose già chiuse.

---

## 2026-08-04 — Ciclo di vita delle strategie: loop di ricerca formalizzato + criteri di bocciatura

**Decisione.** Adottato il loop `ricerca → formulazione → [G1] pre-registrazione → backtest (train) →
rifinitura (train) → walk-forward (train) → [G2] holdout sigillato → verdetto`, con criteri di kill
espliciti. Documento: [docs/STRATEGY_LIFECYCLE.md](../motore/metodo/STRATEGY_LIFECYCLE.md).

**Razionale.** Un loop di miglioramento su dataset storico fisso è una **macchina per falsi
positivi** se non ha contabilità dei tentativi, dati sigillati e criteri di morte dichiarati prima.
Tre meccanismi rendono il loop non-tossico: (1) **contatore trial persistente** attraverso le
iterazioni (il DSR si applica al cumulato); (2) **holdout sigillato**, apribile **una volta per
famiglia** — se il budget si esaurisce prima, la famiglia muore senza averlo mai aperto;
(3) test operativo anti-p-hacking: *"avresti fatto questa modifica se il backtest fosse stato
positivo?"*.

**Criteri di kill.** Sei **kill duri** (difetto metodologico · non batte il random matched ·
fallimento di breadth · muore sui costi · instabilità parametrica · razionale economico falsificato)
e i **kill di budget**: **max 3 round di rifinitura per famiglia**, budget trial esaurito, e la
**regola di futilità DSR** (se il miglior risultato osservato è sotto la soglia di significatività
per il numero cumulato di trial, iterare è matematicamente inutile → kill immediato).
**Riapertura di una famiglia CLOSED solo con evidenza esterna nuova**, mai con un ritocco.

**Costo dimostrato:** la ricerca livelli è arrivata a **384 trial su 3 round** prima di chiudere il
libro; con un budget dichiarato in partenza sarebbe morta a v2.

---

## 2026-08-04 — Forward test FADE: pre-registrato a DUE STADI (50 boccia, 200 conferma)

**Decisione.** Il forward del fade — **già in corso da ~2026-07-24 senza pre-registrazione** — è
regolato da [docs/NXT_FADE_FORWARD_PREREGISTRATION.md](../magazzino/registro/documenti/NXT_FADE_FORWARD_PREREGISTRATION.md).
**Stadio 1 · N=50**: se E[R] ≤ 0 o win < 25% → **KILL** senza estensione; altrimenti prosegue.
**Nessun GO dichiarabile a 50, in nessun caso.** **Stadio 2 · N=200**: GO solo se il **lower bound
BCa 95%** su E[R] è > 0. Backstop 2026-10-31 e 2027-03-31; vale il primo evento.

**Razionale.** Il quant reviewer impone un *pavimento di sufficienza* (`n<50` → INSUFFICIENT DATA)
ma **non è una regola di stop**: è un gate a valle e non può sapere quante volte hai guardato prima
di sottoporgli i dati. L'asimmetria "negativo → raccogliamo ancora / positivo → chiudiamo" è
l'optional stopping, e il DSR penalizza le **varianti**, non le **sbirciate**.
Inoltre **N=50 è sottodimensionato per confermare**: con SD ~1,8R per trade l'errore standard su 50
trade è ~0,26R, quindi un E[R] vero di +0,35R darebbe un CI 95% **che attraversa lo zero** — per una
conferma a potenza 80% servono ~200-220 trade. Da qui i due stadi, entrambi fissati **prima** dei
dati. Il fade è **trial #2 di 3** della famiglia NXT e **non ha diritto a rifinitura** (è già nato
come rifinitura).

---

## 2026-08-04 — Prop firm: la traccia segnali-mentore NON è finanziabile su capitale prop

**Decisione.** L'assunto della roadmap *"prop anticipata dai segnali"* (2026-05-30) è **superato**.
Le prop non vietano solo l'automazione: vietano il **trading basato su segnali di terzi**. Verificato
su quattro firm indipendenti — FTMO, FundedNext, The5ers e Alpha Capital Group — che consentono la
copia **solo tra account di proprietà** e classificano il signal-following da canali Telegram come
*Group Trading* proibito. Se l'edge mentore va operato, va operato su **capitale proprio**.

**Perché morde davvero.** L'enforcement scatta al **payout review**, non all'apertura: si tradano
mesi e i profitti vengono negati quando si chiedono. Il rilevamento è per **pattern identici tra
account** — cioè esattamente la firma di più follower dello stesso mentore.

**Corollario.** La traccia **EA** resta compatibile (FTMO/FundedNext/The5ers/Alpha permettono EA su
MT5; vietati HFT, latency arbitrage, copy di terzi), ma oggi **non abbiamo nulla di finanziabile**:
ORB è NO-GO e il fade è un LEAD in forward. Scelta della prop **rimandata**, a valle di un GO.
Fattori da tenere presenti quando si riapre: **ESMA/MiFID II** in movimento sulle prop che si
rivolgono all'UE, avviso **CONSOB** del luglio 2024, 80-100 firm chiuse nel 2024 → il **rischio di
controparte è il criterio dominante**, non lo split. Alpha Capital: EA solo MT5 **con consegna del
sorgente `.mq5`** e **consistency rule del 40% best-day** — quest'ultima è testabile sulla
distribuzione del P&L giornaliero delle nostre strategie.

---

## 2026-08-04 — Fonti esterne: si raccolgono le regole, si scartano le statistiche dichiarate

**Decisione.** I canali/video di terzi entrano da [`_INTAKE.md`](_INTAKE.md) e
alimentano **solo la fase RICERCA**. Due vincoli: (1) **mai importare le statistiche dichiarate nel
prior**; (2) **budget di max 2-3 pre-registrazioni per trimestre** da fonti esterne.

**Razionale.** Il track record dei claim esterni misurati da noi o da terzi: NXT ex-soci 60-70%
dichiarato → **13,3%**; bot VELTRIX 80-90% → **~53%**; ricerca livelli → **NULL** su 384 trial;
playbook Chart Fanatics 90% → **~20%** (test indipendente di terzi). Il collo di bottiglia non è mai
stata la fornitura di idee — è la **capacità di validazione**: ogni ipotesi in più alza
meccanicamente la soglia DSR per tutte le altre.

**Fonte valutata (2026-08-04):** *Chart Fanatics* / *Words of Rizdom* (Riz Iqbal) — stesso
ecosistema, monetizzato via Chart Academy e affiliazione con **Apex Trader Funding**; il metodo di
verifica dei trader non è pubblicato. **Uso approvato**: layer **operativo e di rischio** (pre-mortem
[04 §9](../magazzino/fondamenti_tecnici/04_quant_metodologia/principles.md)) + raccolta regole con filtro
d'ingresso (strumenti che tradiamo, regole codificabili senza discrezionalità, timeframe coperti dai
nostri dati).

---

## 2026-07-17 — NXT (Fibonacci/Elliott, ex-soci): continuazione NO-GO. Il FADE resta un LEAD.

> ⚠️ **Numero corretto dall'audit A5 del 2026-09-18** (la decisione **non** cambia). Il −0,44R qui sotto e' stato prodotto col **fill fantasma**: rimisurato coi soli fill ottenibili vale **−0,118R** BCa95 [−0,161 ; −0,076], e la breadth e' **0/6 strumenti** e **2/15 anni** positivi, non 14/14. Il difetto valeva **+0,326R**, tre quarti dell'effetto dichiarato. Vedi [voce 18/09 (5)](#) e [EARLY_STAGE_AUDIT_REPORT.md](../magazzino/registro/documenti/EARLY_STAGE_AUDIT_REPORT.md).


> *Voce ricostruita il 2026-08-04: la decisione era tracciata in memoria, in
> [`strategie_candidate/nxt_fib_trend_pullback.md`](../magazzino/registro/documenti/strategie_candidate/nxt_fib_trend_pullback.md)
> e in `_INTAKE.md`, ma mancava da questo log.*

**Decisione.** La strategia **NXT** degli ex-soci (continuazione: entry al ritracciamento 0.5,
SL 0.786, target 1:3) è **NO-GO**. Test **pre-registrato** su 6 asset H1 (EURUSD, GBPUSD, USDJPY,
XAUUSD, US100, US500), ~14 anni, ~10.000 setup — motori
[`analysis/nxt/backtest.py`](../magazzino/registro/codice/nxt/backtest.py) e [`closure.py`](../magazzino/registro/codice/nxt/closure.py).

**Esito.** Win rate **13,3%** contro il 60-70% dichiarato; **E[R] = −0,44R**; negativa in **14/14
anni** e **6/6 strumenti**; l'holdout conferma; le varianti wide-stop non salvano. È un **kill duro
per fallimento di breadth** — nessun set di parametri ripara un effetto che non esiste.

**Sottoprodotto.** Il **lato opposto** (FADE / mean-reversion: stessa entrata, posizione invertita,
R = 28,6% della gamba, TP 3R, BE a +2R) è **+0,35R** base e **+0,24R** a 3× i costi, positivo in
14/14 anni e 6/6 strumenti. **Ma è un'ipotesi data-derived** — nata invertendo una strategia che
perdeva, sugli stessi dati. → **LEAD**, non edge: richiede pre-registrazione nuova e forward OOS
indipendente. Spec eseguibile:
[`fade_mr_walkforward_socio.md`](../magazzino/registro/documenti/strategie_candidate/fade_mr_walkforward_socio.md);
EA [`mql5/nxt_fade.mq5`](../esercizio/mql5/nxt_fade.mq5). Forward pre-registrato il 2026-08-04 (voce sopra).

---

## 2026-07-16 — Opening-Range Breakout (scalping single-asset, idea utente+socio): NO-GO su 14.5y.

> ⚠️ **Ridimensionato dall'audit A5 del 2026-09-18.** Il NO-GO vale per **SPX500** (TRAIN '12-'19: −0,267 BCa95 [−0,391 ; −0,121], esclude lo zero). Su **NAS100 ogni intervallo contiene lo zero** e arriva fino a +0,078 / +0,203, con MDE **0,135R**: la casella e' **vuota, non chiusa**. La frase *"anche il filone scalping single-asset e' null"* generalizza da **uno strumento su due**. ⚠️ Non autorizza a riaprire: l'holdout della famiglia e' gia' speso.


Primo test del filone **scalping intraday single-asset**. ORB dell'apertura cash USA (09:30 ET) + retest,
US100/US500 M5, 1:2, pre-registrato ([docs/OPENING_RANGE_PREREGISTRATION.md](../magazzino/registro/documenti/OPENING_RANGE_PREREGISTRATION.md)),
motore [analysis/opening_range/](../magazzino/registro/codice/opening_range/). Verdetto: [docs/reviews/opening-range-2026-07-16.md](../magazzino/registro/referti/opening-range-2026-07-16.md).

**Lezione del campione:** sul broker (1.4y, 2025-26) sembrava debole-positivo (E[R]+0.073, entrambi lati+),
ma su **Dukascopy 14.5y (2012-2026, tutti i regimi)** — richiesta utente di allungare lo storico — è
**NEGATIVO**: NAS100 E[R] −0.056 (BCa CI [−0.11, 0.00]), SPX500 −0.137 (CI [−0.19,−0.08]). Per-anno quasi
tutti rossi; positivi solo 2021/2026 = outlier di regime. Il +0.073 recente era **fortuna di regime**.
Entrambi i lati negativi. Il segno si ribalta tra broker e Dukascopy sul 2025 marginale = firma di edge
**inesistente** (E[R]≈0 → domina il rumore di feed). Filtro news (v2) improbabile che ribalti −0.1R base.

**Decisione: NO-GO.** Estendere lo storico ha **corretto un falso positivo** (valore del multi-regime).
Anche il filone scalping single-asset, testato bene, è null → coerente col resto (niente edge meccanico
own robusto). Dati Dukascopy M5 14.5y NAS100/SPX500 e motore ORB **riusabili** per varianti pre-registrate
future. Confermati i due binari: reddito=mentore manuale, ricchezza=passivo.

**Iterazioni (utente+socio), stesso verdetto:** (1) **filtro news** = peggiora (breakout serve vol; giorni
calmi = chop). (2) **filtro volatilità ADX** = leva GIUSTA (E[R] sale monotòno con ADX) ma tetto ~zero su
NAS, negativo su SPX. (3) **v2 completa** (SL su OR+10, RR 1:3, BE a 2R, expiry 12:00 ET, ADX): **NO-GO** —
l'**holdout** è decisivo: 2012-2019 negativo su entrambi (NAS −0.08, SPX −0.27), positivo solo nel recente
2020-2026 (non-significativo) → **non-stazionaria/regime-dipendente**, non edge persistente (stesso inganno
del campione 1.4y). Chiuso il filone ORB. `backtest_v2.py` riusabile.

**Infra nuova:** `dukascopy-python` per storico M5 lungo e gratuito su indici (2012+); backtester ORB
tz-safe (UTC/EET → US-open) + ADX + holdout. Utile per qualunque futuro test intraday su indici.

---

## 2026-07-08 — Stagionalità TOM: NO-GO. Chiusa la ricerca di edge sistematici own → pivot al passivo.

Terzo e **ultimo** edge sistematico. Test pre-registrato ([docs/SEASONALITY_PREREGISTRATION.md](../magazzino/registro/documenti/SEASONALITY_PREREGISTRATION.md)),
motore [strategies/seasonality/backtest.py](../magazzino/registro/codice/seasonality/backtest.py). Verdetto:
[docs/reviews/seasonality-tom-2026-07-08.md](../magazzino/registro/referti/seasonality-tom-2026-07-08.md).

**Esito: NO-GO.** La finestra Turn-of-Month **non batte finestre di giorni casuali** (pooled +3.47 bps/g,
**p=0.238**); effetto **assente/negativo sugli indici** (US500 −1.0%, US100 −2.6%/anno) → anomalia
decaduta. Strategia long-TOM Sharpe −0.28 (BCa lower −0.69, DSR 0.008 n.s., MC p=0.48, OOS −0.21); il
buy&hold (+0.40) la batte. I positivi (ETH +118%/anno) = rumore small-sample.

**BILANCIO del pivot post-livelli (patto con l'utente attivato):** livelli null (384) · TSMOM NO-GO
(=beta, B&H batte, short perde) · mean-reversion NO-GO · router momentum+MR **refutato** (beta-trap) ·
stagionalità NO-GO. **Nessun edge sistematico *own* robusto** su questo universo/epoca/accesso retail.
L'**unico edge reale** è il **mentore** (discrezionale, manuale, external-dependent). Ciò che è robusto e
automatizzabile è **raccogliere beta** (long diversificato vol-managed) = il **pilastro passivo**.

**Decisione:** si **chiude la ricerca di edge sistematici own** (si smette l'edge-hunting a treadmill).
Due binari: **reddito = mentore manuale** (quando l'utente può), **ricchezza = pilastro passivo**
(automatizzabile, robusto). **Prossimo lavoro di più alto valore = costruire bene il pilastro passivo**
("strutturato e protetto"), in sospeso in attesa degli input personali utente (INVESTING_PILLAR_PLAN.md).
La macchina rigorosa (`core/quant_metrics` + backtester riusabili) resta per opportunità future.

---

## 2026-07-08 — Mean-reversion vol (secondo edge): NO-GO. Ma emerge la complementarità momentum⟂reversione.

Secondo edge del pivot (dopo TSMOM NO-GO). Test **pre-registrato** ([docs/MEANREV_PREREGISTRATION.md](../magazzino/registro/documenti/MEANREV_PREREGISTRATION.md)),
motore [strategies/meanrev/backtest.py](../magazzino/registro/codice/meanrev/backtest.py) (riusa la struttura TSMOM),
16 asset D1 2003-2026, z-score N=10 Z=1. Verdetto: [docs/reviews/meanrev-portfolio-2026-07-08.md](../magazzino/registro/referti/meanrev-portfolio-2026-07-08.md).

**Esito: NO-GO.** Primario Sharpe **−0.21**, BCa lower −0.63, DSR 0.011 n.s., MC p=0.50, PBO 0.80,
White's RC p=0.94, walk-forward OOS −0.02. Tutte le varianti ≤ 0. Coerente col decay documentato.

**Rivelazione (il lead più forte finora):** Sharpe standalone MR **positivo sui RANGER** (EURGBP.r +0.56,
USDCAD +0.32, cross FX, indici) e **negativo sui TRENDER** (XAU −0.76, BTC −0.38) → **specchio esatto di
TSMOM** (XAU +1.44, US100 +1.19, cross FX negativi). Momentum e reversione, **deboli da soli**, sono
**anti-correlati per carattere dell'asset**. → Ipotesi (da PRE-REGISTRARE, non rivendicare): **sistema
combinato momentum+reversione / router trendiness** look-ahead-safe (efficiency ratio/Hurst su dati
passati, MAI gli Sharpe in-sample) validato OOS. È la materializzazione della tesi "portafoglio ortogonale".

**Decisione:** kill-switch → archiviare MR standalone. **Bivio (scelta utente):** (a) il combinato
momentum+reversione (lead forte, thesis-aligned) o (b) prossimo backlog (stagionalità/calendario).

---

## 2026-07-08 — Segnali mentore XAUUSD: edge direzionale REALE (primo positivo). → forward paper-validation.

Track A del pivot (priorità-1 utente). Parser + replay dei suoi segnali sul prezzo oro REALE (M5,
Gen-Giu 2026): **non un backtest disegnato, ma l'audit del suo track record live**. Codice
[analysis/mentor_signals/](../magazzino/registro/codice/mentor_signals/); verdetto [docs/reviews/mentor-signals-2026-07-08.md](../magazzino/registro/referti/mentor-signals-2026-07-08.md).

**Riconciliazione**: i suoi entry stanno nei range intraday dell'oro reale (range 2026 mentore 3964-5553
vs reale 3999-5415) → è XAUUSD vero. Il mio flag "4670 vs 4155" era errore di allineamento (segnale di
metà 2026, oro in discesa) — CHIUSO.

**Esito (477 segnali replayati, dopo costo):** win-rate simmetrica **67-72%** vs **32%** del side casuale
(stessa geometria/tempi) → la sua direzione è giusta ~2/3 (non è drift dell'oro). Exit TP1 **E[R] +0.20/
+0.32**; TP1-hit reale ~85% (il suo claim "~100%" è ottimista). **Robusto al ritardo di copia manuale**
(E[R] +0.32→+0.12 da 0 a 60 min) e **stabile su tutti i 6 mesi** (60-77%). 5 angoli indipendenti concordi.

**Caveat vincolanti:** è una **COPIA** (key-man risk, non generatore nostro); 6 mesi/1 asset/1 regime
(oro in discesa); esecuzione idealizzata; survivorship non escludibile del tutto (ma baseline 32% +
"Sl hit"/"Running loss" nel canale remano contro). **Le prop vietano l'auto** → è la traccia **manuale**
(utilizzabile col telefono, ORA non disponibile), NON il milestone "1 mese demo non supervisionato".

**Decisione:** primo edge che **merita di proseguire**. → **forward paper-validation live** (~4-6 sett.,
out-of-sample vero, con esecuzione reale) via il parser; se tiene, è l'edge da operare **a mano** sulle
prop. In parallelo la traccia "sistema nostro" continua col prossimo edge del backlog. Nessuna promozione
a capitale senza forward.

---

## 2026-07-08 — TSMOM multi-asset (primo edge del pivot): NO-GO pulito. Kill-switch → mean-reversion vol.

> ⚠️ **Declassato dall'audit A5 del 2026-09-18 da "refutato" a NON MISURATO.** Con 23 anni l'effetto minimo rilevabile e' **Sharpe 0,59**, mentre l'atteso a priori citato da questa stessa voce e' **0,3-0,5**: per vedere 0,4 servivano **53 anni**. L'intervallo osservato [−0,18 ; +0,59] **contiene per intero** la fascia attesa. Il test **non ha escluso** l'effetto: ha fallito nel dimostrarlo. Resta chiuso (la casella non e' riempibile), ma **smette di valere come prova** nel bilancio *"niente edge meccanico own robusto"*.


Primo edge dopo la chiusura livelli. Test **pre-registrato** ([docs/TSMOM_PREREGISTRATION.md](../magazzino/registro/documenti/TSMOM_PREREGISTRATION.md)),
motore di portafoglio [strategies/tsmom/backtest.py](../magazzino/registro/codice/tsmom/backtest.py) sulle **serie di
rendimenti** (non le sintesi MT5 del tentativo 2026-05), 16 asset D1 2003-2026, spec canonica MOP
(sign 252g, vol-target 60g, media portafoglio, mensile, costi, look-ahead-safe). Verdetto completo:
[docs/reviews/tsmom-portfolio-2026-07-08.md](../magazzino/registro/referti/tsmom-portfolio-2026-07-08.md).

**Esito: NO-GO.** Primario (252,mensile) Sharpe **+0.21**, ma **BCa CI [−0.18,+0.59]** (lower≤0),
**DSR 0.33 n.s.**, MC-perm **p=0.51**, **PBO 0.58**, White's RC **p=0.53**, walk-forward OOS +0.12
(degrado 51%). 5 test indipendenti concordi: **edge non distinguibile dal caso**. Overlay prop: maxDD
−40% → non avviabile.

**Novità vs 2026-05-29:** il multi-asset ha **risolto i difetti** del vecchio NO-GO (mono-asset/mono-anno):
breadth 12/16, top asset 16%, 13/23 anni positivi. Il problema non è più il campione — l'edge è
**semplicemente troppo debole** (~0.2) in questo universo USD-pesante / epoca decaduta post-2009
(atteso a priori: Baltas-Kosowski, SG Trend 0.3-0.5). Nessun curve-fit: verdetto per BCa+DSR+PBO+MC+WRC.

**Ipotesi (NON risultato):** trend concentrato negli asset che trendano (XAU +1.44, US100 +1.19, US500
+1.13, BTC +0.63) vs cross FX negativi (USDCHF −0.27, EURGBP.r −0.69). Un TSMOM "trending-universe"
*potrebbe* reggere, ma è **post-hoc** → va pre-registrato come nuovo trial e validato OOS, non rivendicato.

**Decisione:** kill-switch pre-registrato → **archiviare TSMOM canonico**, passare al prossimo edge del
backlog ortogonale (**mean-reversion vol non-level**), salvo scelta utente di pre-registrare prima la
variante trending-universe. La **macchina di validazione** (`core/quant_metrics` + backtester portafoglio)
è l'asset riusabile per gli edge successivi.

---

## 2026-07-07 (v3) — Livelli HTF fatti bene: confermato NULL. Libro CHIUSO davvero (384 trial).

Dopo l'audit delle tolleranze (la `0.10·ATR` era una costante ereditata/tarata su XAU-H1, applicata a
sproposito anche alle zone; i materiali dicono che i livelli forti stanno sugli HTF, che OB/S-D sono
**zone** con larghezza intrinseca e regola del **50% MT**, e che la struttura è **ubiqua**), abbiamo
rifatto il test **come si deve** (addendum pre-registrato). Motore `analysis/level_research/htf.py`:
- detection/misura su **H4, D1, W1** (H4 resample da H1, W1 da D1); **tolleranza scalata all'ATR del TF**
  (0.20 linea; le zone usano la **larghezza vera** + break = body-close oltre il 50% MT);
- **random distance-matched E structure-free** (rifiutato se cade su qualsiasi struttura vera — il punto
  che chiedeva l'utente); **freshness** naked/tested stratificata. FVG e Monthly esclusi (decisione utente).

**Esito (5 concetti × 3 TF × 16 asset = 240 trial): 0 sopravvissuti.** Pooled reale ≤ random su ogni TF
(spesso **negativo**: swing W1 CI[−2.4,−0.7], D1[−2.0,−1.3], H4[−1.5,−0.8]; prev H/L, round, EQH/EQL
idem; OB il "meno peggio" ma CI che tocca 0, breadth 2/16). **7 celle "battono" su 240, attese ~12 per
caso** → sotto il rumore. **Freshness piatta** (naked ≈ tested, entrambi ≤ random) → smentisce anche la
tesi "fresh≫tested" dei materiali. Con il random *structure-free* i livelli reagiscono spesso **meno del
vuoto** → coerente con "i livelli sono dove il prezzo rompe/consuma liquidità, non dove rimbalza".

**Robustezza tolleranza:** il null tiene a **0.10·ATR** (v1, H1) **e** a **0.20·ATR** (v3, H4/D1/W1) →
non è un artefatto della soglia. **Totale ricerca livelli: v1(96)+v2(48)+v3(240) = 384 trial
pre-registrati, 0 edge.** "Il prezzo reagisce ai livelli come zona" è **falsificato a fondo, su ogni
timeframe e con la metodologia dei nostri stessi materiali.** Libro chiuso senza rimpianti. **Pivot** a
strategie **non** level-based (razionale economico/peer-reviewed) — da decidere con l'utente.

---

## 2026-07-07 — Ricerca livelli v2 (volume): 0/3 concetti. Libro CHIUSO (144 trial, 0 edge).

Testata l'ultima famiglia rimasta (concetti **volume**, tick-proxy), stesso protocollo pre-registrato
([addendum](../magazzino/registro/documenti/LEVEL_RESEARCH_PREREGISTRATION.md)): POC/VAH/VAL, VWAP, anchored VWAP × 16 asset.
**Nessuno batte il random distance-matched** — breadth 0/16 ciascuno, pooled reale≈random (POC 30.1
vs 30.5 CI[−0.8,+0.1]; VWAP 30.6 vs 30.5 CI[−0.7,+1.0]; AVWAP 29.7 vs 29.7 CI[−0.5,+0.4]). **0 celle
"battono" su 48** (attese per caso ~2.4). Caveat dichiarato: volume = tick-proxy su tutti gli asset.

**Conclusione (regola pre-registrata).** v1 (6 OHLC) + v2 (3 volume) = **9 concetti × 16 asset = 144
trial, 0 sopravvissuti.** La premessa "il prezzo reagisce ai livelli come zona" è **falsificata in modo
ampio e a prova di p-hacking**. **Libro livelli-come-zona-di-reazione CHIUSO. Pivot.** Unico angolo mai
testato (e volutamente non aperto: alto rischio DoF/overfit) = livelli come *filtro condizionale* dentro
un contesto direzionale/sessione — NON è "reazione al livello", è un'altra ipotesi. Motore
`analysis/level_research/` resta riusabile per qualsiasi nuovo concetto (basta dichiararlo nuovo trial).

---

## 2026-07-06 — Ricerca livelli v1: NESSUN concetto batte il random (0/6). Pivot.

**Contesto.** Dopo il NO-GO del conf=2 (sotto), abbiamo rifondato la domanda: *quali criteri trovano
livelli dove il mercato reagisce davvero?* Test **pre-registrato**
([docs/LEVEL_RESEARCH_PREREGISTRATION.md](../magazzino/registro/documenti/LEVEL_RESEARCH_PREREGISTRATION.md)), motore walk-forward
look-ahead-safe ([analysis/level_research/](../magazzino/registro/codice/level_research/)), **6 concetti OHLC-puri** ×
**16 asset** (FX/metalli/crypto/indici, feed demo4 validato), metrica = **%REACTION|touch reale vs
random distance-matched**, CI block-bootstrap sui giorni, breadth, DSR sui 96 trial, holdout 70/30.

**Esito (TRAIN, breadth = asset che battono / testati):**
| concetto | breadth | pooled %REACT reale vs random | CI95 diff | esito |
|---|---|---|---|---|
| swing S/R | 1/16 | 29.0% vs 29.8% | [−1.1, −0.6] | peggio del random |
| PDH/PDL | 0/16 | 28.8% vs 30.5% | [−2.4, −1.2] | **peggio** (rotti più del caso) |
| order block | 3/16 | 30.0% vs 29.6% | [+0.0, +0.9] | pool>0 ma breadth<50%, ~0.4pt |
| FVG | 0/16 | 29.6% vs 29.8% | [−0.5, +0.2] | nullo |
| round number | 0/16 | 29.4% vs 30.1% | [−1.1, −0.3] | peggio del random |
| EQH/EQL | 0/16 | ~nullo | — | nullo |

**DSR/molteplicità:** 4 celle "battono" su 96; falsi attesi per caso a CI95 = 0.05·96 ≈ **4.8** →
osservati ≤ attesi = **rumore**. La %REACTION è ~29-30% ovunque, **identica** tra livello "vero" e
punto arbitrario alla stessa distanza.

**Decisione (regola pre-registrata attivata).** Nessun concetto sopravvive → a questa risoluzione
**i livelli non sono zone di reazione**: la posizione "strutturale" non aggiunge nulla oltre la
distanza. Generalizza il conf=2 su 16 asset × 6 concetti. **Non forziamo edge dove non c'è → Pivot.**

**Scope onesto (NON falsificato):** (a) concetti **volume** (POC/VWAP/TPO), rimandati a v2 (proxy su
FX); (b) livelli come **filtro condizionale** in un contesto direzionale/sessione (non zona di reazione
unconditional); (c) altri timeframe/orizzonti. Unici spiragli prima di chiudere il libro "livelli".

---

## 2026-07-05 — Level Analyzer conf=2 (fade): **NO-GO forward** (i livelli ≠ zone di reazione)

**Decisione.** Il fade sistematico dei livelli conf=2 (XAU+BTC) è **NO-GO**. Analisi con 3 agenti
Fable indipendenti (criteri di reazione dai materiali · audit fallacie · misura reazione-vs-random)
su 101 record forward (18-06 → 05-07-2026, 81 riconciliati).

**La prova decisiva = misura DIRETTA dei livelli** (indipendente dalla meccanica del trade): i
livelli conf=2 **non reagiscono più di livelli casuali** alla stessa distanza (BTC 18.5% vs 22.5%,
CI include 0; con baseline a 0.3–6 ATR reagiscono *meno* del caso); **~63% dei touch finisce in
break**. La classificazione livello→esito è forte (REACTION→67% win, BREAK→13% win): i livelli sono
in maggioranza cattivi. Coerente col trade E[R]=−0.37R (CI esclude 0).

**Il trade da solo NON basta a concludere (audit).** Il forward NON testava la strategia validata:
24/7 vs sessione 06–21 (61/101 fuori finestra), livelli "appena nati" ricalcolati sulla barra in
formazione (repaint → fade del momentum), XAU su **GC=F futures** (spec: spot), exact-touch vs fill
tollerante. Inoltre "conf=2" NON era 2 nature diverse (47/101 = stessa natura doppia; `cluster_confluence`
conta i membri) e il backtest "+0.15R" era esso stesso debole (CI iid su trade clusterizzati,
selezione post-hoc del bucket). → il −0.37 del trade è confondato, MA la misura diretta (C)
falsifica il **concetto** alla radice: non serve "fixare il protocollo e ri-fadare".

**Razionale.** N-esimo negativo custom (cfr. London Breakout, TSMOM, Stock Selector, sweep+reclaim,
regime gate). Il workflow ha fatto il suo lavoro: refutato strategia **e** la sua validazione debole,
prima dei soldi veri. Il Level Analyzer va **sospeso** (stop `run` sul server); il workflow
(capture→reconcile→gate + agenti) è l'asset riusabile che resta.

**Reverse/breakout anch'esso REFUTATO (check `breakout_check.py`, 13y/6y):** tradare la direzione
OPPOSTA alle zone conf=2 è **catastrofico** (XAU −0.78 / BTC −0.70 / EUR −0.77, win 11-16%), molto
PEGGIO del random → nessun edge inverso, le zone non sono neanche livelli di breakout. Chiude
"tradare questi livelli in qualunque direzione". NB tensione: nel **backtest** il fade batte il
random (+0.19 vs −0.16) ma NON regge **forward** (−0.37) → edge in-sample fragile/overfit + protocollo
forward rotto. C'è debole struttura mean-reversion in-sample (il reverse-catastrofico lo conferma),
troppo fragile per la meccanica grezza e diluita dal blob conf=2.

**Segnali deboli conservati (non azionabili, n piccolo):** natura **OB** sopra media (33% reaction,
n=21) e regime "transizione" (n=13); **FVG** (5% reaction, 90% break) e regime "range" (0/18) = rumore.
XAU inconcludente (futures + n=29). **Bug noti:** conteggio no_fill nel gate (fill reale ~83%), fill/exit
idealizzati (−0.37 = upper bound).

→ Analisi: [`analysis/trading-bot-eval/level_reaction_analysis.py`](../magazzino/registro/codice/trading-bot-eval/level_reaction_analysis.py) ·
spec [`LEVEL_ANALYZER_SPEC.md`](../magazzino/registro/codice/trading-bot-eval/LEVEL_ANALYZER_SPEC.md) ·
workflow [`docs/TRADING_WORKFLOW_DESIGN.md`](../magazzino/dormienti/docs/TRADING_WORKFLOW_DESIGN.md)

---

## 2026-06-14 — OctoBot (traccia crypto): **DORMIENTE**

**Decisione.** La traccia **OctoBot / crypto-automation** è messa in **stand-by (dormiente)**, non
archiviata: rispolverabile in futuro se si riapre esplicitamente un fronte crypto. **Emenda la priorità
del 2026-05-30** (sotto), dove OctoBot era #1.

**Razionale.** Dopo il pivot di giugno 2026 il lavoro reale è su **forex/XAUUSD via MT5** (signal copier
mentori, prop), **quant** (quant-review, metriche, backtest) e **investing passivo**. OctoBot è
**crypto-only** (esecuzione via ccxt, nessun MT5/forex) → non serve lo stack attuale. La priorità "#1
OctoBot" era anteriore a questo pivot. La review della repo forkata conferma: i pezzi che sembravano
combaciare (TelegramSignalEvaluator, modulo `signals/`) sono esempi banali / plumbing interno crypto, meno
adatti del nostro `signal_copier`.

**Condizione per riaprire.** Quando (a) si decide consapevolmente di aprire un fronte crypto-automation
**E** (b) c'è slack-time dopo milestone-1 forex. Allora OctoBot torna candidato come executor crypto.

→ Review: `github_repo_reviews/OctoBot.md` (memoria di lavoro) · Stage storico: Stage 6 della vecchia ROADMAP (cancellata il 2026-11-09, resta in git)

---

## 2026-06-14 — Terzo secchio (sleeve trend/managed-futures): **RIMANDATO a fase 2-3**

**Decisione.** Il pilastro investing resta a **due secchi** (buffer + All-World PAC) in fase di
accumulo. Lo *sleeve* trend-following / managed-futures — idea emersa dal materiale
volatility-drag / orthogonal-streams (QuantGuild) — **non si aggiunge ora**: è uno strumento di
**riduzione del drawdown**, quindi appartiene alla **fase 2-3** del glide-path (preservazione),
dove il piano già prevede una quota "difensiva". Quando ci si arriverà, va valutato come
**diversificatore del secchio difensivo accanto/al posto dei bond** (che nel 2022 hanno fallito la
diversificazione, correlazione salita coi tassi), **mai con leva**, **mai come "batti il mercato"**.

**Razionale.** (1) **Phase mismatch decisivo**: in accumulo il drawdown è un ALLEATO (il DCA compra
a sconto) → pagare carry negativo / CAGR inferiore per assicurarsi contro un non-rischio è sbagliato
ora (guardrail quant §3 del piano). (2) Il **principio** è solido (stream ortogonale R²≈0 → meno
drawdown → meno volatility drag → meglio geometrico; il trend-following fu orthogonale/positivo nel
2022 quando i bond fallirono), ma la **ricetta** commerciale (leva + hedge-leg "batte SPY") è un
singolo backtest in-sample non robusto. (3) **Praticità retail-IT**: gli strumenti canonici
(DBMF/KMLM) sono **US-domiciled** → estate tax + non-armonizzati + fisco complesso; opzioni UCITS
sottili, da verificare al momento. (4) La **base non è ancora costruita**: il piano a 2 secchi non
ha ancora i numeri (categoria A) → non aggiungere il layer più avanzato prima delle fondamenta.

**Condizione per riaprire.** Quando (a) il pilastro passivo è numericamente vivo **E** (b) si entra
in fase 2-3 del glide-path **E** (c) esiste un veicolo UCITS trend/managed-futures verificato (TER,
AUM, domicilio) → valutarlo come quota **modesta** del difensivo, misurandone il contributo reale a
drawdown/correlazione, **non** con leva.

**Corroborazione esterna (2026-06-14, review GitHub).** Il `ManagedFuturesAnalyzer` di FinceptTerminal
(impostazione standard CFA) classifica i managed futures come *"The Flawed"*: i benefici di crisis-alpha
**non giustificano** i costi (2&20), cita capacity constraints, e suggerisce **replica via ETF
trend-following low-cost o di saltare del tutto**. Converge con la nostra decisione (fee drag vs
crisis-alpha) e con la cautela sul singolo backtest levered-hedge. Da rileggere quando si riapre lo
sleeve in fase 2-3 → `github_repo_reviews/FinceptTerminal.md` (memoria di lavoro).

→ [docs/INVESTING_PILLAR_PLAN.md §3b](../esercizio/pac/INVESTING_PILLAR_PLAN.md) ·
teoria [fondamenti_tecnici/05_portfolio_rischio](../magazzino/fondamenti_tecnici/05_portfolio_rischio/principles.md) ·
caveat evidenza [fondamenti_tecnici/08_asset_allocation_passiva](../magazzino/fondamenti_tecnici/08_asset_allocation_passiva/principles.md)

---

## 2026-06-02 — Due tracce parallele + pivot Stock Selector → TAA risk-management

**Decisione.** Il lavoro procede su **due strade parallele**, non più in catena unica:
1. **Esecuzione/dati**: Telegram signal copier, OctoBot, Confluence automatica.
2. **Quant/investing**: parte dai **dati e dall'infrastruttura dello Stock Selector**.

Quando un fronte non ha lavoro attivo (solo raccolta dati), si avanza sull'altro. Questo
**emenda** la catena di priorità del 2026-05-30 (sotto): non un ordine rigido, ma due tracce
concorrenti. Vincolo invariato: **non promuovere nulla a capitale reale** finché la milestone-1
(mese demo positivo) non è raggiunta; il lavoro investing resta **validazione**, non operatività.

**Pivot Stock Selector.** Lo stock-picking cross-sezionale nell'SP500 è **falsificato**
(IC momentum ~0 a 12y, score fondamentale anti-predittivo — vedi review). Lo Stock Selector
pivota verso un **motore di asset-allocation tattica (TAA)** = gestione del rischio fattoriale
β<1 (timing dell'esposizione + dual-momentum cross-asset), **non** ricerca di alpha da selezione.
Layer 2-3 (selezione titoli) **congelati**; Layer 4 (multi-mercato) futuro.

**Correzione dati.** Per i backtest PIT survivorship-free i vendor sono **Sharadar SF1 / Norgate**,
**non Interactive Brokers** (che non fornisce titoli delistati → survivorship bias). IB resta
valido solo per l'esecuzione live. Acquisto dati rimandato finché il Layer 1 (gratis: ETF +
FRED) non supera il gate `/quant-review`.

→ Design + merge review a 5 agent: [docs/INVESTMENT_ALGO_DESIGN.md](../magazzino/dormienti/docs/INVESTMENT_ALGO_DESIGN.md) ·
Review dati: [docs/reviews/stock_selector-2026-06-01.md](../magazzino/registro/referti/stock_selector-2026-06-01.md)

---

## 2026-05-30 — Ordine di priorità del workspace

**Decisione.** Priorità in quest'ordine: **(1) OctoBot** → **(2) dati da Confluence + Telegram
signal copier** → **(3) prop firm** (anticipata dai segnali, se i dati reggono) → **(4) strategie
automatiche custom (IN FONDO)**.

**Razionale.** Concentrare l'energia su ciò che è già pronto a produrre dati/segnali invece
di disperdersi a costruire nuove strategie custom. Le strategie/agenti custom (incl. tutti i
*blueprint* in `fondamenti_tecnici/blueprints/`) restano backlog finché OctoBot e la raccolta
dati non sono completi. **Non riproporre dev custom finché OctoBot non è completo.**

---

## 2026-05-2x — Telegram Signal Copier: demo full-auto, prop rimandata

**Decisione.** Il copia-segnali (2 canali mentori → MT5) gira in **demo, full-auto**. La prop
sui segnali è **rimandata** (anticipabile se i dati demo reggono, vedi priorità sopra).

**Razionale + caveat.** Fase di test per validare parsing + risk gate prima di rischiare capitale.
Attenzione **compliance copy-trading** lato prop firm (alcune vietano la copia di segnali terzi).
Architettura: Telethon → parser → risk gate → MT5. I segnali mentori sono oggi **semiautomatici
in test** ma il target è la **piena automazione**.

→ Codice: [signal_copier/](../esercizio/signal_copier/) · Test: [tests/test_signal_copier.py](../motore/tests/test_signal_copier.py)

---

## 2026-05-30 — London Breakout: **NO-GO** (archiviata)

**Decisione.** London Open Breakout EA **archiviata**. Non si promuove a capitale reale.

**Razionale.** Quant review: su 686 trade (2020–2026) PBO alto, DSR non significativo, e l'edge
percepito dal regime gating era **look-ahead** (label calcolato sul close dello stesso giorno).
Il codice resta conservato in `mql5/` ma non è deployabile.

→ Review: [docs/reviews/london_breakout-2026-05-29.md](../magazzino/registro/referti/london_breakout-2026-05-29.md) ·
Postmortem: [docs/reviews/london_breakout-postmortem-2026-05-30.md](../magazzino/registro/referti/london_breakout-postmortem-2026-05-30.md)

---

## 2026-05-2x — Caveat look-ahead della regime timeline

**Decisione/Regola.** `data/regime_timeline_gbpusd.csv` ha il label calcolato sul **close del
giorno stesso** → usarlo **SOLO con lag 1 giorno** per strategie intraday, altrimenti si gonfia
l'edge. È stato il cap della quant-review di London Breakout.

**Razionale.** Evitare look-ahead bias (vedi [fondamenti_tecnici/04_quant_metodologia/](../magazzino/fondamenti_tecnici/04_quant_metodologia/)).

---

## 2026-05-29 — TSMOM USDJPY: **NO-GO / dati insufficienti**

**Decisione.** TSMOM single-asset (USDJPY D1) **non promosso**.

**Razionale.** 38 trade, DSR ≈ 0, l'edge dipendeva da 1 trade (regime 2021-22); sotto-campione
2024-26 negativo. Possibile rivalutazione solo in versione **multi-asset** con campione adeguato.

→ Review: [docs/reviews/tsmom_jpy-2026-05-29.md](../magazzino/registro/referti/tsmom_jpy-2026-05-29.md) ·
[docs/reviews/tsmom-multiasset-2026-05-30.md](../magazzino/registro/referti/tsmom-multiasset-2026-05-30.md)

---

## 2026-05-24 — Quant Reviewer come gate decisionale

**Decisione.** Le decisioni promuovi/scarta strategia passano da una **quant-review formale**
(`/quant-review`), non da impressioni. Pipeline: dati live → quant review → modifica codice.

**Razionale.** Dopo 2 settimane live (London: 2 trade; Confluence: 0 trade per attrito operativo)
serviva un metro statistico (PBO, DSR, walk-forward, MC permutation).

→ `agents/quant_reviewer.md` (ritirato il 2026-10-13: vedi la voce 2026-10-13 (3)) · [core/quant_metrics.py](../motore/core/quant_metrics.py) ·
[docs/QUANT_REVIEW_PROTOCOL.md](../motore/metodo/QUANT_REVIEW_PROTOCOL.md)

---

## 2026-05-24 — Confluence manuale → opportunistica

**Decisione.** La Confluence **manuale** (weekend planning + `levels.yaml`) è **opportunistica**:
nessun obbligo settimanale. L'energia è sull'**automazione** (`confluence_auto/` shadow run).

**Razionale.** L'attrito operativo del planning weekend produceva 0 trade. Meglio investire
sull'estrazione algoritmica dei livelli e raccogliere dati di confronto manuale vs algoritmico.

→ Concetti: [TRADING_PRINCIPLES.md](../magazzino/fondamenti_tecnici/TRADING_PRINCIPLES.md) · [strategies/confluence_auto/](../magazzino/dormienti/strategies/confluence_auto/)
(il vecchio `WEEKEND_CHECKLIST.md` — procedura manuale livelli→`levels.yaml`→VPS — è stato eliminato il 2026-06-14)

---

## 2026-05-05 — Pivot architetturale (ibrido Python/MQL5, 3 componenti)

**Decisione.** Architettura ibrida a **3 componenti indipendenti, 3 habitat, zero bridge**:
1. **Confluence Levels** (Python) — solo notifica — VPS Linux Hetzner.
2. **Expert Advisor MQL5** (es. London Breakout, archiviato) — esecuzione automatica — MetaQuotes VPS.
3. **Stock Selector** (Python) — tool offline — PC di casa.

**Razionale.** Disaccoppiare deployment e failure mode; niente VPS Windows/RDP; niente sync
Python↔MQL5. Sostituisce il piano monolitico pre-pivot.

→ Architettura: [docs/ARCHITECTURE_v2.md](../magazzino/dormienti/docs/ARCHITECTURE_v2.md) ·
Operatività: [docs/OPERATIONAL_GUIDE.md](../magazzino/dormienti/docs/OPERATIONAL_GUIDE.md) ·
Doc storico pre-pivot: [docs/STAGE2_TESTING_PLAN.md](../magazzino/dormienti/docs/STAGE2_TESTING_PLAN.md)

---

## Principio trasversale — Edge condizionato alla strategia

Nessuna fase di mercato è tradabile/non-tradabile **in assoluto**: l'edge è condizionato alla
strategia + regime. Il backtest da solo **non basta** — triangolare con razionale economico e
walk-forward. Vedi [fondamenti_tecnici/03_regimi_macro/](../magazzino/fondamenti_tecnici/03_regimi_macro/) e
[fondamenti_tecnici/04_quant_metodologia/](../magazzino/fondamenti_tecnici/04_quant_metodologia/).

---

## Principio trasversale — Mappa dei modelli (gestione dei conflitti tra teorie)

I mercati non sono scienza esatta: **non esiste l'equazione madre** che spiega/predice tutto.
Quando due fonti o teorie si contraddicono, il nostro compito **NON è eleggere un vincitore
universale** ("X è più giusto di Y"). Si registra **ogni modello con le sue CONDIZIONI di
validità** e si rende il conflitto **esplicito**, così la decisione operativa sceglie il modello
che calza il contesto. È l'estensione naturale del principio "edge condizionato" qui sopra.

**Model card minima** per ogni claim in conflitto:
`{ claim · fonte · condizioni (regime/asset/timeframe/assunzioni) · contraddice · stato (attivo/reference/parcheggiato) }`

**Esempi svolti** (i due conflitti già emersi nel materiale):
- *"Il backtest è inutile / è overfitting"* (Roan, Quant Guild) **vs** *"misura con DSR/PBO/
  walk-forward"* (López de Prado, nostro quant). **Non** è una contraddizione: vale separando
  *non curve-fittare una regola di timing* (vero) da *non misurare distribuzioni / non falsificare*
  (falso). Condizione: il backtest serve a **falsificare e misurare proprietà distributive**, non
  a *scoprire* la regola.
- *"Vendi il volatility risk premium"* (IV sovrastima RV in media) **vs** *"compra convexity /
  long-vol"* (mitiga il drag nei crash). Entrambe vere secondo **regime/timing**: vendi il premio
  in mercato normale, l'assicurazione paga nei tail.
- *"Il rischio forward non è misurabile con modelli e dati storici: vince la profondità
  qualitativa/esperienza"* (fonte: appunti 2026-08-04, blocco risk-mispricing) **vs** la nostra
  **pre-registrazione + gate statistici**. Si separa per **dominio**, non per merito:
  la fonte parla di **scommesse discrezionali concentrate** su singola entità ($n=1$, nessun
  campione disponibile, l'edge *è* la profondità informativa); noi facciamo **regole sistematiche
  ripetibili** su strumenti liquidi (il campione esiste, il fallimento dominante è l'overfitting).
  **Condizione operativa: il qualitativo genera ipotesi ed enumera direzioni di rischio — non
  valida mai.** Nessun ragionamento qualitativo promuove una strategia bocciata dai gate; nessun
  "aggiornamento bayesiano" sugli stessi dati già usati per il test. Il tassello **utile** della
  fonte (pre-mortem sulle direzioni principali di rischio) è distillato in
  [fondamenti_tecnici/04_quant_metodologia/](../magazzino/fondamenti_tecnici/04_quant_metodologia/) §9 — copre
  proprio ciò che il backtest non può interrogare (key-man, compliance, rottura tecnica).

- *"Genera 10.000 strategie e tieni le 25 che sopravvivono"* (ricerca di massa, StrategyQuant e
  affini) **vs** *"una ipotesi per volta, pre-registrata, con budget di trial"* (nostro
  [STRATEGY_LIFECYCLE](../motore/metodo/STRATEGY_LIFECYCLE.md)). **Non si elegge un vincitore**: le due scuole
  pagano la **stessa** tassa di molteplicità in **posti diversi**. La ricerca di massa la paga in
  **deflazione** — con N grande il DSR alza la soglia al punto che serve un effetto molto forte per
  sopravvivere; la nostra la paga in **copertura**, perché esplorando poco possiamo semplicemente non
  incontrare mai l'edge. Nessuna delle due è gratis.
  **Condizione di validità**: la ricerca di massa è legittima **solo se** la molteplicità è
  effettivamente contabilizzata (DSR sul numero **vero** di candidati, PBO/CSCV su best-IS vs
  mediana-OOS) e l'holdout è aperto una volta sola. Senza quelle, "25 su 10.000" è indistinguibile
  dal rumore. **Nota autocritica**: il nostro repo ha talvolta letto "il data mining è male" come
  "non cercare". La formulazione corretta è **"cerca pure, ma deflaziona sul numero vero e non
  toccare l'holdout"** — e gli strumenti per farlo li abbiamo già in
  [`core/quant_metrics.py`](../motore/core/quant_metrics.py). Fonte del conflitto: Noel T./SQX, 2026-08-17.
- *"L'analisi tecnica non si può confutare: non puoi rigiocare lo stesso evento tecnico 10.000
  volte, e comunque non sono obbligato a usarla sempre"* (Quant Guild, #119, distillamento
  2026-09-17) **vs** i nostri **384 trial pre-registrati** che hanno chiuso la ricerca sui livelli
  ([[project_level_research_v1_null_2026_07_06]]). **Si separa per oggetto, non per merito.**
  L'argomento è **corretto** su un punto: un backtest meccanico falsifica **quella regola
  meccanica**, non l'abilità di chi la applica **selettivamente**; sono due ipotesi diverse.
  È **insufficiente** su un altro: da ciò non segue che l'abilità discrezionale sia
  **inosservabile** — è osservabile con il **track record prospettico pre-registrato** di quello
  specifico operatore, che è esattamente la strada già percorsa sui segnali del mentore
  ([[project_mentor_signals_edge_2026_07_08]]: direzione giusta 67-72% vs 32% casuale, stabile su
  6 mesi, robusta al ritardo). **Condizione operativa**: il NULL sui livelli **resta valido e non
  si riapre** (il suo bersaglio erano regole meccaniche); e **nessun** NULL meccanico va citato
  come prova contro un operatore discrezionale — per quello serve il suo track record prospettico.
- *"Non è la domanda se io possa generare alpha in modo consistente e statisticamente
  significativo"* (Quant Guild, #25, analogia del fuoricampo: *"devi solo essere in posizione di
  batterlo"*) **vs** `docs/STRATEGY_LIFECYCLE.md` + [[feedback_mass_search_vs_preregistration]].
  **Si separa per problema.** La fonte parla da **allocatore con mandato**: opera comunque, il suo
  problema è l'**esecuzione** e la sopravvivenza in posizione, e lì presidiare il processo (la
  "media battuta") è la mossa giusta. Noi abbiamo il problema opposto, la **selezione**: decidere
  **se accendere** una strategia. In una distribuzione a coda destra il singolo esito eccezionale
  è **esattamente** ciò che il rumore produce (~0,25% di falsi passaggi × 10.000 candidati ≈ 25
  "fuoricampo" dal nulla). **Condizione operativa**: per decidere se accendere, la significatività
  corretta per molteplicità **è** la domanda; il criterio "resta in posizione" vale **dopo**, sul
  capitale già allocato.
- *"Portfolio engineering con gamba di copertura e monetizzazione del drawdown: batte il
  portafoglio non coperto sul lungo periodo"* (Quant Guild, #47/#38/#29; e nella variante KMLM
  anche dagli appunti `Petrodollar ed ETF.txt`) **vs** il pilastro passivo deciso
  ([[project_stock_selector_eval_2026_06]], `docs/INVESTING_PILLAR_PLAN.md`).
  **CHIUSO il 2026-09-17** con una passata mirata di 7 video
  ([`copertura.md`](../magazzino/fonti/sorgenti/insight_da_yt/_triage/quantguild/copertura.md), criteri
  dichiarati **prima** della lettura). Motivi: il costo della protezione non e' mai prezzato in 10
  video; la regola di monetizzazione e' **dichiaratamente non pubblicata** (sta in un corso a
  pagamento); l'unica dimostrazione numerica e' **sbagliata** (crescita geometrica dichiarata 0% con
  mu=15% e sigma=30%: sono +10,5%; per azzerarla servirebbe sigma=54,8%).
  🔧 **Condizione di pareggio ricavata da noi**, valida per **entrambe** le varianti: una gamba che
  costa `c` all'anno e porta la volatilita' da `sigma` a `k*sigma` si ripaga con la sola riduzione
  dell'erosione **solo se `sigma > sqrt(2c/(1-k^2))`** — con c=2,5% e k=0,5 serve **sigma > 25,8%**,
  mentre un azionario diversificato sta a 15-20% (erosione 1,1-2,0%/anno). **Il conto torna solo a
  volatilita' alta**, ed e' per questo che entrambe le fonti accoppiano la gamba alla **leva** senza
  trarne la conseguenza: non e' "aggiungi protezione al tuo ETF", e' un **pacchetto con leva**.
  **Cosa sopravvive, con condizione**: l'argomento della **perdita tripla** (lavoro + casa +
  portafoglio crollano insieme perche' condividono il fattore macro) non e' un argomento sul CAGR ma
  sulla correlazione col **capitale umano**. Condizione: *la gamba serve quando il capitale
  finanziario e' grande rispetto al capitale umano residuo* — **oggi per noi no** (capitale ~0,
  decenni di reddito, e il drawdown si ricompra con i versamenti del PAC); torna seria **a ridosso
  del decumulo**. **Stato: chiuso, non si riparcheggia.**
  **Regola generale che ne discende**: *piu' occorrenze della stessa affermazione dalla stessa fonte
  non sono conferme indipendenti*. Le conferme si contano per **fonte**, non per **occorrenza** —
  vale anche al contrario di come l'abbiamo usata in passato (le 4 conferme esterne del lead
  playground contano perche' erano **4 fonti diverse**).

Operativamente la mappa vive in due posti: il **registro di intake**
([fondamenti_tecnici/_INTAKE.md](_INTAKE.md)) traccia stato e destinazione di
ogni fonte; le **condizioni di validità** stanno accanto al concetto nel file `fondamenti_tecnici/`
che lo ospita, con cross-link al claim opposto. Regola epistemica di base: §0 di
`agents/quant_reviewer.md` (il gioco, non i giocatori; file ritirato il 2026-10-13, il principio è in
[05_portfolio_rischio](../magazzino/fondamenti_tecnici/05_portfolio_rischio/principles.md)).
