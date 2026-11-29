---
titolo: "Volatilita', ridisegno: proprieta' e potenza (passo 2) — consultazione del gatekeeper e decisioni aperte"
data: 2026-11-27
tipo: referto
stato: quarantena
---

# Ridisegno di `volatilita` — passo 2, punto di partenza

Passo 2 della procedura del [LIFECYCLE §8ter](../../../motore/metodo/STRATEGY_LIFECYCLE.md), dopo il
[passo 1](grandezze_volatilita_ridisegno_2026-11-24.md) (DECISIONS 2026-11-24 (7)). **Stato: round 1 chiuso prima del forward il 29/11 (D12: i due nodi escono per potenza, DECISIONS 2026-11-29); codice congelato il 28/11. In origine: le sette decisioni della tabella sotto sono prese il 27/11, tutte
sull'opzione piu' sicura ([DECISIONS 2026-11-27 (2)](../../../decisioni/DECISIONS.md)), con GEX a scadenza
2027-01-31; restano le scelte tecniche.** Qui c'e' l'esito della consultazione di metodo chiesta da Matteo al gatekeeper il 27/11 (sola lettura, 0
trial), per non perderlo fra una sessione e l'altra; il referto vero del passo 2 si scrive sopra questo, con le
decisioni.

## Tre buchi che nessuna regola copre (bloccanti alla G1 se restano aperti)

- **B-a. Il blocco sigillato come finestra di stima.** Un forward che parte a dicembre 2026 ha finestre mobili (EWMA,
  c_t su 1.000 giorni, ricalibrazione del VIX) quasi tutte dentro il blocco 2024-11-11 → 2026-11-10, "sigillato senza
  uso" (DECISIONS 2026-11-20 (2); `giorni.py` si ferma per costruzione). Un fattore ΣRV/ΣIV su quel blocco e' una
  statistica del premio sul periodo sigillato anche se non stampata. E' una **regola di protezione** (P6 del §8ter):
  decide Matteo in DECISIONS. Opzioni: (i) blocco ammesso **solo come ingresso di stima**, nessuna perdita, nessun
  fattore stampato, guardia nel codice (precedente: I3 legge il blocco dichiarandolo); (ii) finestre che ripartono
  dall'inizio del forward (riscaldamento perso, niente c_t a 1.000 giorni). Piu' sicura per il gatekeeper: (i).
- **B-b. La dispersione VIX contro EWMA costa trial.** In I3 la dispersione era fra benchmark e riferimento (0 trial);
  qui e' fra candidato e benchmark: C1 conta ogni variante di cui si calcolano le previsioni (varianti × orizzonti).
  Alternativa a 0 trial: dispersione proxy (EWMA contro persistenza o media), piu' grezza. Da decidere prima.
- **B-c. Controllo di dimensione.** Il differenziale QLIKE VIX-EWMA ha la stessa coda del premio, il nodo uscito il
  13/11 (dimensione 14,6-16,0% contro <= 2,5%). Prima di fissare quote e lunghezza: bootstrap a blocchi del
  differenziale di sviluppo riportato a media zero, lunghezza del forward, test pre-registrato, criterio <= 2 × quota.
  Esce solo la frequenza di rifiuto.

## Ordine dei lavori

(a) Scelte di disegno e misura nel referto, prima di ogni calcolo, con l'**elenco delle scelte rinviate** a dopo la
dispersione (lunghezza, semi); quote e B-a decise da Matteo prima della dispersione. (b) Commit di congelamento
(referto, codice, test sintetici, guardie; modello: commit (1) di I3). (c) Gatekeeper sul diff, poi la sola dispersione
HAC **sui dati di sviluppo** (G6; Newey-West max(h−1, 4) ritardi, origini comuni; con due varianti solo la massima delle
deviazioni) e il controllo di dimensione, con la stessa guardia. (d) Rapporto effetto/MDE prima del G9 positivo:
l'effetto di riferimento non dalla media del VIX, ma da un effetto minimo dichiarato o dai guadagni GARCH di sviluppo
gia' visti (0,054-0,081 sugli indici a h = 1). (e) Lunghezza e MDE ex ante, bozza di pre-registrazione, passate G1.
**L'approvazione e' la data d'inizio del forward** (e della regola dei dati futuri per i soci e per I3).

## Decisioni per Matteo, con l'opzione piu' sicura secondo il gatekeeper

| # | decisione | opzioni | piu' sicura | tipo |
|---|---|---|---|---|
| 1 | blocco sigillato come stima (B-a) | ammesso con guardia / finestre dal forward | ammesso con guardia | protezione (Matteo) |
| 2 | dispersione per la potenza (B-b) | differenziale vero, contato / proxy a 0 trial | differenziale vero, contato prima | Matteo |
| 3 | quote | (A) VIX 1,25 dal premio, GEX 1,25 dall'HMM, GARCH 2,5; (B) VIX 2,5, GEX 1,25; (C) solo VIX | (A) o (B), l'HMM rinuncia (potenza attesa 2,1%); il premio rinuncia salvo un test di dimensione gia' provato | budget (Matteo) |
| 4 | forma del VIX | grezzo (VIX²·k, k fissato ora) / ricalibrato (ΣRV/ΣIV, 1.000 giorni) / entrambi | entrambi nello SPA studentizzato, dichiarato come informato dal descrittivo del premio; a + b·IV sconsigliato | presa insieme, **non gratis** |
| 5 | orizzonti | 1 / 1 e 5 / 30 giorni di calendario | h = 1; h = 5 solo se la potenza regge; 30 sconsigliato | presa insieme |
| 6 | GEX | esce ora / condizionato | condizionato: disegno congelato, data d'attivazione, **scadenza**, quota che non passa al VIX se esce; permesso scritto chiesto da Matteo | Matteo |
| 7 | lunghezza del forward | due anni / altra fissata dopo dispersione e dimensione | due anni, MDE ex ante ed ex post, nessuna estensione | metodo (Matteo) |

Scelte tecniche da prendere insieme (P6): convenzione k, finestra di ricalibrazione, giorni senza VIX (origine esclusa e
contata, stesse origini per l'EWMA), ~~VIX_t delle 16:15 ET per v_{t+1}~~ (⚠️ superato: e' un look-ahead, D9 sotto), fine settimana nella conversione, trasformazione
del GEX in previsione QLIKE (per esempio c_t·EWMA_t·exp(β_t·1{GEX<0}), solo il segno; il livello e' una variante
contata), test, G9, chiavi d'uscita. Il GEX si misura contro l'EWMA, non contro EWMA+VIX (S4), e un esito si legge come
contenuto in piu', non come meccanismo.

## Scelte tecniche del passo 2 (seconda bozza del 27/11, prese insieme, P6)

Tutte prima di ogni calcolo su VIX o GEX. Costo di un cambio: gratis fino al commit di congelamento, salvo le scelte
**informate** segnate sotto; deviazione P5 dopo il commit; dopo dispersione, dimensione e G9 solo i cambi elencati in
"Scelte rinviate". **Revisione del gatekeeper sulla prima bozza (27/11): BLOCCA il congelamento** (4 bloccanti, 14
riserve, la direzione regge); questa seconda bozza le applica, salvo le decisioni di Matteo in fondo.

**Provenienza** (Checklist 5, R14): idea di Matteo da un'intervista, candidati raccomandati da Claude; il VIX come
previsore della volatilita' e' letteratura famosa: una conferma porta poca informazione nuova (come Carr-Wu al 13/11).
Il forward oltre il cutoff del modello rende il test non contaminabile.

**Classe**: nessuna (misura di rischio, modulo 10 §2). Il premio non resta come sottofamiglia (decisione 3).

**Bersaglio** (G1): v_{t+1} dell'SPX500 come nella pre-registrazione del 13/11 §3 (giorno XNYS che chiude con la barra
delle 15:55, cioe' alle 16:00; notte + quadrati di seduta da M5 Dukascopy; giorni esclusi al 90%), h = 1.

**Origini** (B1): comuni **dentro ogni nodo** (le varianti del nodo e l'EWMA), non fra nodi. Un'origine senza VIX esce
solo dal nodo VIX, una senza GEX solo dal nodo GEX; il GARCH usa tutte le origini valide per il bersaglio. Si contano per
nodo. **Finestre del forward**: VIX e GARCH 504 giorni di borsa dall'approvazione della pre-registrazione; GEX 504 giorni
dalla sua attivazione (aggiunta datata, entro il 2027-01-31). **La procedura grafica gira una volta, alla fine
dell'ultimo nodo**, con i p di tutti; nessun verdetto parziale prima.

**Perdita** (G2): QLIKE primaria, soglia minima 1e-100 (deviazione del 19/11); MSE descrittiva.

**Benchmark** (G3, S4): EWMA λ = 0,94 sui rendimenti r_t, riscalata con c_t sui 1.000 giorni (§3 del 13/11), per tutti
e tre i nodi. Riferimenti solo descrittivi: persistenza, media di lungo periodo, HAR. Si riporta c dell'SPX500 con la
direzione dell'effetto (R4).

**Nodo VIX** (quota 1,25%), due varianti nello SPA studentizzato (C2). s = l'origine del VIX secondo **D9**.
- **V1 grezzo**: f = VIX_s² / 252 (k = 1/252: VIX 20 da' 1,59 %² al giorno; nessuna correzione per il fine settimana).
  **Senza c_t** (decisione 4 e §3 del 13/11, "Premio e scala"). Svantaggio di costruzione dichiarato (R4): il premio
  sposta il livello del VIX, e un errore di livello del 40% vale circa 0,05 di QLIKE, l'ordine dell'MDE; c pesa invece
  circa 0,001 a ±5%. Vedi **D10** (V1 con c_t).
- **V2 ricalibrato**: f = κ_t · VIX_s² / 252, κ_t = Σ v_{u+1} / Σ VIX_{s(u)}²/252 sulle coppie della finestra di 1.000
  giorni con v_{u+1} gia' osservato all'origine (solo passato; con D9 (a), coppie (VIX_{u−1}, v_{u+1})).
- **Informata** (S6, P3) dalla forma del premio (asimmetria −8,74, curtosi 91,7, `esiti/descrittivo_premio.json`,
  commit `b0df760`): confermativa solo perche' il test e' forward.

**Nodo GEX** (quota 1,25%, condizionato: permesso scritto di SqueezeMetrics entro il 2027-01-31, decisione 6).
Fornitore: SqueezeMetrics, CSV pubblico `date,price,dix,gex`; DIX esclusa. Una variante (R5):
f = EWMA_t × m_t(segno_{t−1}) / m̄_t, con m_t(s) = Σ v_{u+1} / Σ EWMA_u sulle coppie (v_{u+1}, EWMA_u, segno_{u−1}) della
finestra di 1.000 giorni con quel segno, m̄_t lo stesso rapporto su tutte le coppie; c si semplifica e non si usa (niente
finestre annidate). Segno = 1{GEX < 0}, GEX = 0 positivo. **Ritardo t−1 obbligatorio** finche' l'ora di pubblicazione
non e' documentata (vincolo 3 del 24/11). Minimo **50 giorni** di ciascun segno nella finestra, altrimenti m/m̄ = 1 (la
variante coincide con l'EWMA) e si conta. Con segno non informativo m/m̄ → 1: il nullo contiene il benchmark. Un esito
si legge come contenuto in piu' rispetto all'EWMA, non come prova del meccanismo. **Una sola variante con lo SPA**
invece del DM-HLN della lettera di G4: deviazione dichiarata, per uniformita' fra nodi.

**Nodo GARCH** (quota 2,5%): GARCH(1,1), GJR, EGARCH come il 13/11, contro l'EWMA. Strumenti: **D8**. Le scelte (a) e
(b) sono informate dallo sviluppo (il GARCH vince sugli indici, perde su metalli ed FX): S6, P1, dichiarato.

**Test** (G4): per nodo un'ipotesi, SPA studentizzato (`spa_studentizzato`) delle varianti contro l'EWMA, bootstrap
stazionario con blocco √T, ripetizioni e semi del 13/11 (100.000 per seme, 4 semi, regola dell'intervallo intero sotto
la soglia corrente); procedura grafica sui nodi attivi (VIX 1,25%, GEX 1,25%, GARCH 2,5%), riciclo in parti uguali dopo
un rifiuto. Un nodo uscito prima dell'inizio si toglie e la sua quota resta riservata per il round 2.

**Controllo di dimensione** (B-c, B4), per nodo, prima del forward, sui differenziali di sviluppo SPX500 riportati a
media zero: bootstrap stazionario esterno con blocco medio **21 e 63 giorni** (devono passare entrambi, come il 13/11),
lunghezza 504 giorni, **2.000 repliche**, SPA studentizzato dentro ogni replica con **10.000 ripetizioni**, regola del
**p puntuale** (b+1)/(B+1) sotto la quota iniziale del nodo (come i positivi del 19/11; differenza dalla regola del
forward dichiarata: il p puntuale e' meno severo dell'intervallo, quindi il controllo e' prudente), semi
**20261201-20261203** (uno per nodo). Passa se rifiuta in <= 2 × quota. Si riporta accanto, come informazione, la
frequenza al livello massimo raggiungibile col riciclo (5%) (R12). **Conseguenza scritta ora**: un nodo che fallisce
esce prima del forward, quota riservata al round 2.

**Dispersione per la potenza** (decisione 2): sd Newey-West (4 ritardi) del differenziale QLIKE di ogni variante
contro l'EWMA sullo sviluppo SPX500 2015-2024, origini comuni nel nodo; per nodo solo la **massima**. Funzione nuova
(R8): non si riusa `mde_coppie` di `potenza.py`, che sceglie la variante con la media. Guardia: nessuna media, nessun
segno.

**Effetto di riferimento per l'MDE** (R7): **0,05 di QLIKE**, unico e uguale per i tre nodi (circa il 40% di errore di
livello), dichiarato come informato dai guadagni GARCH gia' visti; il guadagno GARCH dell'SPX500 a h = 1 solo come
contesto.

**G9** (B4), su processi noti, criterio **80%** per i positivi e **<= 2 × quota** per i negativi, 200 repliche, seme
20261204; **conseguenza**: un positivo che fallisce fa uscire il nodo prima del forward (come §7.7 del 13/11), quota
riservata al round 2.
- GARCH: processi e rumore di `neg_garch` e `pos_garch` (IGARCH λ 0,94; GJR del 13/11), σ del rumore dell'SPX500 da
  `esiti/sviluppo.json` (gia' visto).
- VIX: varianza vera GJR; positivo: VIX simulato = varianza vera del giorno dopo × exp(σ_V ε − σ_V²/2), **σ_V tarato
  (28/11, prima del congelamento) perche' il guadagno atteso di V1/V2 sull'EWMA sia l'effetto di riferimento 0,05**, su
  una simulazione lunga (al posto di σ_V = 0,5 fissato: cosi' il positivo prova la potenza sull'effetto che conta, e un
  fallimento dice che due anni non bastano a vederlo); serie di 2.000 + 504 giorni (κ del negativo aspetta 1.000 giorni
  di EWMA); negativo: VIX simulato = varianza EWMA × lo stesso rumore (il candidato e' strettamente peggiore: trova
  guasti, **non** prova il confine del nullo, che prova la dimensione, R11).
- GEX: processo a due regimi di varianza (rapporto 1,5, persistenza 0,95) con il segno simulato uguale al regime nel
  positivo e indipendente nel negativo.
- Rapporto effetto/MDE scritto prima delle corse, come il 19/11, per VIX e GARCH (`ridisegno.py effetto`, solo
  simulazioni). Codice: `magazzino/registro/codice/volatilita/ridisegno.py` (bozza del 28/11, commit `8a490b3`).
- κ_t: almeno **900 coppie valide** su 1.000, altrimenti l'origine esce dal nodo VIX e si conta.

**Controllo positivo sui dati reali** (⚠️ superato il 28/11: passava per costruzione, bloccante 3 della terza revisione; disegno nuovo nella sezione "Congelamento" in fondo) (R10, QUANT_REVIEW_PROTOCOL): l'analogo del §7.6 del 13/11, variante iniettata
tarata sullo sviluppo SPX500 (`tara_w` di `potenza.py`) con guadagno pari all'MDE ex ante: deve rifiutare nel forward
simulato; criterio 80%, conseguenza come il G9.

**Guardie del codice** (B3): (1) flag `SOLO_STIMA`, distinto da `HOLDOUT_APERTO` (che resta legato al passo 8 del
13/11), che consente di leggere il blocco 2024-11-11 → inizio del forward solo per le finestre di stima e **rifiuta
l'uscita** di perdite, di κ, c, m e di ogni aggregato con finestra nel blocco; test sintetico che provi il rifiuto.
Residuo dichiarato: dalle previsioni del forward salvate si puo' risalire a κ_t delle prime origini. (2) Dispersione,
dimensione e G9 escono solo con chiavi ammesse (deviazioni, frequenze, conteggi). (3) Dati del forward (R13): istantanee
datate per SPX500 M5, VIX e GEX, ciascuna con sha256 e data di scarico; vale la prima istantanea che contiene un giorno;
confronto sui giorni in comune; un giorno mancante resta mancante (origine esclusa e contata); un cambio di fornitore e'
una deviazione P5.

**Contabilita'** (B2): una serie (modello × strumento × orizzonte) si conta **una volta, al primo calcolo**. VIX 2 e GEX 1
alla dispersione; GARCH 0 (le serie SPX500 a h = 1 sono gia' fra le 54); il forward non aggiunge trial. Nel contatore,
al congelamento: sottofamiglie `vix` e `gex` con quota, provenienza e parentela del GEX (D0 del 24/11), round 0 → 1 alla
pre-registrazione, poi `--check`. Debito: il LIFECYCLE §8ter C1 non dice quando una serie si conta.

**Scelte rinviate a dopo dispersione, dimensione e G9** (P6 (3)): solo le ripetizioni dello SPA del forward (dalla
soglia) e l'uscita dei nodi che falliscono. Tutto il resto e' fissato qui.

### Decisioni per Matteo

**28/11** ([DECISIONS 2026-11-28](../../../decisioni/DECISIONS.md)): **D8 = (a)** solo SPX500, **D10 = (a)** V1 senza
c_t. **Poi** ([DECISIONS 2026-11-28 (2)](../../../decisioni/DECISIONS.md)): **D9 = (a)**, VIX Cboe del giorno prima;
**GEX fuori dal round 1** (supera la decisione 6; D11 superflua; quota 1,25% riservata al round 2). ⚠️ Le parti su GEX
qui sopra (nodo GEX, istantanee del GEX, G9 del GEX, dispersione del GEX) **non valgono per il round 1**: restano come
disegno di partenza se il GEX torna al round 2. **Round 1: nodi VIX (1,25%) e GARCH (2,5%), SPX500, h = 1.**

**Consultazione del gatekeeper su ORATS (28/11, sola lettura, 0 trial).** Verificato sul web il 28/11: istantanea ORATS
alle **15:46 ET** (dichiarata dal fornitore, nessun campo orario nel file; sedute ridotte non verificate), open interest
della notte prima, storico 2007 → oggi **599 $ una tantum**, file giornalieri **99 $/mese** (il forward di due anni costa
circa 2.975 $ con licenza **individuale**: §5.1 dei termini vieta la condivisione anche con colleghi, i soci vanno a
preventivo; §5.5 e §7.1 rendono incerta la pubblicazione di aggregati); SqueezeMetrics **720 $/mese, iscrizione su
invito** (loro pagina). Esiti:
- **D9**: (a) VIX Cboe del giorno prima PASSA CON RISERVE ed e' la piu' sicura (0 $, stessa variabile in sviluppo, κ,
  dimensione e forward, dato consegnabile ai soci; costo di potenza, non di protocollo: un mancato rifiuto si scrive
  "VIX del giorno prima: non dimostrato, MDE = ..."). Il VIX ricostruito da ORATS alle 15:46 con la formula Cboe e'
  ammissibile solo come **sostituzione** prima del congelamento (2 serie; 4 se sommato), ma apre circa dieci convenzioni,
  un orario sulla parola, la licenza, e viola la regola d'acquisto del backlog §G (esiste la versione gratuita dello
  stesso dato). IV ATM, `smoothSmvVol`, `extVol` esclusi (altra grandezza, modello o previsione del fornitore).
- **GEX**: (S) SqueezeMetrics, improbabile (su invito, circa 17.280 $ per 24 mesi); (O) GEX nostro dalle catene ORATS,
  ammissibile ma sostituisce la decisione 6 e l'ingresso del 24/11 (due voci di Matteo), con nove convenzioni da
  fissare, licenza scritta, MDE prima di pagare (proxy: +1 trial), non consegnabile ai soci; il segno nel disegno R5 e'
  invariante all'inversione globale dell'ipotesi sui dealer (da provare con un test sintetico); (X) il GEX esce ora,
  quota 1,25% riservata al round 2. **Piu' sicura: (X).**
- **2007-2014 come periodo mai visto: escluso** (bersaglio M5 assente prima del 2012, 2012-2014 scartato per qualita',
  riscaldamento di 4 anni, seconda apertura H4, letteratura). Il test resta solo forward; per N3 il blocco sigillato
  **non** conta come mai toccato.
- Debito: regole mancanti su convenzioni di costruzione di un ingresso, orari dichiarati dal fornitore, consegnabilita'
  ai soci di strumenti su licenza individuale.

- **D8 — strumenti del nodo GARCH.** (a) **solo SPX500** (3 serie gia' contate); (b) gli indici come domanda unica; (c)
  il nodo GARCH rinuncia e la quota resta riservata. *Raccomandata (a).*
- **D9 — orario del VIX.** Il VIX di chiusura e' fissato alle **16:15 New York** (13:15 nelle sedute ridotte), il giorno
  dell'SPX500 chiude alle **16:00**: i 15 minuti stanno in v_{t+1}, usare il VIX di t e' un **look-ahead** (confermato
  dal gatekeeper, che corregge la sua regola delle 17:00; fonte Cboe da citare nella pre-registrazione). Opzioni:
  (a) **VIX del giorno prima**: nessun look-ahead, il nodo misura "il VIX di ieri" contro l'EWMA di oggi, costo
  d'informazione ignoto (misurarlo costerebbe trial); (b) registrazione alle 15:55: scartata, le quote gratuite sono
  ritardate di 15 minuti e sviluppo, κ e dimensione sarebbero su un'altra variabile; (c) **VIX intraday acquistato**:
  l'unica che tiene sviluppo, κ e forward sullo stesso orario senza ritardo, serve un preventivo; (d) spostare il taglio
  del giorno alle 16:15: scartata, cambia il bersaglio del 13/11 e le serie GARCH non sarebbero piu' fra le 126.
  *Raccomandata (a) come default*, (c) solo se il preventivo e' basso (coi payout, regola del 07/11).
- **D10 — V1 con c_t** (R4, informata). (a) V1 senza c_t come deciso (svantaggio di costruzione dichiarato); (b)
  V1 = c_t · VIX²/252. La differenza e' piccola (circa 0,001 di QLIKE): *raccomandata (a)*, non cambiare la decisione 4.
- **D11 — quando si calcola la dispersione del GEX** (R6). (a) Subito, con lo scaricamento unico; (b) **solo se arriva
  il permesso**: senza permesso il nodo esce e il trial sarebbe speso a vuoto. *Raccomandata (b).*

## Revisione del codice (28/11): BLOCCA, correzioni applicate; un problema di disegno aperto

Revisione del gatekeeper sul codice `8a490b3`: **BLOCCA** il congelamento (3 bloccanti, 9 riserve; la direzione regge:
nessun look-ahead in V1 e V2, κ solo passato, origini comuni dentro il nodo, dimensione e G9 come scritti). Applicato
nella seconda versione di `ridisegno.py`:
- **B1, legame al codice congelato**: ogni comando passa da `guardie.verifica()` (albero pulito, versioni, sha256),
  scrive commit e versioni nell'esito, scrive **una sola volta** e solo con le repliche pre-registrate (altrimenti stampa
  e basta); ordine obbligato ~~`iniettata → dispersione → dimensione → effetto → g9 → verdetto`~~ (⚠️ superato:
  ordine nuovo nel "Congelamento" in fondo), ogni passo richiede
  l'esito del precedente; il VIX si legge solo se la sottofamiglia `vix` ha gia' **trial_cumulati >= 2 nel contatore
  committato** ("contato prima").
- **B2, controllo iniettato (R10) prima del forward** (⚠️ superato: passava per costruzione, vedi la terza revisione e il "Congelamento"): sulle origini di sviluppo SPX500 si tara w (guadagno 0,05)
  su tutte tranne le ultime 504, e si prova sulle **ultime 504**, disgiunte, con 200 ricampionamenti a blocchi (21) e
  lo SPA della variante iniettata **insieme a varianti di diluizione** (nodo GARCH: le tre varianti vere, gia' contate;
  nodo VIX: due copie EWMA × rumore lognormale 0,5, **senza leggere il VIX**); passa se rifiuta in >= 80%; un nodo che
  fallisce esce prima del forward. 0 trial. La parte "iniettata" dentro il verdetto e' tolta.
- **B3**: `FORWARD_INIZIO` deve essere >= **2026-12-01** (dopo il blocco sigillato e dopo il congelamento), con test.
- R1: il forward di un nodo sono le **prime 504 origini valide** dal FORWARD_INIZIO (coerente con G9 e MDE). R2: semi del
  verdetto 20261113-20261116 come il 13/11. R3: la dispersione riporta le origini escluse dal nodo VIX per motivo
  (bersaglio, VIX mancante, κ NaN) e le previsioni sotto soglia. R4: il verdetto toglie da solo i nodi usciti
  (iniettata, dimensione, G9, D12). R6: `quota_ceduta` solo per un nodo con `uscita_prima_dell_apertura` e verso una
  sottofamiglia esistente (2 test). R7: positivo **forte** (σ_V 0,1) per la pipeline, oltre al positivo tarato;
  lettura scritta: forte che fallisce = guasto da riparare, tarato che fallisce col forte che passa = due anni non
  bastano, il nodo esce; errore standard dell'effetto riportato; controllo che la radice di σ_V stia in [0,05; 3].
  R8: κ usa anche il v dei giorni esclusi, come c_t. R9: test di B3, del verdetto su dati sintetici, della scrittura
  unica, del contatore. Test: 21 in `test_ridisegno.py`, 129 con `motore/core/tests`.
- **R5 resta aperto, prima dell'approvazione** (non del congelamento): istantanee datate dei dati del forward (SPX500
  M5, VIX) con sha256, "vale la prima istantanea", confronto sui giorni in comune; `giorni.carica` che esclude e conta
  una seduta senza barre invece di fermarsi; `hash_dati.json` per i file nuovi.

**D12 — regola nuova da confermare** (riserva R7 (f)): un nodo esce prima del forward anche se il suo **MDE ex ante
reale** (dalla dispersione) supera l'effetto di riferimento 0,05: due anni non bastano a vedere l'effetto che conta.
Implementata in `nodi_attivi`, da confermare (regola di uscita, quindi di Matteo).

**Problema di disegno trovato il 28/11 (solo simulazioni, 0 trial).** Col processo GJR (0,02; 0,03; 0,10; 0,90) dei
controlli del 13/11 e il rumore del bersaglio dell'SPX500, **un oracolo che conosce la varianza vera del giorno dopo
(σ_V = 0,1) batte l'EWMA di 0,039 di QLIKE** su 504 origini (una replica, p dello SPA 0,011 con 2.000 ripetizioni). Il
processo simulato e' meno prevedibile dell'SPX500 reale (dove il GARCH batte l'EWMA di 0,054-0,081 sugli indici nello
sviluppo, gia' visto). Conseguenze: il positivo tarato a 0,05 non e' costruibile (la taratura si ferma, la radice non
sta nell'intervallo) e il positivo forte fallirebbe spesso, scambiando un processo poco prevedibile per un guasto: la
stessa trappola del 20/11. **Decisione D13 prima del congelamento**: (a) processo dei positivi **tarato sull'SPX500**
(parametri GJR stimati una volta sullo sviluppo, serie gia' contate, 0 trial), cosi' la prevedibilita' simulata somiglia
a quella reale; (b) effetto di riferimento piu' basso (per esempio 0,02); (c) tenere il processo del 13/11 e accettare
che i positivi falliscano. Raccomandata (a).

**Decise il 28/11** ([DECISIONS 2026-11-28 (5)](../../../decisioni/DECISIONS.md)): **D13 = (a)**, processo dei positivi
GJR stimato una volta sullo sviluppo SPX500 (`ridisegno.py processo`, passo 4 dell'ordine, prima di `effetto`); **D12 =
si'**, uscita per MDE ex ante reale > 0,05.

## Terza revisione del codice (28/11, commit `f3aa6f3`): BLOCCA — dove siamo

Il congelamento **non e' partito**. Quattro bloccanti, tre sono **errori di Claude nel codice**, scoperti dal
gatekeeper con prove su un repo di prova e su dati simulati (nessun dato reale, nessun esito scritto, 0 trial):
1. **La catena dei comandi non si puo' eseguire.** Ogni comando scrive un esito dentro una cartella protetta dalle
   guardie: l'albero diventa sporco e il comando dopo si ferma; committando l'esito cambia il commit e il controllo
   "stesso commit" lo rifiuta. Al contrario `iniettata`, `processo` e `verdetto` non controllano il commit. Riparazione:
   una costante `COMMIT_CONGELAMENTO`, e ogni comando (ed esito letto) verifica che dal congelamento siano cambiati solo
   `esiti/ridisegno_*.json` e il diff ammesso dopo il congelamento; test.
2. **Ogni comando si ferma prima di scrivere**: il controllo delle chiavi entra anche nei metadati (versioni, sha256,
   disegno) e li rifiuta. Riparazione: metadati esclusi dal controllo, e un test che percorra ogni comando fino alla
   scrittura su dati sintetici (oggi nessun test lo fa: per questo 1 e 2 non erano emersi).
3. **Il controllo iniettato (R10) passa per costruzione**: con f_inj = f^(1−w)·v^w il differenziale QLIKE e' >= 0 in
   ogni origine (convessita'), quindi rifiuta al 100% anche con un guadagno di 0,002. Lo stesso difetto ha il disegno
   del §7.6 del 13/11 (mai eseguito). E nel nodo GARCH le varianti vere possono far rifiutare lo SPA per merito loro.
   Riparazione proposta: bootstrap dei differenziali portati a media zero con +0,05 su una colonna, criterio letto sulla
   sola variante iniettata, e un **negativo** (effetto 0 → deve fallire) nei test. E' la regola gia' scritta "un gate si
   valida con controllo negativo e positivo", che Claude non ha applicato.
4. **Controlli positivi ancora sul confine** (simulazioni del gatekeeper con parametri GJR plausibili per l'SPX500):
   l'oracolo batte l'EWMA di 0,044-0,072 a seconda dei parametri; il positivo forte rifiuta fra il 32% e l'80%, quindi
   misura la potenza, non la pipeline; con parametri poco sotto, la taratura di σ_V non trova la radice e il comando si
   ferma senza una conseguenza scritta. Decise da Matteo il 28/11 (D14, D15 sotto).

Riserve (11), da applicare insieme: convergenza della stima in `processo`; positivo GARCH quasi una moneta (effetto
0,036-0,047 contro MDE 0,042-0,046: l'uscita del nodo GARCH sara' quasi casuale, potenza prevista da riportare);
`processo` senza prerequisiti; `verdetto` che stampa senza scrivere; diff ammesso dopo il congelamento (FORWARD_INIZIO
e loader delle istantanee R5) da dichiarare e verificare; semi separati per le prove con `--repliche`; guadagno
realizzato dell'iniettata in uscita; referto e mappa da allineare (`processo`, iniettata, D12, `quota_ceduta`);
`trial_ledger.verifica` dentro le guardie.

**Decisioni (Matteo, 28/11: DECISIONS 2026-11-28 (7))**
- **D14 — taratura di σ_V senza radice**: se nemmeno un oracolo quasi perfetto mostra un guadagno di 0,05 in 504 giorni
  sul processo stimato, il nodo VIX **esce per potenza** prima del forward (coerente con D12). **Presa.**
- **D15 — positivo forte indipendente dalla potenza**: serie di valutazione piu' lunga (per esempio 5 × 504 origini)
  in cui la potenza dell'oracolo e' circa 1; solo allora un suo fallimento e' un guasto. **Presa**, con 5 × 504 = 2520
  origini.

**Contenuto del commit di congelamento** (lista del gatekeeper): codice con i bloccanti riparati e le riserve; test che
percorrono ogni comando fino alla scrittura, la catena dei commit, l'iniettata a effetto 0 e 0,05, la radice mancante;
contatore con `vix.trial_cumulati` 2 e famiglia 128; voce di DECISIONS sul congelamento col diff ammesso dopo; referto
e mappa allineati; uscite di pytest e `--check` nel messaggio di commit.

## Congelamento (28/11): bloccanti riparati, D14 e D15 applicate

Sessione nuova del 28/11, solo codice e test sintetici (nessun dato reale, 0 trial in piu' dei 2 registrati).
`magazzino/registro/codice/volatilita/ridisegno.py` e `test_ridisegno.py`:

- **Catena legata al congelamento (bloccante 1).** `COMMIT_CONGELAMENTO` e' `None` nel commit di congelamento (l'hash
  di un commit non puo' stare dentro il commit stesso) e si scrive nel commit successivo, come unica riga cambiata;
  finche' e' `None` **nessun comando parte**. Ogni comando verifica HEAD e l'albero, ogni esito letto verifica il commit
  che l'ha scritto (`verifica_catena`): dal congelamento, nei percorsi protetti di `guardie.py`, sono ammessi solo
  **(a)** esiti `esiti/ridisegno_*.json` aggiunti (mai riscritti: controllo anche commit per commit, perche' il diff
  netto vede "aggiunto e poi riscritto" come aggiunto; nell'albero solo come file nuovi); **(b)** in `ridisegno.py` le
  righe `COMMIT_CONGELAMENTO` e `FORWARD_INIZIO`; **(c)** il loader delle istantanee R5 come file **nuovi**
  (`istantanee.py`, `test_istantanee.py`, `istantanee.json`; `giorni.py` non cambia), con l'interfaccia fissata ora in
  `_carica_forward`; **(d)** il contatore (`decisioni/trial_ledger.json`, `motore/core/trial_ledger.py` e i test), che
  cambia anche per le altre famiglie: allora ogni comando richiede `trial_ledger.verifica()` senza problemi, `vix` a 2
  trial e la famiglia a 128. Tutto il resto e' fermo: un cambio e' una deviazione P5 e un congelamento nuovo.
- **Metadati fuori dal controllo delle chiavi (bloccante 2).** L'esito e' `{"meta": ..., risultati}`; il controllo delle
  chiavi vale per i risultati (ora anche dentro le liste), i metadati hanno chiavi fisse. Un test percorre **ogni
  comando fino alla scrittura** su dati sintetici, nell'ordine, col ramo del VIX con la radice; un altro col ramo D14.
- **Controllo iniettato nuovo (bloccante 3).** Differenziali di sviluppo veri (dopo la dispersione, quindi col VIX gia'
  contato) portati a media zero; **+0,05** sulla colonna con la sd HAC massima (la meno favorevole, scelta su una
  deviazione); bootstrap stazionario di 504 righe, blocco 21, 200 repliche, SPA studentizzato su tutte le colonne come nel
  forward; una replica conta solo se lo SPA rifiuta alla quota **e** la colonna iniettata ha la statistica studentizzata
  piu' alta (le altre, a media zero, non possono far rifiutare per merito loro). Passa con >= 80%. Esce il **guadagno
  realizzato** della colonna iniettata (media e sd fra le repliche). Test: effetto 0 → FALLISCE, 0,05 → PASSA.
  Un nodo che fallisce esce prima del forward.
- **Ordine nuovo**: dispersione → dimensione → iniettata → processo → effetto → g9 → verdetto (l'iniettata legge i
  differenziali del VIX, quindi viene dopo la dispersione che li conta).
- **D14**: senza radice di σ_V (a σ_V 0,05 il guadagno dell'oracolo non supera 0,05) `effetto` scrive "uscita per
  potenza" per il VIX, il G9 non lo prova, il verdetto lo toglie; la catena prosegue col GARCH. Guadagno sopra 0,05
  anche a σ_V 3 = guasto (errore).
- **D15**: positivo forte su 5 × 504 = **2520** origini (serie e riscalatura su 2520); il tarato resta su 504.
- **Riserve**: stima del processo da tre partenze con convergenza e scarto di verosimiglianza <= 1e-3; potenza attesa
  del positivo VIX tarato, del forte e del GARCH in `effetto` (approssimazione a una coda, ignora la diluizione dello
  SPA: limite superiore); `processo` richiede l'iniettata; `verdetto` scrive `ridisegno_verdetto.json` una volta; semi
  delle prove con `--repliche` spostati di 1e9 (una prova non anticipa le repliche ufficiali); `trial_ledger.verifica`
  nelle guardie.
- **Contatore**: `vix.trial_cumulati` 2 e famiglia 128 (`--check` senza problemi), prima del primo calcolo.

**Quarta revisione del gatekeeper (28/11): BLOCCA** (2 bloccanti, 12 riserve; il resto regge), entrambi sulla catena,
riprodotti in repo di prova: (1) `FORWARD_INIZIO` si poteva cambiare due volte (il diff netto vede solo l'ultimo valore)
e retrodatare; (2) il parser saltava le righe di codice che cominciano con `++`/`--`, e una fusione poteva riscrivere un
esito senza che il controllo lo vedesse. Applicato:
- `ridisegno.py` controllato **commit per commit** (fusioni contro il primo genitore): una riga tolta solo se valeva
  None, quindi ogni valore si scrive una volta; una sola definizione per nome; nel congelamento le due righe a None
  (niente ri-congelamento su un commit gia' cambiato); FORWARD_INIZIO non precede il giorno del commit che lo scrive.
- Parser per blocchi; esiti con **un solo contenuto** in tutti i commit della catena (fusioni e rami compresi); un esito
  si legge solo se **committato e identico a HEAD**: procedura, ogni esito si committa prima del comando successivo.
- Riserve: catena ristretta alla **chiusura degli import** (cartella, pre-registrazione del 13/11,
  `motore/core/verifiche.py`, contatore): il resto di `motore/core` puo' cambiare senza fermare i comandi; file
  ignorati visti (`--ignored`, salvo le cache di Python); errore standard accanto all'effetto dell'oracolo (D14 vicino a
  0,05 dipende dal seme: si legge con l'errore); interfaccia R5 con `r` e `v` finiti.
- **Dichiarati** (vanno anche in DECISIONS): i CSV M5 e `VIX_D1.csv` restano invariati fino al verdetto (le guardie ne
  controllano lo sha256 a ogni comando; i dati del forward arrivano come istantanee nuove, non riscrivendo quei file); al
  confine (MDE vicino a 0,05) l'esito dell'iniettata e' quasi casuale, come il positivo GARCH (potenza ~0,8 contro il
  criterio 0,80, errore ~0,028 su 200 repliche).

**Decisioni di Matteo (28/11)**, sulle due regole di uscita chieste dal gatekeeper:
- **D16**: se la potenza attesa del positivo forte (2520 origini) e' sotto **0,95**, il nodo VIX esce per potenza
  prima del forward, come in D14: un fallimento del forte non distinguerebbe un guasto. Sopra 0,95 un fallimento resta
  un guasto da riparare.
- **D17**: se il processo dei positivi (D13) non si stima (non converge, partenze instabili o non stazionario), i
  positivi non si costruiscono e **escono entrambi i nodi** prima del forward, quote riservate al round 2. Nessun
  ripiego scelto dopo il fallimento.

Test: 53 in `test_ridisegno.py`, 161 con `motore/core/tests`; `test_volatilita.py` 22.

**Quinta revisione (28/11): PASSA CON RISERVE** (0 bloccanti): le manipolazioni della quarta ora sono rilevate;
D16 e D17 nel codice. Riserve scritte in [DECISIONS 2026-11-28 (9)](../../../decisioni/DECISIONS.md), non nel codice:
hash del congelamento anche in DECISIONS (un ri-congelamento su un commit cambiato e' una P5), data del forward scritta
in DECISIONS il giorno stesso (la data del commit si puo' falsificare), esiti committati prima del comando dopo; un
`ridisegno.py` cancellato ferma la verifica con un errore di git invece che con la guardia (direzione sicura).
**Codice congelato il 28/11** (DECISIONS 2026-11-28 (9)).

## Dispersione (29/11): i due nodi escono per potenza (D12)

Primo comando del codice congelato, `ridisegno.py dispersione` (commit `212836a`; esito
`esiti/ridisegno_dispersione.json`, committato in `16f0bba`, sviluppo SPX500, holdout chiuso):

| nodo | origini | sd HAC massima | MDE ex ante (504 origini, una coda, quota del nodo) |
|---|---|---|---|
| VIX (1,25%) | 1.479 | 1,000 | **0,137** |
| GARCH (2,5%) | 1.480 | 0,880 | **0,110** |

Origini escluse dal nodo VIX: bersaglio mancante 2, VIX mancante 0, κ NaN 1; previsioni sotto soglia 0. Entrambi gli
MDE superano l'effetto di riferimento 0,05: per **D12** i due nodi escono prima del forward. Per vedere 0,05 con questa
dispersione servirebbero circa 3.800 origini (VIX) e 2.400 (GARCH), cioe' 15 e 10 anni di borsa. Coerenza: con sd 0,88
il guadagno GARCH dello sviluppo sugli indici (0,054, gia' visto) darebbe t circa 2,4 su 1.480 origini. Lettura: **non
dimostrabile in due anni**, non refutato. Catena fermata per scelta di Matteo (gli altri comandi non cambiano l'esito);
pre-registrazione non approvata, round 0, 2 trial spesi, quote riservate ([DECISIONS 2026-11-29](../../../decisioni/DECISIONS.md)).

## Scadenze e debito

- ✅ Il descrittivo del premio (asimmetria e curtosi, 13/11) e' ora versionato: `descrittivo_premio.py` (commit
  `b0df760`), esito `esiti/descrittivo_premio.json` (n 2358, −8,74, 91,7: coincide col 13/11), 27/11, 0 trial.
- Debito di protocollo: nessuna regola sul blocco sigillato come finestra di stima; C1 non dice che una dispersione fra
  candidato e benchmark conta trial.
