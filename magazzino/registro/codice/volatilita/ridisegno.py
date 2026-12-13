"""Ridisegno della famiglia `volatilita`, round 1: codice del commit di congelamento.

Decisioni: DECISIONS 2026-11-24 (7), 2026-11-27 (2), 2026-11-28, 2026-11-28 (2), 2026-11-28 (5) (D12, D13),
2026-11-28 (7) (D14, D15); referto `magazzino/registro/referti/proprieta_volatilita_ridisegno_2026-11-27.md`.

Disegno: SPX500, h = 1, bersaglio v_{t+1} del §3 del 13/11, perdita QLIKE, benchmark EWMA 0,94 riscalata con c_t.
- nodo **vix** (1,25%): V1 = VIX_{t-1}² / 252 (VIX Cboe di chiusura del giorno di borsa PRECEDENTE: il VIX delle 16:15
  di t e' un look-ahead sul giorno XNYS che chiude alle 16:00); V2 = kappa_t · V1, kappa_t = somma v_{u+1} / somma V1_u
  sulle coppie della finestra di 1.000 giorni gia' osservate all'origine (almeno 900 coppie valide, altrimenti NaN).
- nodo **garch** (2,5%): GARCH(1,1), GJR, EGARCH di `pipeline.py`, con c_t.
- GEX fuori dal round 1 (quota 1,25% riservata).

CONGELAMENTO. `COMMIT_CONGELAMENTO` e' None nel commit di congelamento (l'hash di un commit non puo' stare dentro il
commit stesso) e si scrive nel commit successivo, come unica riga cambiata. Finche' e' None **nessun comando parte**.
Ogni comando, e ogni esito letto, verifica (`verifica_catena`) che dal congelamento siano cambiati nei percorsi della
catena (PROTETTI_CATENA: la chiusura degli import, cioe' questa cartella, la pre-registrazione del 13/11,
`motore/core/verifiche.py` e il contatore) solo:
  (a) esiti `esiti/ridisegno_*.json` AGGIUNTI, ciascuno con UN solo contenuto in tutti i commit della catena (fusioni
      comprese) e letto solo se committato e identico a HEAD (ogni esito si committa prima del comando successivo);
  (b) in `ridisegno.py` le sole righe `COMMIT_CONGELAMENTO = ...` e `FORWARD_INIZIO = ...`, controllate commit per
      commit: ciascuna passa da None a un valore UNA volta; FORWARD_INIZIO non precede il giorno del commit che lo scrive;
  (c) il loader delle istantanee R5: i file NUOVI `istantanee.py`, `test_istantanee.py`, `istantanee.json`;
  (d) il contatore (`decisioni/trial_ledger.json`, `motore/core/trial_ledger.py`), che cambia anche per le altre
      famiglie: vale allora `trial_ledger.verifica()` senza problemi, con `vix` a 2 trial e la famiglia a 128.
Nell'albero non committato: solo esiti nuovi e cache di Python (anche i file ignorati contano). Tutto il resto (questo
file, `giorni.py`, `pipeline.py`, `modelli.py`, `controlli.py`, `potenza.py`, `guardie.py`, `verifiche.py`, la
pre-registrazione del 13/11) e' fermo: un cambio e' una deviazione P5 e un congelamento nuovo. Il congelamento vero si
riconosce perche' le due righe valgono None (niente ri-congelamento su un commit gia' modificato).

Ordine obbligato dei comandi (dalla radice di `trad`); ciascuno scrive il suo esito UNA volta, solo con le repliche
pre-registrate, e richiede l'esito del passo precedente:
  1. ridisegno.py dispersione                # sd HAC massima + MDE ex ante; richiede vix con trial_cumulati >= 2
  2. ridisegno.py dimensione [--processi 8]  # bootstrap dei differenziali a media zero: frequenza di rifiuto
  3. ridisegno.py iniettata [--processi 8]   # stessi differenziali a media zero + 0,05 su una colonna (R10)
  4. ridisegno.py processo                   # GJR stimato UNA volta sullo sviluppo SPX500 (D13; non stimabile: D17)
  5. ridisegno.py effetto                    # sigma_V tarato (D14 senza radice, D16 forte < 0,95: VIX esce)
  6. ridisegno.py g9 [--processi 8]          # positivi, positivo forte su 2520 origini (D15), negativi
  7. ridisegno.py verdetto                   # solo dopo il forward (FORWARD_INIZIO), attraverso `istantanee.py`
`--repliche N` diverso dal pre-registrato stampa a schermo, non scrive nulla e usa semi diversi da quelli ufficiali.

GUARDIE. (1) Sullo sviluppo escono solo deviazioni, MDE, frequenze e conteggi (CHIAVI_AMMESSE): mai medie o segni dei
differenziali reali. I metadati (commit, versioni, sha256, disegno) stanno sotto "meta" e non passano dal controllo delle
chiavi. (2) `solo_stima()` consente di leggere il blocco 2024-11-11 -> inizio del forward SOLO come finestra di stima, e
solo con FORWARD_INIZIO >= MINIMO_FORWARD; `verdetto` non fa uscire perdite, kappa, c o aggregati su origini precedenti a
FORWARD_INIZIO (`filtra_forward`). Residuo dichiarato: dalle previsioni del forward salvate si puo' risalire a kappa_t
delle prime origini.
"""
from __future__ import annotations

import argparse
import contextlib
import json
import re
import subprocess
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

QUI = Path(__file__).resolve().parent
ROOT = next(p for p in QUI.parents if (p / "pyproject.toml").exists())
sys.path[:0] = [str(QUI), str(ROOT)]

import controlli as C  # noqa: E402
import giorni as G  # noqa: E402
import guardie as GU  # noqa: E402
import modelli as M  # noqa: E402
import pipeline as P  # noqa: E402
from potenza import sd_newey_west  # noqa: E402

COMMIT_CONGELAMENTO = "39924ef7be7e418bd7e06140948e0ccd4b71fad7"               # hash del commit di congelamento: si scrive nel commit successivo
FORWARD_INIZIO = None                     # data d'approvazione della pre-registrazione: si scrive li', non prima

ESITI = QUI / "esiti"
LEDGER = ROOT / "decisioni" / "trial_ledger.json"
STRUMENTO = "SPX500"
QUOTE = {"vix": 0.0125, "garch": 0.025}
RISERVATE = {"gex": 0.0125}
VARIANTI = {"vix": ("v1", "v2"), "garch": ("garch", "gjr", "egarch")}
BENCHMARK = "ewma"
W = M.W                                   # 1.000 giorni di borsa (finestre di c_t, kappa_t, stima)
K_ANNO = 252                              # V1 = VIX² / 252: varianza per giorno di borsa
MIN_COPPIE = 900                          # coppie valide minime per kappa_t (90% della finestra)
RITARDI_NW = 4                            # max(h − 1, 4) con h = 1
N_FORWARD = 504                           # due anni: le prime 504 origini VALIDE del nodo dal FORWARD_INIZIO (R1)
EFFETTO_RIFERIMENTO = 0.05                # QLIKE, unico per i due nodi (R7)
TRIAL_VIX = 2                             # V1, V2: contati nel contatore PRIMA del primo calcolo (B2)
TRIAL_FAMIGLIA = 128                      # 126 del 19/11 + 2 del VIX, registrati al congelamento
FINE_SIGILLATO = "2026-11-10"
MINIMO_FORWARD = "2026-12-01"             # il forward non puo' iniziare prima (B3): dopo il blocco e dopo il congelamento
SEMI_VERDETTO = (20261113, 20261114, 20261115, 20261116)     # come il §6 del 13/11 (R2)
REPS_VERDETTO = 100_000
SCARTO_PROVA = 1_000_000_000              # semi delle prove con --repliche: mai quelli ufficiali (riserva)

DIMENSIONE = dict(blocchi=(21, 63), repliche=2000, reps_spa=10_000, lunghezza=N_FORWARD,
                  semi={"vix": 20261201, "garch": 20261202}, criterio_volte_quota=2.0, livello_massimo=0.05)
INIETTATA = dict(repliche=200, reps_spa=10_000, blocco=21, lunghezza=N_FORWARD, semi={"vix": 20261208, "garch": 20261209},
                 effetto=EFFETTO_RIFERIMENTO, criterio=0.80, livello_massimo=0.05)
EFFETTO = dict(n_lungo_vix=40_000, seme_vix=20261205, n_lungo_garch=20_000, seme_garch=20261207,
               sigma_v_min=0.05, sigma_v_max=3.0, passi_bisezione=14)
G9 = dict(repliche=200, reps_spa=10_000, seme=20261204, passo_stima=20, origini_forte=5 * N_FORWARD,
          criterio_positivo=0.80, criterio_negativo_volte_quota=2.0, sigma_v_forte=0.1)
CODICI_G9 = {("vix", "positivo"): 1, ("vix", "negativo"): 2, ("garch", "positivo"): 3, ("garch", "negativo"): 4,
             ("vix", "positivo_forte"): 5}
TIPI_G9 = {"vix": ("positivo", "positivo_forte", "negativo"), "garch": ("positivo", "negativo")}
PARTENZE_PROCESSO = ((0.02, 0.03, 0.10, 0.88), (0.05, 0.01, 0.20, 0.80))   # oltre a quelle di arch (riserva)
POTENZA_MINIMA_FORTE = 0.95              # D16 (Matteo, 28/11): sotto, il forte non distingue un guasto e il VIX esce
USCITE = ("USCITA_POTENZA", "USCITA_PROCESSO")


class ProcessoNonStimabile(RuntimeError):
    """D17 (Matteo, 28/11): il GJR dello sviluppo non converge, non e' stabile fra partenze o non e' stazionario."""

CHIAVI_META = {"controllo", "commit", "congelamento", "versioni", "sha256", "disegno", "nota", "repliche"}
CHIAVI_AMMESSE = {"nodo", "sd_hac_max", "mde_ex_ante", "origini", "ritardi", "trial", "frequenza_rifiuto",
                  "frequenza_rifiuto_5pct", "frequenza_rifiuto_spa", "esito", "repliche", "sigma_v", "sigma_rumore",
                  "effetto_atteso", "errore_standard", "mde_atteso", "rapporto", "potenza_attesa", "nota", "per_nodo",
                  "origini_escluse", "kappa_nan", "vix_mancante", "bersaglio_mancante", "sotto_soglia",
                  "colonna_iniettata", "effetto_iniettato", "guadagno_realizzato", "guadagno_realizzato_sd",
                  "parametri", "persistenza", "convergenza", "partenze", "scarto_loglik", "effetto_oracolo", "errore_oracolo",
                  "origini_valutazione", "p", "intervalli", "rifiutate", "mde_ex_post", "prima", "ultima", "attivi"}
NOMI_CONTENITORI = set(VARIANTI) | {"blocco_21", "blocco_63"} | set(TIPI_G9["vix"]) | set(VARIANTI["vix"]) \
    | set(VARIANTI["garch"]) | {BENCHMARK}

# ------------------------------------------------------------------------------------------------ diff ammesso
CARTELLA_REL = "magazzino/registro/codice/volatilita"
RIDISEGNO_REL = CARTELLA_REL + "/ridisegno.py"
ESITO_RE = re.compile(r"^" + re.escape(CARTELLA_REL) + r"/esiti/ridisegno_[a-z0-9_]+\.json$")
FILE_R5 = {CARTELLA_REL + "/istantanee.py", CARTELLA_REL + "/test_istantanee.py", CARTELLA_REL + "/istantanee.json"}
CONTATORE = {"decisioni/trial_ledger.json", "motore/core/trial_ledger.py"}
# percorsi della catena = chiusura degli import del ridisegno (quarta revisione, riserva): la cartella, la
# pre-registrazione del 13/11, `motore/core/verifiche.py` e il contatore. Il resto di `motore/core` puo' cambiare.
PROTETTI_CATENA = ("magazzino/registro/documenti/VOLATILITA_PREREGISTRATION.md", CARTELLA_REL,
                   "motore/core/__init__.py", "motore/core/verifiche.py", *sorted(CONTATORE))
NOMI_RIGHE = ("COMMIT_CONGELAMENTO", "FORWARD_INIZIO")
RIGHE_AMMESSE = (re.compile(r'^COMMIT_CONGELAMENTO = (None|"[0-9a-f]{40}")(\s+#.*)?$'),
                 re.compile(r'^FORWARD_INIZIO = (None|"\d{4}-\d{2}-\d{2}")(\s+#.*)?$'))
RIGA_NONE = re.compile(r'^(COMMIT_CONGELAMENTO|FORWARD_INIZIO) = None(\s+#.*)?$')
IGNORATI_INNOCUI = ("__pycache__/", ".pytest_cache/")


def _git(*args: str, radice: Path | None = None) -> str:
    return subprocess.run(["git", *args], cwd=radice or ROOT, capture_output=True, text=True, check=True).stdout


def diff_non_ammesso(congelamento: str, commit: str, radice: Path | None = None) -> list:
    """Problemi fra il commit di congelamento e `commit` nei percorsi della catena (lista vuota = ammesso):
    (0) `commit` discende dal congelamento, e nel congelamento le due righe valgono None (niente ri-congelamento su un
    commit gia' modificato); una sola definizione per nome; (1) diff netto: solo esiti aggiunti, `ridisegno.py`, file
    R5, contatore; (2) `ridisegno.py` COMMIT PER COMMIT (fusioni contro il primo genitore): solo le due righe, e una
    riga tolta solo se valeva None, quindi ogni valore si scrive una volta; (3) ogni esito ha UN solo contenuto in tutti
    i commit della catena (riscritture dentro una fusione o su due rami comprese)."""
    disc = subprocess.run(["git", "merge-base", "--is-ancestor", congelamento, commit], cwd=radice or ROOT,
                          capture_output=True, text=True)
    if disc.returncode != 0:
        return ["%s non discende dal congelamento %s" % (commit, congelamento)]
    out = []
    for nome, rif in (("congelamento", congelamento), ("commit", commit)):
        testo = _git("show", "%s:%s" % (rif, RIDISEGNO_REL), radice=radice)
        for v in NOMI_RIGHE:
            righe = [r.rstrip("\r") for r in testo.splitlines() if re.match(r"^\s*%s\s*=" % v, r)]
            if len(righe) != 1 or (nome == "congelamento" and not RIGA_NONE.match(righe[0])):
                out.append("%s: la riga %s deve essere una sola%s" % (
                    nome, v, " e valere None" if nome == "congelamento" else ""))
    for riga in _git("diff", "--no-renames", "--name-status", congelamento, commit, "--", *PROTETTI_CATENA,
                     radice=radice).splitlines():
        stato, percorso = riga.split("\t", 1)
        if ESITO_RE.match(percorso):
            if stato != "A":
                out.append("esito %s modificato o cancellato (%s): un esito non si riscrive" % (percorso, stato))
        elif percorso == RIDISEGNO_REL or percorso in CONTATORE:
            pass                                 # ridisegno.py: sotto, commit per commit; contatore: TL.verifica
        elif percorso in FILE_R5:
            if stato == "D":
                out.append("%s cancellato" % percorso)
        else:
            out.append("%s %s cambiato dopo il congelamento" % (stato, percorso))
    out += ["riga non ammessa in ridisegno.py: %s" % r for r in _righe_non_ammesse(congelamento, commit, radice)]
    out += _esiti_riscritti(congelamento, commit, radice)
    return out


def _righe_non_ammesse(congelamento: str, commit: str, radice: Path | None) -> list:
    """Righe cambiate in `ridisegno.py` in ogni commit della catena. L'intestazione di ogni blocco `diff --git` si salta
    solo fino al primo `@@`: dopo, ogni riga che comincia con + o - e' contenuto (anche `++...` o `--...`)."""
    testo = _git("log", "-p", "-U0", "--full-history", "--diff-merges=first-parent", "--no-renames",
                 "--format=COMMIT %H", "%s..%s" % (congelamento, commit), "--", RIDISEGNO_REL, radice=radice)
    out, stato = [], "fuori"
    for riga in testo.splitlines():
        if riga.startswith("COMMIT "):
            stato = "fuori"
        elif riga.startswith("diff --git "):
            stato = "intestazione"
        elif riga.startswith("@@") and stato in ("intestazione", "corpo"):
            stato = "corpo"
        elif stato == "corpo" and riga.startswith(("+", "-")):
            contenuto = riga[1:].rstrip("\r")
            if riga[0] == "+" and not any(rx.match(contenuto) for rx in RIGHE_AMMESSE):
                out.append(riga)
            elif riga[0] == "-" and not RIGA_NONE.match(contenuto):
                out.append(riga)
        elif stato == "fuori" and riga.startswith(("+", "-")):
            out.append(riga)                     # nessuna riga di contenuto fuori da un blocco
    return out


def _esiti_riscritti(congelamento: str, commit: str, radice: Path | None) -> list:
    contenuti: dict = {}
    for c in _git("rev-list", "%s..%s" % (congelamento, commit), radice=radice).split():
        for riga in _git("ls-tree", "-r", c, "--", CARTELLA_REL + "/esiti", radice=radice).splitlines():
            info, percorso = riga.split("\t", 1)
            if ESITO_RE.match(percorso):
                contenuti.setdefault(percorso, set()).add(info.split()[2])
    return ["esito %s con %d contenuti diversi nella catena: un esito si scrive una volta" % (p, len(b))
            for p, b in sorted(contenuti.items()) if len(b) > 1]


def albero_non_ammesso(radice: Path | None = None) -> list:
    """Modifiche non committate nei percorsi della catena, file ignorati compresi (un `arch.py` ignorato farebbe ombra
    alla libreria): ammessi solo esiti `ridisegno_*.json` nuovi e le cache di Python."""
    out = []
    for riga in _git("status", "--porcelain", "--untracked-files=all", "--ignored", "--", *PROTETTI_CATENA,
                     radice=radice).splitlines():
        stato, percorso = riga[:2], riga[3:].strip('"')
        if stato == "!!" and any(x in percorso for x in IGNORATI_INNOCUI):
            continue
        if not (stato == "??" and ESITO_RE.match(percorso)):
            out.append(riga)
    return out


def verifica_catena(congelamento: str | None, commit: str = "HEAD", albero: bool = False,
                    radice: Path | None = None) -> str:
    """Il commit (HEAD per un comando, quello dell'esito per un esito letto) discende dal congelamento col solo diff
    ammesso; con `albero` anche le modifiche non committate. Restituisce l'hash del commit."""
    if congelamento is None:
        raise PermissionError("ridisegno non congelato: COMMIT_CONGELAMENTO e' None (nessun comando prima)")
    commit = _git("rev-parse", commit, radice=radice).strip()
    problemi = diff_non_ammesso(congelamento, commit, radice)
    if albero:
        problemi += ["non committato: %s" % r for r in albero_non_ammesso(radice)]
    if problemi:
        raise GU.GuardiaFallita("diff non ammesso dopo il congelamento:\n" + "\n".join(problemi))
    return commit


def esito_committato(percorso_rel: str, radice: Path | None = None) -> None:
    """Un esito si legge solo se e' committato e identico a HEAD (procedura: ogni esito si committa prima del comando
    successivo), cosi' vale il controllo "un solo contenuto" della catena."""
    r = radice or ROOT
    if subprocess.run(["git", "ls-files", "--error-unmatch", percorso_rel], cwd=r, capture_output=True).returncode:
        raise GU.GuardiaFallita("%s non e' committato: si committa prima del comando successivo" % percorso_rel)
    if subprocess.run(["git", "diff", "--quiet", "HEAD", "--", percorso_rel], cwd=r).returncode:
        raise GU.GuardiaFallita("%s diverso da HEAD" % percorso_rel)


def data_forward_dichiarata(congelamento: str, radice: Path | None = None) -> str:
    """Giorno (AAAA-MM-GG) del commit che ha scritto FORWARD_INIZIO: il forward non puo' iniziare prima."""
    date = _git("log", "--full-history", "--format=%cs", "--reverse", "-S", 'FORWARD_INIZIO = "',
                "%s..HEAD" % congelamento, "--", RIDISEGNO_REL, radice=radice).split()
    if not date:
        raise PermissionError("FORWARD_INIZIO non e' stato scritto in un commit dopo il congelamento")
    return date[0]


def verifica_data_forward(congelamento: str, radice: Path | None = None) -> None:
    import pandas as pd
    _valida_forward()
    dichiarata = data_forward_dichiarata(congelamento, radice)
    if pd.Timestamp(FORWARD_INIZIO) < pd.Timestamp(dichiarata):
        raise PermissionError("FORWARD_INIZIO %s precede il commit che lo dichiara (%s): retrodatato"
                              % (FORWARD_INIZIO, dichiarata))


# ------------------------------------------------------------------------------------------------ guardie
def _controlla_chiavi(d):
    if isinstance(d, dict):
        extra = set(d) - CHIAVI_AMMESSE - NOMI_CONTENITORI
        if extra:
            raise AssertionError("chiavi non ammesse in uscita: %s" % sorted(extra))
        for x in d.values():
            _controlla_chiavi(x)
    elif isinstance(d, (list, tuple)):
        for x in d:
            _controlla_chiavi(x)


def _valida_forward():
    import pandas as pd
    if FORWARD_INIZIO is None:
        raise PermissionError("FORWARD_INIZIO non fissato (pre-registrazione non approvata)")
    if pd.Timestamp(FORWARD_INIZIO) < pd.Timestamp(MINIMO_FORWARD):
        raise PermissionError("FORWARD_INIZIO %s prima di %s: il blocco sigillato si legge solo come stima"
                              % (FORWARD_INIZIO, MINIMO_FORWARD))


@contextlib.contextmanager
def solo_stima():
    """Consente a `giorni` di leggere oltre il taglio dello sviluppo SOLO come finestra di stima (decisione 1, 27/11).
    E' un flag distinto da HOLDOUT_APERTO, che resta legato al passo 8 della pre-registrazione del 13/11."""
    _valida_forward()
    prima = G.SOLO_STIMA
    G.SOLO_STIMA = True
    try:
        yield
    finally:
        G.SOLO_STIMA = prima


def filtra_forward(date, *serie):
    """Tiene solo le origini dal FORWARD_INIZIO in poi; rifiuta se FORWARD_INIZIO non e' valido."""
    import pandas as pd
    _valida_forward()
    tieni = np.asarray(pd.DatetimeIndex(date) >= pd.Timestamp(FORWARD_INIZIO))
    return [np.asarray(s)[tieni] for s in serie], tieni


def _famiglia_volatilita(ledger: dict) -> dict:
    return [f for f in ledger["famiglie"] if f["id"] == "volatilita"][0]


def _trial_vix_registrati() -> int:
    fam = _famiglia_volatilita(json.loads(LEDGER.read_text(encoding="utf-8")))
    return int([s for s in fam["sottofamiglie"] if s["id"] == "vix"][0].get("trial_cumulati") or 0)


def _verifica_contatore() -> None:
    """Il contatore e' coerente (`trial_ledger.verifica`) e porta i trial del congelamento (vix 2, famiglia 128)."""
    from motore.core import trial_ledger as TL
    dati = json.loads(LEDGER.read_text(encoding="utf-8"))
    problemi = TL.verifica(dati)
    if problemi:
        raise GU.GuardiaFallita("contatore incoerente:\n" + "\n".join(problemi))
    if _trial_vix_registrati() < TRIAL_VIX or int(_famiglia_volatilita(dati)["trial_cumulati"]) < TRIAL_FAMIGLIA:
        raise PermissionError("contatore senza i trial del congelamento (vix >= %d, famiglia >= %d)"
                              % (TRIAL_VIX, TRIAL_FAMIGLIA))


def _guardie() -> dict:
    """Guardie di ogni comando: catena dal congelamento (albero compreso), versioni, sha256 dei dati, contatore."""
    GU.controlla_percorsi()
    commit = verifica_catena(COMMIT_CONGELAMENTO, "HEAD", albero=True)
    versioni = GU.controlla_versioni()
    dati = GU.controlla_dati()
    _verifica_contatore()
    return {"commit": commit, "congelamento": COMMIT_CONGELAMENTO, "versioni": versioni, "sha256": dati}


def _seme(base: int, ufficiale: bool) -> int:
    return base if ufficiale else base + SCARTO_PROVA


def _scrivi(nome: str, risultati: dict, meta: dict, ufficiale: bool) -> dict:
    """Scrive {"meta": ..., **risultati} una sola volta e solo con le repliche pre-registrate; altrimenti stampa e
    basta (prova). Il controllo delle chiavi vale per i risultati; i metadati hanno chiavi fisse (CHIAVI_META)."""
    if "meta" in risultati:
        raise AssertionError("'meta' e' riservata ai metadati")
    if set(meta) - CHIAVI_META:
        raise AssertionError("metadati non ammessi: %s" % sorted(set(meta) - CHIAVI_META))
    _controlla_chiavi(risultati)
    esito = {"meta": meta, **risultati}
    testo = json.dumps(esito, indent=1, default=str)
    print(testo)
    if not ufficiale:
        print("(prova con repliche diverse dal pre-registrato: nessun file scritto, semi diversi)")
        return esito
    f = ESITI / nome
    if f.exists():
        raise FileExistsError("%s esiste gia': un esito non si riscrive" % f.name)
    tmp = f.with_suffix(".tmp")
    tmp.write_text(testo, encoding="utf-8")
    tmp.replace(f)
    return esito


def _leggi_esito(nome: str) -> dict:
    """Esito di un passo precedente: dello stesso congelamento e scritto da un commit col solo diff ammesso."""
    f = ESITI / nome
    if not f.exists():
        raise RuntimeError("manca %s: l'ordine dei comandi e' obbligato" % nome)
    esito_committato("%s/esiti/%s" % (CARTELLA_REL, nome))
    e = json.loads(f.read_text(encoding="utf-8"))
    m = e.get("meta") or {}
    if COMMIT_CONGELAMENTO is None or m.get("congelamento") != COMMIT_CONGELAMENTO:
        raise RuntimeError("%s non e' del congelamento %s" % (nome, COMMIT_CONGELAMENTO))
    verifica_catena(COMMIT_CONGELAMENTO, m["commit"], albero=False)
    return e


# ------------------------------------------------------------------------------------------------ previsioni VIX
def vix_ieri(date, vix) -> np.ndarray:
    """VIX di chiusura del giorno di borsa PRECEDENTE (riga t−1 dell'indice dei giorni), NaN se manca o per t = 0."""
    import pandas as pd
    v = pd.Series(vix).reindex(pd.DatetimeIndex(date)).to_numpy(float)
    return np.r_[np.nan, v[:-1]]


def prevedi_vix(vix_prev: np.ndarray, v: np.ndarray, w: int = W, minimo: int = MIN_COPPIE) -> dict:
    """V1[t] = vix_prev[t]² / 252; V2[t] = kappa_t · V1[t], kappa_t sulle coppie (V1[u], v[u+1]) con u in [t−w, t−1]
    (v[u+1] noto all'origine t), solo coppie con entrambi finiti; NaN con meno di `minimo` coppie. Come c_t, kappa usa
    anche il v dei giorni esclusi (barre parziali), che restano nella stima (§3 del 13/11, R8)."""
    v1 = np.asarray(vix_prev, float) ** 2 / K_ANNO
    n = len(v1)
    v_succ = np.r_[np.asarray(v, float)[1:], np.nan]                 # v_succ[u] = v[u+1]
    ok = np.isfinite(v1) & np.isfinite(v_succ)
    cn = np.cumsum(np.r_[0.0, np.where(ok, v_succ, 0.0)])
    cd = np.cumsum(np.r_[0.0, np.where(ok, v1, 0.0)])
    cc = np.cumsum(np.r_[0, ok.astype(int)])
    kappa = np.full(n, np.nan)
    t = np.arange(w, n)                                               # u da t−w a t−1
    coppie = cc[t] - cc[t - w]
    buono = coppie >= minimo
    kappa[t[buono]] = (cn[t[buono]] - cn[t[buono] - w]) / (cd[t[buono]] - cd[t[buono] - w])
    return {"v1": v1, "v2": kappa * v1, "kappa": kappa}


# ------------------------------------------------------------------------------------------------ perdite
def previsioni_nodi(r, v, vix_prev=None, passo: int = M.PASSO) -> dict:
    """{nome: previsione per v_{t+1} all'origine t} sulla scala di v. Senza `vix_prev` il VIX non si legge."""
    voluti = [BENCHMARK] + list(VARIANTI["garch"])
    out = P.previsioni(r, v, modelli=voluti, passo=passo)
    prev = {m: out["previsioni"][m][:, 0] for m in voluti}
    if vix_prev is not None:
        pv = prevedi_vix(vix_prev, v)
        prev.update({"v1": pv["v1"], "v2": pv["v2"], "kappa": pv["kappa"]})
    return prev


def origini_nodo(nodo, prev, bersaglio, escluse=None) -> np.ndarray:
    ok = np.isfinite(bersaglio)
    for m in [BENCHMARK] + list(VARIANTI[nodo]):
        ok &= np.isfinite(prev[m])
    if escluse is not None:
        ok &= ~escluse
    return np.flatnonzero(ok)


def perdite_nodo(nodo, prev, bersaglio, escluse=None):
    """Origini comuni DENTRO il nodo (varianti + EWMA), bersaglio valido. Restituisce (lb, lm, origini)."""
    t = origini_nodo(nodo, prev, bersaglio, escluse)
    lb = P.qlike(prev[BENCHMARK][t], bersaglio[t])
    lm = np.column_stack([P.qlike(prev[m][t], bersaglio[t]) for m in VARIANTI[nodo]])
    return lb, lm, t


def conteggi_esclusioni(prev, bersaglio, da: int) -> dict:
    """Origini escluse dal nodo VIX dopo l'origine `da` (prima previsione EWMA), per motivo (R3)."""
    s = slice(da, len(bersaglio))
    return {"bersaglio_mancante": int(np.sum(~np.isfinite(bersaglio[s]))),
            "vix_mancante": int(np.sum(~np.isfinite(prev["v1"][s]))),
            "kappa_nan": int(np.sum(np.isfinite(prev["v1"][s]) & ~np.isfinite(prev["kappa"][s])))}


def dispersione_max(lb, lm, ritardi: int = RITARDI_NW) -> float:
    """Solo la sd di Newey-West MASSIMA fra le varianti del differenziale benchmark − variante (R8: niente argmax sulla
    media). `sd_newey_west` toglie la media al suo interno e restituisce solo la deviazione."""
    d = np.asarray(lb)[:, None] - np.asarray(lm)
    return float(max(sd_newey_west(d[:, j], ritardi) for j in range(d.shape[1])))


def _sviluppo(con_vix: bool):
    """Sviluppo SPX500 (holdout chiuso). Il VIX si legge solo con `con_vix`, e solo se i suoi trial sono gia' contati."""
    if con_vix and _trial_vix_registrati() < TRIAL_VIX:
        raise PermissionError("le serie V1 e V2 si contano PRIMA del primo calcolo: sottofamiglia vix con "
                              "trial_cumulati >= %d nel contatore committato" % TRIAL_VIX)
    d = G.carica(STRUMENTO)
    r, v = d["r"].to_numpy(), d["v"].to_numpy()
    b = P.bersagli(v, d["escluso"].to_numpy())[:, 0]
    prev = previsioni_nodi(r, v, vix_ieri(d.index, G.carica_vix()) if con_vix else None)
    return prev, b


def differenziali_sviluppo(prev, b) -> dict:
    """{nodo: (n, k) differenziali QLIKE benchmark − variante sulle origini comuni del nodo}: restano in memoria."""
    out = {}
    for nodo in VARIANTI:
        lb, lm, _t = perdite_nodo(nodo, prev, b)
        out[nodo] = np.asarray(lb)[:, None] - lm
    return out


# ------------------------------------------------------------------------------------------------ bootstrap
def indici_stazionari(n: int, lunghezza: int, blocco: float, rng) -> np.ndarray:
    """Bootstrap stazionario circolare (Politis-Romano): a ogni passo nuova partenza con probabilita' 1/blocco."""
    salti = rng.random(lunghezza) < 1.0 / blocco
    salti[0] = True
    partenze = rng.integers(0, n, size=lunghezza)
    idx = np.empty(lunghezza, int)
    for i in range(lunghezza):
        idx[i] = partenze[i] if salti[i] else (idx[i - 1] + 1) % n
    return idx


def _mappa(funzione, compiti, processi):
    if processi > 1:
        with Pool(processi) as pool:
            return pool.map(funzione, compiti)
    return [funzione(c) for c in compiti]


def _replica_bootstrap(args):
    """Una replica: ricampiona `lunghezza` righe dei differenziali `d0` (gia' preparati), SPA studentizzato.
    Restituisce (rifiuta alla quota, rifiuta al livello massimo, colonna `colonna` in testa, media della colonna)."""
    from motore.core.verifiche import pvalue_spa, spa_studentizzato
    d0, quota, livello_massimo, blocco, semi, lunghezza, reps_spa, colonna = args
    rng = np.random.default_rng(list(semi))
    db = d0[indici_stazionari(len(d0), lunghezza, blocco, rng)]
    seme_spa = int(np.random.SeedSequence(list(semi) + [1]).generate_state(1)[0])
    p = pvalue_spa(spa_studentizzato(np.zeros(len(db)), -db, reps=reps_spa, seed=seme_spa), reps_spa)["p"]
    if colonna is None:
        return bool(p <= quota), bool(p <= livello_massimo), True, float("nan")
    t = db.mean(axis=0) / db.std(axis=0)
    return bool(p <= quota), bool(p <= livello_massimo), int(np.argmax(t)) == colonna, float(db[:, colonna].mean())


# ------------------------------------------------------------------------------------------------ 1. dispersione
def dispersione() -> dict:
    """sd HAC massima e MDE ex ante per nodo sullo sviluppo SPX500, con i conteggi delle origini escluse. I 2 trial di
    V1 e V2 devono essere gia' nel contatore committato (il comando si rifiuta altrimenti); GARCH 0."""
    from motore.core.verifiche import mde
    g = _guardie()
    prev, b = _sviluppo(con_vix=True)
    per_nodo = {}
    for nodo in VARIANTI:
        lb, lm, t = perdite_nodo(nodo, prev, b)
        sd = dispersione_max(lb, lm)
        per_nodo[nodo] = {"sd_hac_max": sd, "origini": int(len(t)),
                          "mde_ex_ante": mde(sd, N_FORWARD, alpha=QUOTE[nodo], code=1)}
    primo = int(np.flatnonzero(np.isfinite(prev[BENCHMARK]))[0])
    per_nodo["vix"]["origini_escluse"] = conteggi_esclusioni(prev, b, primo)
    per_nodo["vix"]["sotto_soglia"] = {m: P.sotto_soglia(prev[m][np.isfinite(prev[m])]) for m in VARIANTI["vix"]}
    risultati = {"ritardi": RITARDI_NW, "per_nodo": per_nodo, "trial": {"vix": TRIAL_VIX, "garch": 0}}
    meta = {**g, "controllo": "dispersione_ridisegno",
            "nota": "nessuna media ne' segno; MDE a una coda alla quota del nodo su 504 origini; D12: un nodo con "
                    "mde_ex_ante > 0,05 esce prima del forward"}
    return _scrivi("ridisegno_dispersione.json", risultati, meta, ufficiale=True)


# ------------------------------------------------------------------------------------------------ 2. dimensione
def dimensione_nodo(d: np.ndarray, quota: float, seme: int, cfg: dict = DIMENSIONE, processi: int = 1) -> dict:
    """Bootstrap dei differenziali (n, k) riportati a media zero; SPA studentizzato su `lunghezza` giorni; p puntuale.
    Passa se rifiuta in <= criterio × quota con tutti i blocchi."""
    d0 = np.asarray(d, float)
    d0 = d0 - d0.mean(axis=0)                               # la media si toglie e non esce
    out = {}
    for blocco in cfg["blocchi"]:
        compiti = [(d0, quota, cfg["livello_massimo"], blocco, (seme, blocco, k), cfg["lunghezza"], cfg["reps_spa"],
                    None) for k in range(cfg["repliche"])]
        ris = _mappa(_replica_bootstrap, compiti, processi)
        out["blocco_%d" % blocco] = {"frequenza_rifiuto": float(np.mean([x[0] for x in ris])),
                                     "frequenza_rifiuto_5pct": float(np.mean([x[1] for x in ris]))}
    passa = all(x["frequenza_rifiuto"] <= cfg["criterio_volte_quota"] * quota for x in out.values())
    out["esito"] = "PASSA" if passa else "FALLISCE"
    return out


def dimensione(processi: int = 1, repliche: int | None = None) -> dict:
    g = _guardie()
    _leggi_esito("ridisegno_dispersione.json")
    rep = repliche or DIMENSIONE["repliche"]
    uff = rep == DIMENSIONE["repliche"]
    cfg = dict(DIMENSIONE, repliche=rep)
    d = differenziali_sviluppo(*_sviluppo(con_vix=True))
    per_nodo = {nodo: dimensione_nodo(d[nodo], QUOTE[nodo], _seme(cfg["semi"][nodo], uff), cfg, processi)
                for nodo in VARIANTI}
    meta = {**g, "controllo": "dimensione_ridisegno", "disegno": cfg,
            "nota": "un nodo che FALLISCE esce prima del forward, quota riservata al round 2"}
    return _scrivi("ridisegno_dimensione.json", {"per_nodo": per_nodo}, meta, ufficiale=uff)


# ------------------------------------------------------------------------------------------------ 3. iniettata (R10)
def iniettata_nodo(d: np.ndarray, quota: float, seme: int, cfg: dict = INIETTATA, processi: int = 1,
                   nomi=None) -> dict:
    """Controllo positivo sui differenziali VERI (R10), prima del forward (terza revisione, bloccante 3).

    I differenziali (n, k) benchmark − variante si portano a media zero (come nella dimensione: il nullo esatto per ogni
    variante) e alla colonna con la sd HAC massima (la meno favorevole; scelta su una deviazione, mai su una media) si
    aggiunge `effetto` (0,05). Bootstrap stazionario di `lunghezza` righe, SPA studentizzato di TUTTE le colonne come nel
    forward; il criterio si legge sulla sola colonna iniettata: una replica conta se lo SPA rifiuta alla quota E la
    colonna iniettata ha la statistica studentizzata piu' alta (le altre, a media zero, non possono far rifiutare per
    merito loro). Passa se conta in >= criterio. Con effetto 0 deve FALLIRE (controllo negativo nei test).
    Esce anche il guadagno realizzato della colonna iniettata nelle repliche (media e sd fra repliche)."""
    d0 = np.asarray(d, float)
    d0 = d0 - d0.mean(axis=0)
    j = int(np.argmax([sd_newey_west(d0[:, q], RITARDI_NW) for q in range(d0.shape[1])]))
    d0[:, j] += cfg["effetto"]
    compiti = [(d0, quota, cfg["livello_massimo"], cfg["blocco"], (seme, cfg["blocco"], k), cfg["lunghezza"],
                cfg["reps_spa"], j) for k in range(cfg["repliche"])]
    ris = _mappa(_replica_bootstrap, compiti, processi)
    conta = [a and testa for a, _b, testa, _m in ris]
    guadagni = np.array([m for *_x, m in ris])
    f = float(np.mean(conta))
    return {"colonna_iniettata": (nomi[j] if nomi else j), "effetto_iniettato": float(cfg["effetto"]),
            "frequenza_rifiuto": f, "frequenza_rifiuto_spa": float(np.mean([x[0] for x in ris])),
            "guadagno_realizzato": float(guadagni.mean()), "guadagno_realizzato_sd": float(guadagni.std()),
            "origini": int(len(d0)), "esito": "PASSA" if f >= cfg["criterio"] else "FALLISCE"}


def iniettata(processi: int = 1, repliche: int | None = None) -> dict:
    """Dopo la dimensione: stessi differenziali di sviluppo (VIX gia' contato), 0 trial in piu'."""
    g = _guardie()
    _leggi_esito("ridisegno_dimensione.json")
    rep = repliche or INIETTATA["repliche"]
    uff = rep == INIETTATA["repliche"]
    cfg = dict(INIETTATA, repliche=rep)
    d = differenziali_sviluppo(*_sviluppo(con_vix=True))
    per_nodo = {nodo: iniettata_nodo(d[nodo], QUOTE[nodo], _seme(cfg["semi"][nodo], uff), cfg, processi,
                                     nomi=VARIANTI[nodo]) for nodo in VARIANTI}
    meta = {**g, "controllo": "iniettata_ridisegno", "disegno": cfg,
            "nota": "differenziali di sviluppo a media zero + 0,05 sulla colonna a sd massima, criterio sulla sola "
                    "colonna iniettata; un nodo che FALLISCE esce prima del forward"}
    return _scrivi("ridisegno_iniettata.json", {"per_nodo": per_nodo}, meta, ufficiale=uff)


# ------------------------------------------------------------------------------------------------ 4. processo (D13)
def stima_processo(r: np.ndarray) -> dict:
    """GJR(1,1,1), media zero, gaussiana. Tre partenze (quella di arch e PARTENZE_PROCESSO): tutte devono convergere
    e la verosimiglianza migliore deve staccare le altre di meno di 1e-3, altrimenti la stima non e' stabile."""
    from arch import arch_model
    mod = arch_model(r, mean="Zero", vol="GARCH", p=1, o=1, q=1, dist="normal", rescale=False)
    fit = [mod.fit(disp="off")] + [mod.fit(disp="off", starting_values=np.array(s)) for s in PARTENZE_PROCESSO]
    if any(f.convergence_flag != 0 for f in fit):
        raise ProcessoNonStimabile("processo: la stima non converge (flag %s)" % [f.convergence_flag for f in fit])
    ll = np.array([f.loglikelihood for f in fit])
    scarto = float(ll.max() - ll.min())
    if scarto > 1e-3:
        raise ProcessoNonStimabile("processo: partenze diverse danno verosimiglianze diverse (scarto %.4g)" % scarto)
    res = fit[int(np.argmax(ll))]
    om, al, ga, be = (float(res.params[k]) for k in ("omega", "alpha[1]", "gamma[1]", "beta[1]"))
    pers = al + ga / 2 + be
    if not 0 < pers < 1:
        raise ProcessoNonStimabile("GJR non stazionario sullo sviluppo: persistenza %.4f" % pers)
    return {"parametri": [om, al, ga, be], "persistenza": pers,
            "convergenza": {"partenze": len(fit), "scarto_loglik": scarto}}


def processo() -> dict:
    """D13: GJR stimato UNA volta su tutti i rendimenti di sviluppo SPX500 (serie gia' contate fra le 54, 0 trial).
    Nessun VIX. Richiede l'iniettata; si scrive prima di `effetto`."""
    g = _guardie()
    _leggi_esito("ridisegno_iniettata.json")
    d = G.carica(STRUMENTO)
    try:
        risultati = {**stima_processo(d["r"].to_numpy()), "origini": int(len(d)), "esito": "PASSA"}
    except ProcessoNonStimabile as errore:            # D17: i positivi non si costruiscono, i due nodi escono
        risultati = {"parametri": None, "origini": int(len(d)), "esito": "USCITA_PROCESSO", "nota": str(errore)}
    meta = {**g, "controllo": "processo_ridisegno",
            "nota": "processo dei positivi simulati (D13); stima unica, nessuna ristima"}
    return _scrivi("ridisegno_processo.json", risultati, meta, ufficiale=True)


# ------------------------------------------------------------------------------------------------ 5-6. effetto e G9
def _sigma_rumore_spx() -> float:
    return float(json.loads((ESITI / "sviluppo.json").read_text(encoding="utf-8"))["sigma_rumore"][STRUMENTO])


def serie_simulata(rng, n: int, parametri: tuple, n_val: int = N_FORWARD):
    """Processo dei positivi: GJR coi parametri dell'SPX500 (D13, 28/11), riscalato sulle ultime `n_val` origini."""
    r, s2 = C.simula("gjr", n, rng, parametri=tuple(parametri))
    return C.riscala_valutazione(r, s2, n_val)


def vix_simulato(tipo: str, s2, f_ewma, sigma_v: float, rng) -> np.ndarray:
    """vix_prev[t] tale che V1[t] = vix_prev[t]²/252 = (varianza vera di t+1 nei positivi, EWMA di t nel negativo) ×
    exp(sigma_v·eps − sigma_v²/2). Nel negativo il candidato e' strettamente peggiore: trova guasti, non prova il
    confine del nullo (lo prova la dimensione, R11)."""
    n = len(s2)
    rumore = np.exp(sigma_v * rng.standard_normal(n) - sigma_v ** 2 / 2)
    base = np.r_[s2[1:], np.nan] if tipo.startswith("positivo") else np.asarray(f_ewma, float)
    return np.sqrt(K_ANNO * base * rumore)


def _differenziale_lungo(nodo, sigma_v, sigma_rumore, n_lungo, seme, parametri):
    rng = np.random.default_rng(seme)
    r, s2 = serie_simulata(rng, n_lungo, parametri)
    v = C.bersaglio_simulato(s2, sigma_rumore, rng)
    voluti = [BENCHMARK] + (list(VARIANTI["garch"]) if nodo == "garch" else [])
    out = P.previsioni(r, v, modelli=voluti, passo=G9["passo_stima"])["previsioni"]
    prev = {m: out[m][:, 0] for m in voluti}
    if nodo == "vix":
        vp = vix_simulato("positivo", s2, prev[BENCHMARK], sigma_v, rng)
        prev.update({k: x for k, x in prevedi_vix(vp, v).items() if k in ("v1", "v2")})
    b = P.bersagli(v, np.zeros(n_lungo, bool))[:, 0]
    lb, lm, _ = perdite_nodo(nodo, prev, b)
    return lb[:, None] - lm


def potenza_attesa(effetto: float, sd: float, n: int, alpha: float) -> float:
    """Potenza a una coda di un test sulla media con effetto e sd dati (approssimazione: ignora la diluizione dello
    SPA fra le varianti, quindi e' un limite superiore)."""
    from scipy.stats import norm
    return float(norm.cdf(effetto * np.sqrt(n) / sd - norm.ppf(1 - alpha)))


def effetto_atteso(nodo: str, sigma_rumore: float, parametri: tuple, sigma_v: float = 0.0, n_lungo: int = 40_000,
                   seme: int = 20261205) -> dict:
    """Guadagno atteso della migliore variante sull'EWMA nel positivo (simulazione lunga), con errore standard HAC."""
    d = _differenziale_lungo(nodo, sigma_v, sigma_rumore, n_lungo, seme, parametri)
    j = int(np.argmax(d.mean(axis=0)))                      # dati SIMULATI: la media qui non e' un dato reale
    sd_j = float(sd_newey_west(d[:, j], RITARDI_NW))
    return {"effetto_atteso": float(d[:, j].mean()), "sd": float(max(sd_newey_west(d[:, q], RITARDI_NW)
                                                                    for q in range(d.shape[1]))),
            "sd_migliore": sd_j, "errore_standard": sd_j / float(np.sqrt(len(d)))}


def tara_sigma_v(sigma_rumore: float, parametri: tuple, obiettivo: float = EFFETTO_RIFERIMENTO,
                 cfg: dict = EFFETTO) -> dict:
    """sigma_v con guadagno atteso pari all'effetto di riferimento (bisezione su simulazione lunga, solo simulato).
    D14 (Matteo, 28/11): se anche a sigma_v minimo (oracolo quasi perfetto) il guadagno non arriva all'obiettivo, la
    radice manca e il nodo VIX ESCE PER POTENZA: sigma_v None, non un errore. Se anche a sigma_v massimo il guadagno
    supera l'obiettivo, e' un guasto (un rumore lognormale di 3 non puo' battere l'EWMA di 0,05): errore."""
    lo, hi = cfg["sigma_v_min"], cfg["sigma_v_max"]

    def eff(s):
        return effetto_atteso("vix", sigma_rumore, parametri, s, cfg["n_lungo_vix"], cfg["seme_vix"])["effetto_atteso"]
    oracolo = effetto_atteso("vix", sigma_rumore, parametri, lo, cfg["n_lungo_vix"], cfg["seme_vix"])
    e_lo, es = oracolo["effetto_atteso"], oracolo["errore_standard"]
    if e_lo <= obiettivo:
        return {"sigma_v": None, "effetto_oracolo": e_lo, "errore_oracolo": es}
    if eff(hi) >= obiettivo:
        raise RuntimeError("tara_sigma_v: guadagno >= %.3f anche con sigma_v %.1f: guasto" % (obiettivo, hi))
    for _ in range(cfg["passi_bisezione"]):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if eff(mid) > obiettivo else (lo, mid)
    return {"sigma_v": (lo + hi) / 2, "effetto_oracolo": e_lo, "errore_oracolo": es}


def effetto() -> dict:
    """Rapporto effetto/MDE e potenza attesa dei positivi, scritto PRIMA del G9. Solo simulazioni (0 trial); sigma del
    rumore dell'SPX500 gia' visto (sviluppo.json). Nodo VIX: D14 (uscita per potenza senza radice); positivo forte su
    5 × 504 origini (D15). Nodo GARCH: potenza attesa riportata (riserva: l'uscita del nodo puo' essere quasi casuale)."""
    from motore.core.verifiche import mde
    g = _guardie()
    pr = _leggi_esito("ridisegno_processo.json")
    sr = _sigma_rumore_spx()
    meta = {**g, "controllo": "effetto_ridisegno", "disegno": EFFETTO,
            "nota": "solo simulazioni; processo GJR stimato sull'SPX500 (D13); il positivo VIX tarato misura la "
                    "potenza a 0,05 su 504 origini, il positivo forte (sigma_v 0,1, 2520 origini, D15) la pipeline; "
                    "D16: forte con potenza attesa < 0,95 = uscita per potenza"}
    if pr["esito"] == "USCITA_PROCESSO":
        per_nodo = {n: {"esito": "USCITA_PROCESSO", "nota": "D17: processo dei positivi non stimabile"}
                    for n in QUOTE}
        return _scrivi("ridisegno_effetto.json", {"sigma_rumore": sr, "per_nodo": per_nodo}, meta, ufficiale=True)
    par = tuple(pr["parametri"])
    tv = tara_sigma_v(sr, par, cfg=EFFETTO)
    per_nodo = {}
    if tv["sigma_v"] is None:
        per_nodo["vix"] = {"sigma_v": None, "effetto_oracolo": tv["effetto_oracolo"],
                           "errore_oracolo": tv["errore_oracolo"], "esito": "USCITA_POTENZA",
                           "nota": "D14: nemmeno l'oracolo a sigma_v minimo mostra 0,05 in 504 origini"}
    else:
        per_nodo["vix"] = {"sigma_v": tv["sigma_v"], "effetto_oracolo": tv["effetto_oracolo"],
                           "errore_oracolo": tv["errore_oracolo"], "esito": "PASSA"}
        ef = effetto_atteso("vix", sr, par, G9["sigma_v_forte"], EFFETTO["n_lungo_vix"], EFFETTO["seme_vix"])
        per_nodo["vix"]["positivo_forte"] = {
            "sigma_v": G9["sigma_v_forte"], "effetto_atteso": ef["effetto_atteso"],
            "origini_valutazione": G9["origini_forte"],
            "potenza_attesa": potenza_attesa(ef["effetto_atteso"], ef["sd_migliore"], G9["origini_forte"], QUOTE["vix"])}
        if per_nodo["vix"]["positivo_forte"]["potenza_attesa"] < POTENZA_MINIMA_FORTE:
            per_nodo["vix"].update({"esito": "USCITA_POTENZA",
                                    "nota": "D16: potenza attesa del positivo forte < 0,95, un suo fallimento non "
                                            "distinguerebbe un guasto"})
    casi = [("garch", dict(n_lungo=EFFETTO["n_lungo_garch"], seme=EFFETTO["seme_garch"]))]
    if tv["sigma_v"] is not None:
        casi.insert(0, ("vix", dict(sigma_v=tv["sigma_v"], n_lungo=EFFETTO["n_lungo_vix"], seme=EFFETTO["seme_vix"])))
    for nodo, kw in casi:
        e = effetto_atteso(nodo, sr, par, **kw)
        m = mde(e["sd"], N_FORWARD, alpha=QUOTE[nodo], code=1)
        per_nodo.setdefault(nodo, {}).update({
            "effetto_atteso": e["effetto_atteso"], "errore_standard": e["errore_standard"], "mde_atteso": m,
            "rapporto": e["effetto_atteso"] / m,
            "potenza_attesa": potenza_attesa(e["effetto_atteso"], e["sd_migliore"], N_FORWARD, QUOTE[nodo])})
    return _scrivi("ridisegno_effetto.json", {"sigma_rumore": sr, "per_nodo": per_nodo}, meta, ufficiale=True)


def _replica_g9(args):
    from motore.core.verifiche import pvalue_spa, spa_studentizzato
    nodo, tipo, k, sigma_v, sigma_rumore, parametri, seme = args
    rng = np.random.default_rng([seme, CODICI_G9[(nodo, tipo)], k])
    n_val = G9["origini_forte"] if tipo == "positivo_forte" else N_FORWARD
    n = (2 * W if nodo == "vix" else W) + n_val + 8          # vix: kappa del negativo aspetta 1.000 giorni di EWMA
    if nodo == "garch" and tipo == "negativo":
        r, s2 = C.riscala_valutazione(*C.simula("igarch", n, rng), n_val)
    else:
        r, s2 = serie_simulata(rng, n, parametri, n_val)
    v = C.bersaglio_simulato(s2, sigma_rumore, rng)
    voluti = [BENCHMARK] + (list(VARIANTI["garch"]) if nodo == "garch" else [])
    out = P.previsioni(r, v, modelli=voluti, passo=G9["passo_stima"])["previsioni"]
    prev = {m: out[m][:, 0] for m in voluti}
    if nodo == "vix":
        sv = G9["sigma_v_forte"] if tipo == "positivo_forte" else sigma_v
        vp = vix_simulato(tipo, s2, prev[BENCHMARK], sv, rng)
        prev.update({x: y for x, y in prevedi_vix(vp, v).items() if x in ("v1", "v2")})
    b = P.bersagli(v, np.zeros(n, bool))[:, 0]
    fuori = np.ones(n, bool)
    fuori[n - n_val - 2: n - 2] = False                     # ultime n_val origini valide
    lb, lm, _ = perdite_nodo(nodo, prev, b, escluse=fuori)
    if len(lb) != n_val:
        raise RuntimeError("G9 %s %s: %d origini invece di %d" % (nodo, tipo, len(lb), n_val))
    seme_spa = int(np.random.SeedSequence([seme, CODICI_G9[(nodo, tipo)], k, 7]).generate_state(1)[0])
    p = pvalue_spa(spa_studentizzato(lb, lm, reps=G9["reps_spa"], seed=seme_spa), G9["reps_spa"])["p"]
    return bool(p <= QUOTE[nodo])


def g9(processi: int = 1, repliche: int | None = None) -> dict:
    """Lettura (R7 (b), D15): il positivo_forte (2520 origini, potenza ~1) che FALLISCE = guasto della pipeline (si
    cerca e si ripara, nessuna uscita); il positivo tarato (504 origini) che FALLISCE col forte che passa = due anni non
    bastano a vedere 0,05: il nodo esce. Un nodo uscito in `effetto` (D14, D16, D17) non si prova."""
    g = _guardie()
    eff = _leggi_esito("ridisegno_effetto.json")
    par = _leggi_esito("ridisegno_processo.json")["parametri"]
    par = tuple(par) if par is not None else None
    sr, sv = _sigma_rumore_spx(), eff["per_nodo"]["vix"].get("sigma_v")
    rep = repliche or G9["repliche"]
    uff = rep == G9["repliche"]
    seme = _seme(G9["seme"], uff)
    per_nodo = {}
    for nodo, tipi in TIPI_G9.items():
        if eff["per_nodo"][nodo].get("esito") in USCITE:
            per_nodo[nodo] = {"esito": "NON_ESEGUITO", "nota": "nodo uscito in effetto (%s)"
                              % eff["per_nodo"][nodo]["esito"]}
            continue
        per_nodo[nodo] = {}
        for tipo in tipi:
            compiti = [(nodo, tipo, k, sv, sr, par, seme) for k in range(rep)]
            f = float(np.mean(_mappa(_replica_g9, compiti, processi)))
            ok = (f >= G9["criterio_positivo"]) if tipo.startswith("positivo") else \
                (f <= G9["criterio_negativo_volte_quota"] * QUOTE[nodo])
            per_nodo[nodo][tipo] = {"frequenza_rifiuto": f, "esito": "PASSA" if ok else "FALLISCE"}
    meta = {**g, "controllo": "g9_ridisegno", "repliche": rep, "disegno": G9,
            "nota": "un positivo che fallisce fa uscire il nodo prima del forward; il forte che fallisce e' un guasto"}
    return _scrivi("ridisegno_g9.json", {"sigma_v": sv, "sigma_rumore": sr, "per_nodo": per_nodo}, meta,
                   ufficiale=uff)


# ------------------------------------------------------------------------------------------------ uscite dei nodi
def nodi_attivi(esiti: dict) -> dict:
    """Nodi che entrano nel forward, dalle uscite scritte prima: dimensione, iniettata, MDE ex ante reale > 0,05 (D12),
    uscita in `effetto` (D14, D16; processo non stimabile D17), G9 (positivo e negativo; un positivo_forte che
    fallisce e' un guasto da riparare, non un'uscita). Restituisce {nodo: quota}."""
    attivi = {}
    for nodo, quota in QUOTE.items():
        if esiti["effetto"]["per_nodo"][nodo].get("esito") in USCITE:          # D14, D16, D17
            continue
        fuori = esiti["iniettata"]["per_nodo"][nodo]["esito"] == "FALLISCE" \
            or esiti["dimensione"]["per_nodo"][nodo]["esito"] == "FALLISCE" \
            or esiti["dispersione"]["per_nodo"][nodo]["mde_ex_ante"] > EFFETTO_RIFERIMENTO
        g = esiti["g9"]["per_nodo"][nodo]
        if g.get("positivo_forte", {}).get("esito") == "FALLISCE":
            raise RuntimeError("G9 positivo_forte del nodo %s FALLISCE: guasto della pipeline" % nodo)
        fuori = fuori or g["positivo"]["esito"] == "FALLISCE" or g["negativo"]["esito"] == "FALLISCE"
        if not fuori:
            attivi[nodo] = quota
    return attivi


# ------------------------------------------------------------------------------------------------ 7. verdetto
PASSI = ("dispersione", "dimensione", "iniettata", "processo", "effetto", "g9")


def _carica_forward(fino_a):
    """Dati SPX500 e VIX dal 2015 al giorno `fino_a` escluso, attraverso il loader delle istantanee R5 (`istantanee.py`,
    diff ammesso dopo il congelamento, da scrivere prima dell'approvazione). Interfaccia fissata ora:
    `istantanee.carica(nome, fino_a) -> DataFrame` indicizzato per giorno con colonne `r`, `v`, `escluso` (una seduta
    senza barre e' esclusa e contata, non ferma la lettura; `r` e `v` sempre FINITI: una seduta senza barre non puo' portare NaN nelle ricorsioni EWMA e GARCH, come in `giorni.carica`), `istantanee.carica_vix(fino_a) -> Series` di chiusure;
    per ogni giorno vale la prima istantanea che lo contiene, ciascuna con sha256 in `istantanee.json`."""
    import istantanee as IS
    with solo_stima():
        return IS.carica(STRUMENTO, fino_a=fino_a), IS.carica_vix(fino_a=fino_a)


def verdetto() -> dict:
    """Dopo il forward. Per ogni nodo attivo: le prime 504 origini valide dal FORWARD_INIZIO, SPA studentizzato
    (100.000 ripetizioni × 4 semi del 13/11, regola dell'intervallo), procedura grafica sui nodi attivi, MDE ex post.
    Escono solo p, intervalli, rifiuti, MDE e conteggi: nessuna perdita su origini precedenti al FORWARD_INIZIO.
    Si scrive una volta (`ridisegno_verdetto.json`)."""
    import pandas as pd
    _valida_forward()
    g = _guardie()
    verifica_data_forward(COMMIT_CONGELAMENTO)
    esiti = {k: _leggi_esito("ridisegno_%s.json" % k) for k in PASSI}
    attivi = nodi_attivi(esiti)
    if not attivi:
        raise RuntimeError("nessun nodo attivo: il forward non ha nulla da verificare")
    d, vix = _carica_forward(pd.Timestamp.now().normalize())
    r, v = d["r"].to_numpy(), d["v"].to_numpy()
    b = P.bersagli(v, d["escluso"].to_numpy())[:, 0]
    prev = previsioni_nodi(r, v, vix_ieri(d.index, vix))
    risultati = verdetto_da_previsioni(prev, b, d.index, attivi, reps=REPS_VERDETTO, semi=SEMI_VERDETTO)
    meta = {**g, "controllo": "verdetto_ridisegno", "disegno": {"reps": REPS_VERDETTO, "semi": SEMI_VERDETTO,
                                                                 "forward_inizio": FORWARD_INIZIO}}
    return _scrivi("ridisegno_verdetto.json", risultati, meta, ufficiale=True)


def verdetto_da_previsioni(prev, b, date, attivi, reps: int = REPS_VERDETTO, semi=SEMI_VERDETTO) -> dict:
    from motore.core.verifiche import mde, procedura_grafica_nodi, pvalue_mc, spa_studentizzato
    (_,), tieni = filtra_forward(date, b)
    pv, iv, mde_post, origini = {}, {}, {}, {}
    for nodo in attivi:
        lb, lm, t = perdite_nodo(nodo, prev, b, escluse=~tieni)
        if len(t) < N_FORWARD:
            raise RuntimeError("forward incompleto per %s: %d origini valide" % (nodo, len(t)))
        lb, lm = lb[:N_FORWARD], lm[:N_FORWARD]
        sup = 0
        for s in semi:
            spa = spa_studentizzato(lb, lm, reps=reps, seed=s)
            sup += int(round(float(spa.pvalues["consistent"]) * reps))
        p = pvalue_mc(sup, reps * len(semi))
        pv[nodo], iv[nodo] = {nodo: p["p"]}, {nodo: [p["low"], p["high"]]}
        mde_post[nodo] = mde(dispersione_max(lb, lm), N_FORWARD, alpha=attivi[nodo], code=1)
        origini[nodo] = {"prima": str(pd_data(date, t[0])), "ultima": str(pd_data(date, t[N_FORWARD - 1]))}
    proc = procedura_grafica_nodi(pv, dict(attivi), intervalli=iv)
    return {"attivi": dict(attivi), "p": pv, "intervalli": iv, "rifiutate": proc["rifiutate"],
            "mde_ex_post": mde_post, "origini": origini}


def pd_data(date, i):
    import pandas as pd
    return pd.DatetimeIndex(date)[i].date()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("comando", choices=PASSI + ("verdetto",))
    ap.add_argument("--processi", type=int, default=1)
    ap.add_argument("--repliche", type=int, default=None)
    a = ap.parse_args()
    if a.comando == "dispersione":
        dispersione()
    elif a.comando == "dimensione":
        dimensione(a.processi, a.repliche)
    elif a.comando == "iniettata":
        iniettata(a.processi, a.repliche)
    elif a.comando == "processo":
        processo()
    elif a.comando == "effetto":
        effetto()
    elif a.comando == "g9":
        g9(a.processi, a.repliche)
    else:
        verdetto()


if __name__ == "__main__":
    main()
