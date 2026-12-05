---
titolo: 1 · Ciclo di vita e gate
tipo: mappa
tags: [#public]
creato: 2026-10-02
compreso: spiegato
verificato_il:
metodo: spiegazione
---

# 1 · Ciclo di vita e gate

← [[00-panoramica-trad]] · componente 1 di 14

## Cosa fa

È la **regola che decide quali idee ricevono capitale**, e soprattutto quali muoiono. Non trova
strategie: le **rifiuta** finché non hanno superato una sequenza di controlli fissati in anticipo.
Il gatekeeper la riassume con una frase di un quant esterno: *"l'edge non è il modello, è la
macchina di rifiuto attorno al modello"* (`.claude/agents/quant-gatekeeper.md`, righe 28-31).

È fatto di quattro pezzi:

| Pezzo | File | Ruolo |
|---|---|---|
| **La legge** | `motore/metodo/STRATEGY_LIFECYCLE.md` | il loop, cosa conta come tentativo, i verdetti possibili, quando si uccide |
| **La procedura di misura** | `motore/metodo/QUANT_REVIEW_PROTOCOL.md` | gli step di una review: gradi di libertà, fill ottenibili, metriche, costi, pre-mortem, verdetto |
| **Il guardiano** | `.claude/agents/quant-gatekeeper.md` | l'agente che controlla G1 e G2 e **blocca**; non decide il verdetto, che dichiara Matteo |
| **Il contatore** | `motore/core/trial_ledger.py` + `decisioni/trial_ledger.json` | quanti tentativi ha speso ogni famiglia, e quale Sharpe servirebbe ancora. *Cos'è una famiglia*: un'ipotesi con il suo razionale; dal 08/10 due indicatori che misurano la **stessa grandezza** sono la stessa famiglia (`STRATEGY_LIFECYCLE.md` §3), così cambiare indicatore non ricarica il budget |

## Perché esiste

Un ciclo "provo, misuro, correggo, riprovo" è giusto in ingegneria, ma su un **dataset storico
fisso** diventa una macchina per produrre falsi positivi: ogni giro è un tentativo in più, e
scegliere la variante migliore tra molte significa selezionare rumore (`STRATEGY_LIFECYCLE.md`,
righe 3-8). Il documento nasce il **04/08/2026**, dopo mesi in cui il loop girava senza freni:

- la **ricerca livelli** è arrivata a 384 tentativi su tre round prima di essere chiusa; con un
  budget dichiarato sarebbe morta un round prima (§6b);
- il **FADE** ha retto due mesi su un edge che esisteva solo per un difetto di esecuzione, il
  *fill fantasma* (§6a.1, `QUANT_REVIEW_PROTOCOL.md` Step 3bis).

## Il loop in sei passi

1. **Ricerca e formulazione.** Un razionale economico (chi sta dall'altra parte, e perché continua
   a perdere) e un'ipotesi falsificabile. Le fonti esterne entrano solo da qui, passando da
   `decisioni/_INTAKE.md` (§8). **Dal 03/10 questo passo ha un metodo**:
   `magazzino/fondamenti_tecnici/09_fonti_di_vantaggio/principles.md`. *Cosa fa*: prima di cercare candidati
   si sceglie la classe di vantaggio (premio, flusso forzato, errore comportamentale, informazione,
   velocità) e si risponde a nove domande in ordine (§4). *Input*: un'idea o una fonte. *Output*:
   un'ipotesi con classe, "chi paga", accessibilità e potenza già verificate, pronta per il
   template e la G1, oppure uno stop motivato. *Come si rompe*: se lo si salta si torna a cercare
   per elenco; e la griglia è una bozza di Claude in quarantena, da confermare con le fonti del suo §6.
   **Dal 08/10, per gli indicatori tecnici** (materiale TradingView incluso):
   `magazzino/fondamenti_tecnici/10_indicatori_tecnici/principles.md`. *Cosa fa*: riconduce ogni indicatore a
   una di sei grandezze (tendenza, spostamento dalla media, volatilità, volume, livelli, forma della
   candela), ne eredita il verdetto della letteratura e dei nostri test, e lo smista con sei domande
   (§10: grandezza, ridisegno, prezzi veri, ancore scelte a occhio, chi paga, quante varianti).
   *Input*: un indicatore o uno script Pine. *Output*: tenere, cautela o scartare, con il motivo.
   *Come si rompe*: se si contano come candidati diversi due indicatori della stessa grandezza; ed è
   in quarantena, con molte fonti lette solo come sintesi del motore di ricerca.
   **Dal 25/10, per le idee che nascono nell'hub** (`claude-brain`: appunti di Matteo, studio, geopolitica):
   `motore/metodo/STRATEGY_LIFECYCLE.md` §8, "Ingresso dall'hub". *Cosa fa*: una scheda di sei campi (fonte unica nell'hub,
   provenienza, controllo contro il repo, dati gia' guardati, misura fatta nell'hub, baseline previsto) da compilare
   prima delle nove domande del modulo 09; ci si ferma al primo campo che manca. Per la geopolitica chiede la misura
   del registro delle previsioni (Brier contro un riferimento, registro intero, criterio scritto prima). *Input*: un
   file in `decisioni/Da distillare/`. *Output*: respinta, parcheggiata, rimandata all'hub o accettata, ognuna col suo registro.
   *Come si rompe*: se un'idea dell'hub salta la scheda, i dati che Matteo ha gia' guardato nell'hub possono finire a
   fare da holdout; le ipotesi dall'hub hanno un budget loro di 1 pre-registrazione a trimestre (25/10), controllato dal
   contatore (`binario: "hub"`): se il campo manca, l'ipotesi finisce nella quota delle strategie. Il gatekeeper la controlla alla G1 (punto 10).
2. **[G1] Pre-registrazione**, *prima* di guardare i dati: ipotesi, metriche e soglie numeriche,
   baseline random, **budget di tentativi**, divisione dei dati, costi, criteri di morte,
   condizione di fill. Se manca anche una sola voce il gatekeeper blocca (gatekeeper, righe 85-115).
3. **Backtest e rifinitura solo sul TRAIN** (~70% dei dati). Ogni rifinitura spende tentativi.
4. **[G2] Holdout sigillato** (~30%): si apre **una volta per famiglia**, non per variante. Se lo
   guardi e poi rifinisci, è diventato train (§2).
5. **Verdetto**, dichiarato da Matteo: GO, LEAD, NO-GO, CLOSED, oppure "dati insufficienti", che non
   è un verdetto (§5).
6. **Dopo il verdetto.** Un LEAD richiede una nuova pre-registrazione e un **forward** sul futuro
   (se l'holdout era gia' tutto il campione, come per Gump, il contatore lo accetta solo con
   `gate_finale: "forward"` scritto prima dell'esito, `motore/core/trial_ledger.py`, funzione `verifica`),
   l'unico dato davvero pulito e rinnovabile. Una strategia che ha già capitale si giudica contro
   la distribuzione dei suoi drawdown attesi, non contro l'umore (§8bis).

## Le regole che contano di più

- **Cosa costa un tentativo** (§3): correggere un bug o rendere l'esecuzione più realistica è
  **gratis**; cambiare parametro, asset o timeframe dopo aver visto l'esito, o aggiungere un filtro,
  **costa**. Il test operativo: *avresti fatto questa modifica se il risultato fosse stato positivo?*
  Se la risposta è no, è p-hacking (§4).
- **Fill ottenibile** (Step 3bis, bloccante): il prezzo a cui il backtest compra doveva essere
  ancora disponibile quando avremmo potuto agire. Senza la percentuale di fill non ottenibili
  **non c'è verdetto**, né positivo né negativo.
- **Baseline random** (gatekeeper, Checklist 1): ogni risultato si confronta con ingressi casuali
  a parità di asset, lato, rischio, periodo e regola d'uscita. *"Una soglia assoluta senza
  baseline non è una soglia."*
- **Kill duri** (§6a): difetto di metodo, non batte il random, negativo sulla maggior parte di
  asset e periodi, muore sui costi, instabile ai parametri, razionale falsificato. Nessun parametro
  li ripara.
- **Kill di budget** (§6b): massimo **3 round di rifinitura** per famiglia; budget di tentativi
  esaurito; **futilità** (sotto un certo Sharpe il risultato non potrà mai essere significativo,
  qualunque cosa si faccia).
- **Una famiglia chiusa non si riapre** con un ritocco o "più dati": solo con evidenza esterna
  nuova (§7).
  Dal 04/11 (DECISIONS 2026-11-04) il §7 dice anche **come**: una riapertura somma i trial a quelli vecchi
  e consuma una quota (§7a); una famiglia chiusa si può **registrare in avanti** a 0 trial, con la stessa
  regola e la soglia dichiarata prima (§7b); un'ipotesi nata dai descrittivi di un test ha una sola
  conferma, solo su dati nati dopo (§7c), e intanto sta parcheggiata nel backlog con una scadenza.
- **Perché una famiglia è chiusa** (§5, dal 04/11): il contatore lo scrive nel campo `motivo_chiusura`.
  `refutata` vuol dire che il test poteva vedere l'effetto e lo ha escluso; `potenza` che non poteva
  vederlo (NON DIMOSTRATO, con l'MDE); `criterio` e `metodo` che il test non è una prova. Se le fonti
  non lo dicono il campo resta vuoto, e la tabella mostra `?`.
- **Due binari per la gestione del rischio** (§4quater, dal 06/10): ogni test riporta il binario a
  **rischio fisso 1R**, l'unico su cui si dà il verdetto, e gli overlay della libreria fissa di
  `motore/core/sizing.py`. Un overlay non salva un NO-GO; in prop si legge `ev_vs_zero`, mai l'EV da solo.
  Componente 14: [[14-prop-lab-e-doppio-binario]].
- **Quattro domande in più, non bloccanti** (gatekeeper, Checklist 9, dal 13/10): crescita geometrica e Kelly,
  Sharpe sopra 2 come campanello, regime, contributo al book. Vengono dal primo revisore, ritirato quel giorno;
  finiscono fra le riserve e non cambiano nessun gate.
- **Le passate del gatekeeper non sono conferme indipendenti** (dal 05/12, DECISIONS 2026-12-05; Taleb,
  *Antifragile*, buco (19) in `_INTAKE.md`). Il gatekeeper è lo stesso modello che scrive il lavoro e le
  correzioni: tre passate sullo stesso oggetto contano come **una fonte**. Ogni revisione chiude con la sezione
  "Fonte di questa revisione": quale passata è, e cosa deve verificare una fonte indipendente (Matteo o esterna).
  Non blocca niente: dice a Matteo dove un PASSA vale meno di quanto sembra. Caso che l'ha aperta: 30/11,
  `riapre_con`, BLOCCA, BLOCCA, PASSA sulle correzioni di Claude.
- **Strumenti** (§8ter, dall'11/11, DECISIONS 2026-11-10 e 2026-11-11): uno strumento produce una previsione,
  non trade, quindi niente baseline in R e niente DSR. Si confronta con benchmark semplici nominati prima
  (EWMA per la volatilita') con la perdita QLIKE sulla varianza realizzata, e con i test per molti modelli
  (SPA, StepM, Model Confidence Set). Nel contatore e' il **binario `strumenti`**: nessuna quota a trimestre,
  solo il tetto dei round; la famiglia divide il suo errore fra le **sottofamiglie** prima di ogni test
  (volatilita': 5% = 2,5% GARCH + 1,25% HMM + 1,25% premio di volatilita'); le varianti nate dopo un esito si
  contano ma restano esplorative. Holdout: un blocco finale di calendario comune, per la volatilita' di due
  anni, aperto una volta. Il gatekeeper lo controlla con la Checklist 10.
  **Dal 21/11** (DECISIONS 2026-11-21 (2), dopo i controlli di I2 e I3):
  - *Procedura in tre passi* (§8ter): (1) controllo delle grandezze prima di ogni dato; (2) proprieta', bersaglio,
    perdita, benchmark e potenza, con la classe dichiarata ("nessuna" per una misura di rischio; "chi paga" solo per
    un premio); (3) bozza di pre-registrazione e G1. Fra un passo e l'altro decide Matteo.
  - *"Stessa grandezza" in due letture* (§3): per **ingresso** (cosa legge l'indicatore) e per **bersaglio** (cosa
    prevede); se divergono decide Matteo. Lo stesso quando **la teoria** e la grandezza danno esiti diversi (stessa
    teoria, proprieta' prevista diversa): primo caso il GEX, in `volatilita` con parentela verso H1, senza valere come
    evidenza per riaprirla (DECISIONS 2026-11-24 (7)). *Grandezze composte*: un confronto appartiene alla famiglia della parte che
    cambia, con l'altra parte come **ingresso fisso** dichiarato prima (covarianza = correlazione × volatilita').
  - *Bersaglio diverso dalla varianza*: misura, perdita e benchmark li decide Matteo al passo 2; restano i principi di G1-G3.
  - *Ingresso fisso da un'altra famiglia*: nessun risultato per modello dell'altra famiglia sui dati del suo test;
    se e' in ridisegno su dati futuri, la regola dei dati futuri vale anche per `trad`.
  - *Riapertura come strumento* (§7a): una famiglia CLOSED fra le strategie non cambia binario; resta una riapertura,
    con quota del binario d'origine e un round.
  - *Campi `grandezze` e `parentela` nel contatore* (DECISIONS 2026-11-21 (3)): ogni famiglia dichiara le grandezze
    della sua **domanda primaria** (filtri e ingressi fissi nelle note); una famiglia che ne condivide una con un'altra
    o e' una riapertura, e allora si fa sulla stessa voce (§7a), o dichiara la `parentela` di tipo `parente` con la
    fonte (che deve esistere: voce di DECISIONS o file di pre-registrazione), altrimenti `--check` fallisce. Esenti solo
    le 14 famiglie CLOSED al 21/11, con trial e binario **congelati** (`CONGELATE_21_11`): se una cambia binario o
    scende sotto i trial di allora, `--check` fallisce. Id ripetuti = errore. Per le famiglie nate dopo, che una
    riapertura non cambi binario lo controlla il gatekeeper sul diff del contatore.
    `segnale_esterno` e' un'etichetta per i segnali copiati, fuori dalla tabella delle grandezze condivise e vietata
    agli strumenti e all'hub. Primo caso: `volatilita` dichiara la parentela con `trend_momentum` (gradiente di
    volatilita', altro bersaglio).
  - *Grandezze composte che cambiano in entrambe le parti* (Matteo): il confronto conta in tutte e due le famiglie e
    procede, ma i vincoli sui dati dell'altra famiglia restano.
  - *P6, costo di un cambio* (§8ter, DECISIONS 2026-11-21 (7)): le scelte di misura e di disegno sono prese insieme e
    rivedibili; cambiarle e' gratis prima del commit di congelamento (se nessun dato gia' visto le riguarda), una
    deviazione dichiarata dopo il commit o dopo soli conteggi, una variante contata ed esplorativa dopo perdite o
    differenziali (salvo i cambi previsti prima), vietato dopo l'holdout. Vale anche per le scelte fatte per la prima
    volta dopo un'uscita, salvo quelle rinviate in modo esplicito dal referto del passo 2. Regole di protezione (anche
    le guardie che nascondono un risultato) e verdetti non sono scelte. *Come si rompe*: se un cambio dopo le perdite viene scritto come "deviazione", il verdetto resta
    confermativo senza esserlo; il gatekeeper lo controlla con la tabella delle deviazioni.
    *Punto 5* (29/11, DECISIONS 2026-11-29 (8)): un cambio previsto "solo se" una condizione controllabile senza
    perdite (una fonte, un conteggio) si verifica **prima** del congelamento; se la condizione manca, il cambio esce
    dalla lista e il testo congelato dice cosa succede al suo posto. *Perche'*: in I3 la fonte mancava gia' il 27/11, il
    cambio e' rimasto in lista e dopo N1 due testi dicevano cose diverse (torna al passo 2 / si ferma). *Come si rompe*:
    una conseguenza scritta in piu' testi che diverge; il gatekeeper lo blocca a G1 (Checklist 10 punto 10) e a G2
    controlla che la voce di DECISIONS citi tutti i testi.
  - *Codice congelato di un ridisegno* (primo caso: `volatilita`, round 1, 28/11;
    `magazzino/registro/codice/volatilita/ridisegno.py`). Cosa fa: porta un test forward dai dati di sviluppo al
    verdetto in sette comandi a ordine obbligato (dispersione → dimensione → iniettata → processo → effetto → g9 →
    verdetto), ognuno scrive il suo esito una volta sola in `esiti/ridisegno_*.json`. Perche': ogni numero deve venire
    dal codice approvato, e un controllo non si rifa' finche' non piace. Come: la costante `COMMIT_CONGELAMENTO` (scritta
    nel commit dopo il congelamento; finche' e' vuota nessun comando parte) e `verifica_catena`, che confronta con git il
    commit di ogni comando e di ogni esito letto col congelamento, commit per commit e fusioni comprese: ammessi solo
    esiti nuovi scritti una volta (e committati prima del comando dopo), la data d'inizio del forward scritta una
    volta e non retrodatata, i file nuovi del loader del forward e il contatore (con `trial_ledger.verifica`); il
    controllo guarda solo i file che il calcolo importa (cartella, `motore/core/verifiche.py`, contatore). Prima di ogni comando:
    versioni delle librerie, sha256 dei dati, contatore coi trial gia' registrati. Fuori escono solo deviazioni,
    frequenze, MDE e conteggi (chiavi ammesse), mai medie o segni dei differenziali veri. Un nodo esce prima del forward
    se fallisce dimensione, controllo iniettato (+0,05 sui differenziali veri a media zero), G9, oppure se l'MDE reale o la
    potenza simulata dicono che due anni non bastano (D12, D14, D16), o se il processo dei positivi non si stima (D17). *Come si rompe*: un cambio al codice dopo il congelamento
    ferma ogni comando (e' voluto: serve un congelamento nuovo); un esito cancellato a mano si puo' riscrivere, ma la
    storia di git lo mostra.
  *Come si rompe*: se una grandezza viene assegnata male nel contatore, la tabella mostra un quadro falso: il campo
  aiuta, ma il controllo si fa anche nei documenti, dove una grandezza puo' comparire come uso senza essere una famiglia.

## Come si lancia

```
python -m motore.core.trial_ledger                  # stato di ogni famiglia + verifica
python -m motore.core.trial_ledger --futilita 250   # Sharpe minimo per famiglia, a 250 osservazioni
python -m motore.core.trial_ledger --check          # solo verifica: exit 1 se un budget è sforato
python -m motore.core.trial_ledger --spazio         # spazio di ricerca: per grandezza chi l'ha misurata e cosa la riapre
```

Il gatekeeper si chiama da una sessione Claude aperta su `trad/`, con il suo nome: *"usa il
quant-gatekeeper su …"*. Si usa tre volte: prima del backtest (G1), dopo averlo scritto, prima del
verdetto (G2). Il suo output ha sempre lo stesso formato: **PASSA / PASSA CON RISERVE / BLOCCA**,
con file e riga per ogni rilievo.

## Input → Output

- **Input:** un'idea con razionale, i dati, il codice dello studio in `magazzino/registro/codice/<famiglia>/`. Un'idea dall'hub entra con la scheda del §8.
- **Output:** una pre-registrazione in `magazzino/registro/documenti/`, un report in `magazzino/registro/referti/`, una voce in
  `DECISIONS.md`, lo stato nel frontmatter della pre-registrazione, una riga aggiornata in
  `decisioni/trial_ledger.json`.

## Stato atteso

| Cosa | Valore atteso | Come si controlla | Chi |
|---|---|---|---|
| Contatore coerente | nessun problema | `python -m motore.core.trial_ledger --check` → exit 0 (il 02/10: exit 0) | Claude |
| Ogni famiglia CLOSED dichiara cosa la riapre (`riapre_con`, dal 30/11) | sì: condizioni e divieti con fonte e righe G del backlog, o `null` = solo §7 e §7b | `--check` (`_verifica_riapre_con`); test in `motore/core/tests/test_trial_ledger_riapre.py` (il 30/11: 7 con condizione propria, 8 `null`; 13 test). Che il testo sia alla lettera della fonte lo controlla solo il gatekeeper | Claude |
| Ogni famiglia CLOSED ha il motivo di chiusura | sì, o `null` dichiarato | `--check` lo controlla; il 04/11: 12 su 14 assegnati, 2 non ricostruibili (meanrev_vol, seasonality_tom) | Claude |
| Trimestre del contatore | uguale al trimestre di calendario | campo `trimestre_corrente` di `decisioni/trial_ledger.json` contro la data di oggi (il 02/10: **Q3 invece di Q4**) | Claude |
| Revisore indicato dai documenti di metodo | uno solo, ed è un agente che Claude Code carica | i riferimenti di `QUANT_REVIEW_PROTOCOL.md` e `STRATEGY_LIFECYCLE.md` §9 portano a `.claude/agents/` (il 02/10: **no**, portavano ad `agents/quant_reviewer.md`; il 13/10: **sì**, vecchio revisore ritirato) | Claude |
| Ogni famiglia con una pre-registrazione ha la sua riga nel contatore | sì: ogni `*_PREREGISTRATION.md` compare nelle `fonti` di una famiglia; una pre-registrazione di una famiglia gia' contata non ha una riga sua (COPIER_EXECUTION sta in `mentor_signals`: Matteo, 30/11) | per ogni file di `magazzino/registro/documenti/*_PREREGISTRATION.md`, il nome compare nelle `fonti` di `decisioni/trial_ledger.json` (il 30/11: 14 su 14) | Claude |
| Ogni famiglia di strumenti ha errore di famiglia, quote e benchmark per sottofamiglia | sì | `--check` (`_verifica_strumenti`); test in `motore/core/tests/test_trial_ledger_strumenti.py` (l'11/11: 8 passano, nessuna famiglia ancora nel contatore) | Claude |
| Un nodo uscito puo' cedere la sua quota solo con una rinuncia scritta (`quota_ceduta`, alfa 0; dal 28/11, ridisegno di `volatilita`) | si' | `--check` (`_verifica_strumenti`), test in `motore/core/tests/test_trial_ledger_strumenti.py` | Claude |
| Il codice del ridisegno di `volatilita` e' fermo dal congelamento | si': ogni comando di `ridisegno.py` passa `verifica_catena` | i comandi stessi si fermano; test in `magazzino/registro/codice/volatilita/test_ridisegno.py` (il 28/11: 53 passano) | Claude |
| Ogni famiglia dichiara le sue grandezze | sì | `--check` (campo `grandezze`); test in `motore/core/tests/test_trial_ledger_grandezze.py` (il 21/11: 15 famiglie su 15; passano i 41 test dei quattro file del contatore e i 14 di prop-lab `test_core.py`) | Claude |
| Ogni ipotesi arrivata dall'hub ha la scheda d'ingresso | sì | la nota di intake in `magazzino/registro/referti/` riporta P1-P6 o il punto in cui si e' fermata (il 25/10: prima prova, insider + geopolitica, fermata a P5 e alla domanda 6) | Claude |

## Come si rompe

**Guasti storici, già riparati:**
- *Contatore che non esiste.* Fino al 19/09 il conteggio dei tentativi andava ricostruito a mano,
  proprio quando si è meno severi con se stessi. Il 14/08 una decisione ("lasciar correre il
  forward ORB") è stata citata per due settimane come se fosse stata eseguita, e non lo era
  (`motore/core/trial_ledger.py`, righe 11-15).
- *Soglie superabili senza edge.* Il 14/08 tre soglie assolute sono passate 6 su 6 e 15 su 15;
  solo il baseline random ha mostrato che erano garantite dalla costruzione (gatekeeper, righe 117-122).
- *Due revisori* (trovato il 02/10, riparato il 13/10). `QUANT_REVIEW_PROTOCOL.md` e `STRATEGY_LIFECYCLE.md` §9
  chiamavano revisore `agents/quant_reviewer.md`, da invocare con `skills/quant-review/`: cartelle alla radice che
  Claude Code **non carica** (carica solo `.claude/`). Chi seguiva il protocollo alla lettera cercava uno strumento
  che non parte. Ora quel file e la sua skill sono cancellati, i due documenti nominano il gatekeeper e le domande
  ancora valide del vecchio revisore sono la **Checklist 9** del gatekeeper, che non blocca. Lo stesso giorno, dopo
  aver verificato che nessuno strumento le carica e nessun codice le legge, sono state ritirate anche le altre voci
  di `agents/` e `skills/` alla radice (`DECISIONS.md` 2026-10-13 (4)).

**Guasti trovati scrivendo questa nota (02/10), non ancora riparati:**
- **Trimestre fermo.** `trimestre_corrente` è un campo scritto a mano: il 02/10 vale ancora
  `2026-Q3` e il comando segnala "soglia di allarme raggiunta" su un trimestre già chiuso. Incide
  sulla decisione D2 della pre-registrazione Gump (in quale trimestre conta).
- **Due campi di stato.** Il ledger ha un suo `stato` per famiglia (per i segnali mentore: `GO`),
  la pre-registrazione un altro (`CONFERMATO`). La regola di `trad/CLAUDE.md` dice che fa fede il
  frontmatter. Le due cose misurano livelli diversi, famiglia contro specifica, ma il vocabolario
  non coincide, e la seconda copia può divergere.

**Sintomi da riconoscere:** un "proviamo un'altra variante" senza che nessuno chieda quanti
tentativi restano; un risultato positivo senza baseline accanto; un verdetto senza la percentuale
di fill non ottenibili; una famiglia CLOSED che rientra "con più dati".

## Dipende da / chi dipende da lui

- **Usa:** le primitive di misura (componente 6: `motore/core/quant_metrics.py`, `motore/core/random_baseline.py`,
  `motore/core/resolve_trade.py`, `motore/core/data_checks.py`, `motore/core/verifiche.py`) e il doppio binario con il
  simulatore prop (componente 14: `motore/core/sizing.py`, `motore/core/prop_sim.py` → `motore/prop-lab/`).
- **Scrive in:** stato canonico e `DECISIONS.md` (componente 2).
- **Lo applicano:** ogni studio di `magazzino/registro/codice/` (componenti 7 e 8), il copier e gli EA nella fase
  dopo il capitale (componenti 3 e 4).

## Con parole mie

