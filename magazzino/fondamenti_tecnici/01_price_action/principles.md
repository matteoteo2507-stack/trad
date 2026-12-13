---
aliases: [01_price_action]
titolo: Price Action & Market Structure
fonti: ["Art of Confluence Trading.pdf", "PDF - HOW TO MASTER THE ART OF TRADING - BY SOULZ"]
tipo: concetti
---

# Price Action & Market Structure

> Fondamenti di price action puro: leggere prezzo/struttura/candele senza indicatori lagganti, e combinare più conferme di natura diversa (confluence) per alzare la probabilità di un setup.

## Concetti

### Cos'è la price action
La price action è il movimento naturale del prezzo sul grafico letto **senza indicatori lagganti**: si studiano candele, pattern e livelli chiave (supporto, resistenza, trendline) per capire come buyer e seller interagiscono in tempo reale. Si appoggia a grafici puliti, pazienza e psicologia di mercato; si adatta a tutti i timeframe e a tutte le condizioni di mercato.

### Confluence trading: perché alza la probabilità
La **confluence** è la combinazione di più metodi/conferme per aumentare la probabilità di intercettare correttamente il movimento e prendere una posizione. La logica è esplicita nella fonte: l'ingresso deve essere **metodico**, con un set di conferme che convergono sullo stesso punto. Più conferme indipendenti puntano allo stesso livello, più alta è la probabilità — *a patto* che siano di natura diversa (vedi TRADING_PRINCIPLES.md §5: SR_D1 + Fib_618 sì, SR_D1 + SR_D1 no).

**Strumenti di conferma citati (Art of Confluence Trading):**

| Strumento | Cosa conferma |
|---|---|
| Fibonacci (PRZ — Price Reversal Zones) | Zone di reazione dopo un movimento direzionale |
| Supply & Demand | Zone di reversal (ordini istituzionali da sessioni precedenti) |
| Support & Resistance | Livelli psicologici/strutturali con rifiuti ripetuti |
| Break / Retest | Validazione della rottura di un livello |
| Timeframe Correlation | Coerenza del bias tra HTF e LTF |
| Wick | Lettura della "storia" lasciata dai rifiuti |

### Le wick raccontano la storia
La fonte è netta: *"Wicks are your best friend, they tell you a story"*. Senza wick non si identificano S/R, S/D, retest o Break of Structure. Regole pratiche di disegno:
- **Trendline**: si tracciano da punto A a punto B, **minimo 2 wick** (non i corpi).
- **Fibonacci**: da High a Low (o Low a High), sempre **wick-to-wick**.
- **Break/retest**: è più questione di **wick che di corpo** della candela.

### Fibonacci come strumento di price action
Soulz lo chiama anche **PRZ (Price Reversal Zone)** perché ogni livello offre "dramma" (supporto/resistenza, consolidamento, cambio di trend, ritracciamento). Va misurato su **un solo movimento direzionale netto**, non dentro un mercato consolidato. In uptrend si applica da minimo relativo a massimo relativo; in downtrend da massimo a minimo.

| Livello | Comportamento atteso (fonte) |
|---|---|
| 0.382 | Rifiuto qui → spesso spike drammatico/movimento aggressivo (volatile) |
| 0.5 | Punto di ritracciamento intermedio (da TRADING_PRINCIPLES.md §4) |
| 0.618 | "Golden Ratio": reversal buono ma movimento più lento |
| 0.786 | Area di reversal / movimento lento |
| 0.886 | La fonte Soulz la cita come area di reversal, **MA non è uno standard Fibonacci** |

> **Nota critica (coerente con TRADING_PRINCIPLES.md §4):** lo 0.886 **non è uno standard Fibonacci**, è un livello **armonico (Gartley)**. Nel nostro sistema **NON si usa**. I livelli standard operativi sono 0.382 / 0.5 / 0.618 / 0.786. Inoltre le probabilità associate ai livelli Fibonacci sono **percezioni statistiche aneddotiche/self-fulfilling**, non un edge dimostrato peer-reviewed: funzionano perché molti trader le osservano. Per questo un livello Fibonacci **da solo non basta mai** — va in confluenza con almeno un elemento di natura diversa (S/R, S/D, POC).

### Supply & Demand come zone di reversal
Cercare S/D significa cercare **zone di reversal**: aree dove sono avvenuti ribaltamenti in sessioni precedenti.
- **Supply** sta sul lato della resistenza (in alto); **demand** vicino al fondo (in basso).
- Per l'**intraday** disegnare le zone su **H4 / H1-H2**.
- Il mercato di norma **rifiuta al primo tocco** della zona; su HTF il movimento può essere più lungo → serve pazienza.
- **Più volte la zona viene toccata, più si indebolisce** e più è probabile che venga rotta (concetto di "freshness"; in TRADING_PRINCIPLES.md §3: fresh = massima probabilità, tested_4+ = esaurita → usala come target di breakout, non come entry).
- **Distinzione S/R vs S/D (TRADING_PRINCIPLES.md §2-3):** S/R è livello psicologico/strutturale che si *rafforza per consenso*; S/D è livello di liquidità che si *consuma per esecuzione*. Non confonderli.

### Support & Resistance da HH/HL/LL/LH
- **Support** = "pavimento" che il mercato cerca di rispettare; **Resistance** = "soffitto" che il mercato testa.
- I livelli S/R più facili si trovano nei punti **HH, HL, LL, LH**.
- Il timeframe di markup dipende dalla strategia (scalp/intraday/swing): tipicamente da **Daily fino a H1**. Spesso ciò che si vede su H1 è già su H4/H2 (in quel caso H1 è superfluo).
- Con analisi buona un markup può reggere per **settimane**; marcare solo prezzi **rilevanti e recenti**, non livelli di mesi fa.
- *(Da TRADING_PRINCIPLES.md §2: un S/R vale più se sta su TF alto — Monthly > Weekly > Daily > H4 > H1 > M15 — e in base al numero di test: 1-2 touch = forte, 3 = a rischio rottura, 4+ = esaurito.)*

### Break & Retest
È uno dei modi più sicuri per entrare e restare in profitto.
- **Break** = il prezzo ha rotto un livello/area e poi lo **ritesta**, fallendo a romperlo di nuovo (rejection).
- Senza un break, andare contro il livello porta a un brutto trade.
- **Senza break + retest non si entra**: meglio un winner certo che un "possibile winner".
- Un break/retest su un TF può fungere da conferma su un altro (es. retest su 30M + engulfing su H1).
- È più questione di **wick che di corpo**.

### Trendline
- Strumento base: collega una serie di **higher low** (uptrend) o **lower high** (downtrend) per visualizzare la direzione.
- Si tracciano da punto A a B con **minimo 2 wick**.
- Per tradarle: marca gli swing point (LH per ribassista, HL per rialzista), traccia la linea, **attendi breakout + retest**, entra dopo il retest, SL oltre il retest e TP al livello chiave successivo.

### Market structure e identificazione del trend
- **Uptrend (bullish)** = sequenza di **HH + HL**; confermato con **2+ HH e almeno 1 HL**.
- **Downtrend (bearish)** = sequenza di **LH + LL**; confermato con **2+ LH e LL**.
- **Sideways/range** = prezzo orizzontale, supply e demand in equilibrio; tipico di consolidamento prima di continuazione o reversal.
- La struttura va sempre identificata sui **timeframe alti (HTF), preferibilmente 4H o 1D**, per il contesto e per evitare segnali falsi dai TF bassi. Seguire il trend finché non compaiono segnali chiari di reversal.

### Break Of Structure (BOS)
- **BOS rialzista**: prezzo rompe sopra un massimo precedente → si forma un nuovo HH (preceduto da un HL) → conferma la continuazione dell'uptrend.
- **BOS ribassista**: prezzo rompe sotto un minimo precedente → si forma un nuovo LL (preceduto da un LH) → conferma la continuazione del downtrend.
- **Importante:** il BOS **non è di per sé un segnale di entry/exit**: è una **conferma** che la struttura corrente continua.

### Candele e volume
- Ogni candela mostra 4 dati: open, close, high, low. Candele **bullish** (close > open) segnalano potenziale uptrend/continuazione; **bearish** (close < open, di solito rosse/nere) segnalano downtrend/pressione di vendita.
- Fattori da leggere prima di entrare: la PA dell'asset, la **dimensione dei corpi** (momentum/forza), pattern riconoscibili (breakout/rejection/consolidamento), allineamento del TF con HTF/LTF.
- Pattern citati: bullish engulfing, hammer, morning star (rialzisti); engulfing/doji ai livelli chiave come conferma.
- **Volume**: numero di scambi nel periodo; volume in aumento = interesse/convinzione. Letture:
  - Prezzo sale + volume sale → uptrend sano. Prezzo sale + volume scende → uptrend che perde forza, rischio reversal.
  - Prezzo scende + volume sale → forte pressione di vendita, probabile continuazione ribassista.
  - Volume serve a **confermare trend, individuare reversal e filtrare i fake breakout**.

### Entry confirmation
Segnali di conferma più efficaci (Soulz): indicatori (MACD/RSI/Stocastico), S/R consolidati, allineamento col trend, candlestick pattern ai livelli chiave, analisi fondamentale/volume.
- **Long setup valido**: la candela di conferma deve (1) chiudere **sopra il corpo** della precedente (intento rialzista chiaro) e (2) idealmente chiudere nel **terzo superiore** del proprio range.

> **Attenzione — divergenza con il nostro sistema:** queste conferme a candela (engulfing, retest, "candela di conferma", terzo superiore) sono il metodo *della fonte*. TRADING_PRINCIPLES.md §5 prescrive invece entry con **ordine limit sul livello** e **niente conferme di candele / conteggi di rifiuti**, per togliere discrezionalità. Tienine conto: l'entry confirmation a candela è materiale aneddotico/discrezionale, non la regola operativa del repo.

### Multi-timeframe correlation
- Conoscere cosa fa ogni timeframe: se i TF piccoli sono ribassisti ma **H4 e superiori sono rialzisti, il bias HTF prevale**.
- Vale anche al contrario: retest rialzista su 15M ma candele HTF ribassiste → bias resta ribassista.
- Bisogna conoscere le aree S/R e S/D sugli **HTF** tanto quanto sui TF piccoli.
- *"Se ti concentri solo su 5/15/30 minuti, NON sarai profittevole nel lungo termine."*
- Usare gli HTF per la **struttura** e i LTF per l'**entry**; sapere su quale TF mettere ciascuna conferma (fib, s/d, s/r).

### Come evitare i fakeout
- Sorvegliare il **volume durante i breakout**: un breakout forte è sostenuto da volume crescente.
- Diffidare dei **breakout a basso volume / volume calante** → mossa debole, probabile fakeout.
- Il volume è una delle conferme più affidabili di validità/forza di un breakout (ma la PA resta la conferma più affidabile in assoluto).

### Range trading e apertura short
- **Range** = area tra high e low in un periodo, fase di consolidamento senza trend netto. Breakout/breakdown diventano affidabili se confermati da **volume alto**. Range stretti = bassa volatilità/rischio; range larghi = alta volatilità/incertezza.
- Operatività in range: long vicino al supporto (SL poco sotto), exit/short vicino alla resistenza (SL poco sopra), e **attendere conferma di volume** prima di entrare su un breakout.
- **Aprire uno short**: (1) trova un livello chiave dove il prezzo ha già reagito, (2) traccia la Fibonacci da swing high a swing low, (3) attendi che il prezzo ritesti un livello Fibonacci maggiore, (4) entra short con **SL sopra il livello chiave**.

### Charting da zero
1. Identifica prima la **market structure** (mercato bullish o bearish?) — la struttura guida l'analisi prima di aggiungere tool.
2. Disegna **prima i supporti**, dal basso verso l'alto (un fondo forte è più facile da identificare di un top, specie in mercati volatili).
3. Marca la possibile **resistenza** (zona di TP/exit).
4. Determina il **trend** (HH/HL = bullish, LH/LL = bearish) per la direzione del setup.
5. Il grafico si legge **da sinistra a destra**: studia come si è mosso il prezzo nel tempo per anticipare le mosse future.

## Regole operative

1. **Mai entrare su una sola conferma.** Servono ≥ 2 elementi di **natura diversa** che convergono sullo stesso livello (S/R + Fib, S/R + S/D, livello + POC). Fib da solo, o due S/R dello stesso tipo, non contano.
2. **Disegna sempre wick-to-wick.** Trendline da almeno 2 wick (punto A→B); Fibonacci high↔low sulle wick; non usare i corpi.
3. **Fibonacci solo su un movimento direzionale netto**, mai dentro un consolidamento. Livelli operativi: 0.382 / 0.5 / 0.618 / 0.786. **Mai 0.886** (è Gartley, non standard).
4. **Definisci la struttura sull'HTF (4H/1D) prima di cercare l'entry sul LTF.** Se HTF e LTF divergono, **prevale il bias HTF**.
5. **Trend = conteggio swing:** uptrend con 2+ HH e ≥1 HL; downtrend con 2+ LH e LL; altrimenti è range.
6. **Break & retest obbligatorio:** non entrare sulla sola rottura, attendi il retest che rifiuta. Meglio un winner che un "possibile winner".
7. **Privilegia zone S/D fresh** (mai testate); zona testata 3-4+ volte → usala come **target di breakout**, non come entry.
8. **Conferma i breakout col volume:** breakout a volume calante = probabile fakeout → scarta.
9. **In range:** long al supporto / short alla resistenza con SL appena oltre il livello; su breakout aspetta il volume.
10. **Entry meccanico (regola repo, override sulla fonte):** usa **ordine limit sul livello** pianificato; non aspettare "candele di conferma" né conteggi di rifiuti (vedi TRADING_PRINCIPLES.md §5). Le conferme a candela della fonte restano materiale aneddotico/discrezionale.

## Collegamenti
- Fondamenti correlati: [[02_liquidita_orderflow/principles|02_liquidita_orderflow]], [[03_regimi_macro/principles|03_regimi_macro]]
- Implementazioni nel repo: ../../strategies/confluence_levels/ (questa strategia poggia su questi concetti)
- Riferimenti operativi: ../../TRADING_PRINCIPLES.md (§2 S/R, §3 S/D, §4 Fibonacci)
- Decisioni rilevanti: ../../DECISIONS.md

## Fonti
- **Art of Confluence Trading.pdf** — definizione di confluence, strumenti di conferma, wick, Fibonacci/PRZ, Supply & Demand, Support & Resistance (HH/HL/LL/LH), break & retest, timeframe correlation, 10 Rules of Trading.
- **PDF - HOW TO MASTER THE ART OF TRADING - BY SOULZ** (cap. 01 *The Trader's Foundation* e cap. 02 *Mastering Price Action*) — cos'è la price action, candele bullish/bearish e lettura, volume, entry confirmation, market structure, Break Of Structure (BOS), identificazione del trend, charting da zero, range trading, apertura short, trendline, come evitare i fakeout. *(La parte su liquidità/FVG/order flow è curata in [[02_liquidita_orderflow/principles|02_liquidita_orderflow]] e qui non è duplicata.)*
- Cornice critica su Fibonacci (0.886 = Gartley, probabilità aneddotiche/self-fulfilling) ed entry meccanico via limit: ../../TRADING_PRINCIPLES.md.
