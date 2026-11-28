"""Ridisegno della famiglia `volatilita`, round 1: codice del commit di congelamento.

Decisioni: DECISIONS 2026-11-24 (7), 2026-11-27 (2), 2026-11-28, 2026-11-28 (2); referto
`magazzino/registro/referti/proprieta_volatilita_ridisegno_2026-11-27.md`.

Disegno: SPX500, h = 1, bersaglio v_{t+1} del §3 del 13/11, perdita QLIKE, benchmark EWMA 0,94 riscalata con c_t.
- nodo **vix** (1,25%): V1 = VIX_{t-1}² / 252 (VIX Cboe di chiusura del giorno di borsa PRECEDENTE: il VIX delle 16:15
  di t e' un look-ahead sul giorno XNYS che chiude alle 16:00); V2 = kappa_t · V1, kappa_t = somma v_{u+1} / somma V1_u
  sulle coppie della finestra di 1.000 giorni gia' osservate all'origine (almeno 900 coppie valide, altrimenti NaN).
- nodo **garch** (2,5%): GARCH(1,1), GJR, EGARCH di `pipeline.py`, con c_t.
- GEX fuori dal round 1 (quota 1,25% riservata).

Ordine obbligato dei comandi (dalla radice di `trad`), ciascuno con le guardie di `guardie.py` (albero pulito, versioni,
sha256 dei dati) e ciascuno scrive il suo esito UNA volta, solo con le repliche pre-registrate:
  1. ridisegno.py iniettata [--processi 8]   # controllo positivo sui dati veri (R10), senza leggere il VIX: 0 trial
  2. ridisegno.py dispersione                # sd HAC massima + MDE ex ante; richiede vix con trial_cumulati >= 2
  3. ridisegno.py dimensione [--processi 8]  # richiede la dispersione dello stesso commit
  4. ridisegno.py processo                   # GJR stimato UNA volta sullo sviluppo SPX500 (D13): processo dei positivi
  5. ridisegno.py effetto                    # rapporto effetto/MDE dei positivi simulati, PRIMA del G9
  6. ridisegno.py g9 [--processi 8]
  7. ridisegno.py verdetto                   # solo dopo il forward (FORWARD_INIZIO)
`--repliche N` diverso dal pre-registrato stampa a schermo e non scrive nulla (prova).

GUARDIE. (1) Sullo sviluppo escono solo deviazioni, MDE, frequenze e conteggi (CHIAVI_AMMESSE): mai medie o segni dei
differenziali del VIX. (2) `solo_stima()` consente di leggere il blocco 2024-11-11 -> inizio del forward SOLO come
finestra di stima, e solo con FORWARD_INIZIO >= MINIMO_FORWARD; `verdetto` non fa uscire perdite, kappa, c o aggregati
su origini precedenti a FORWARD_INIZIO (`filtra_forward`). Residuo dichiarato: dalle previsioni del forward salvate si
puo' risalire a kappa_t delle prime origini.
"""
from __future__ import annotations

import argparse
import contextlib
import json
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
from potenza import sd_newey_west, tara_w  # noqa: E402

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
FINE_SIGILLATO = "2026-11-10"
MINIMO_FORWARD = "2026-12-01"             # il forward non puo' iniziare prima (B3): dopo il blocco e dopo il congelamento
FORWARD_INIZIO = None                     # data d'approvazione della pre-registrazione: si scrive li', non prima
SEMI_VERDETTO = (20261113, 20261114, 20261115, 20261116)     # come il §6 del 13/11 (R2)
REPS_VERDETTO = 100_000

DIMENSIONE = dict(blocchi=(21, 63), repliche=2000, reps_spa=10_000, lunghezza=N_FORWARD,
                  semi={"vix": 20261201, "garch": 20261202}, criterio_volte_quota=2.0, livello_massimo=0.05)
G9 = dict(repliche=200, reps_spa=10_000, seme=20261204,
          n_serie={"garch": W + N_FORWARD + 8, "vix": 2 * W + N_FORWARD + 8}, passo_stima=20,
          criterio_positivo=0.80, criterio_negativo_volte_quota=2.0, sigma_v_forte=0.1)
INIETTATA = dict(repliche=200, reps_spa=10_000, blocco=21, seme=20261208, criterio=0.80,
                 sigma_diluizione=0.5, n_diluizione=2)
CODICI_G9 = {("vix", "positivo"): 1, ("vix", "negativo"): 2, ("garch", "positivo"): 3, ("garch", "negativo"): 4,
             ("vix", "positivo_forte"): 5}
TIPI_G9 = {"vix": ("positivo", "positivo_forte", "negativo"), "garch": ("positivo", "negativo")}
CHIAVI_AMMESSE = {"controllo", "commit", "versioni", "sha256", "nodo", "sd_hac_max", "mde_ex_ante", "origini",
                  "ritardi", "trial", "frequenza_rifiuto", "frequenza_rifiuto_5pct", "esito", "disegno", "repliche",
                  "sigma_v", "sigma_rumore", "effetto_atteso", "errore_standard", "mde_atteso", "rapporto", "nota",
                  "per_nodo", "origini_escluse", "kappa_nan", "vix_mancante", "bersaglio_mancante", "sotto_soglia",
                  "peso_iniettato", "origini_taratura", "origini_prova", "parametri", "persistenza"}
NOMI_CONTENITORI = set(VARIANTI) | {"blocco_21", "blocco_63"} | set(TIPI_G9["vix"]) | set(VARIANTI["vix"]) \
    | set(VARIANTI["garch"]) | {BENCHMARK}


# ------------------------------------------------------------------------------------------------ guardie
def _controlla_chiavi(d):
    if isinstance(d, dict):
        extra = set(d) - CHIAVI_AMMESSE - NOMI_CONTENITORI
        if extra:
            raise AssertionError("chiavi non ammesse in uscita: %s" % sorted(extra))
        for x in d.values():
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


def _guardie() -> dict:
    """Guardie della famiglia (albero pulito nei percorsi protetti, versioni, sha256): legano l'esito al commit."""
    g = GU.verifica(git=True)
    return {"commit": g["commit"], "versioni": g["versioni"], "sha256": g["sha256"]}


def _scrivi(nome: str, esito: dict, ufficiale: bool) -> None:
    """Scrive l'esito una sola volta e solo con le repliche pre-registrate; altrimenti stampa e basta (prova)."""
    _controlla_chiavi(esito)
    testo = json.dumps(esito, indent=1)
    print(testo)
    if not ufficiale:
        print("(prova con repliche diverse dal pre-registrato: nessun file scritto)")
        return
    f = ESITI / nome
    if f.exists():
        raise FileExistsError("%s esiste gia': un esito non si riscrive" % f.name)
    tmp = f.with_suffix(".tmp")
    tmp.write_text(testo, encoding="utf-8")
    tmp.replace(f)


def _leggi_esito(nome: str, commit: str | None = None) -> dict:
    f = ESITI / nome
    if not f.exists():
        raise RuntimeError("manca %s: l'ordine dei comandi e' obbligato" % nome)
    e = json.loads(f.read_text(encoding="utf-8"))
    if commit is not None and e.get("commit") != commit:
        raise RuntimeError("%s e' di un altro commit (%s)" % (nome, e.get("commit")))
    return e


def _trial_vix_registrati() -> int:
    fam = [f for f in json.loads(LEDGER.read_text(encoding="utf-8"))["famiglie"] if f["id"] == "volatilita"][0]
    return int([s for s in fam["sottofamiglie"] if s["id"] == "vix"][0].get("trial_cumulati") or 0)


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


# ------------------------------------------------------------------------------------------------ 1. iniettata (R10)
def _replica_iniettata(args):
    from motore.core.verifiche import pvalue_spa, spa_studentizzato
    lb, lm, quota, k, cfg = args
    rng = np.random.default_rng([cfg["seme"], k])
    idx = indici_stazionari(len(lb), N_FORWARD, cfg["blocco"], rng)
    seme_spa = int(np.random.SeedSequence([cfg["seme"], k, 3]).generate_state(1)[0])
    spa = spa_studentizzato(lb[idx], lm[idx], reps=cfg["reps_spa"], seed=seme_spa)
    return bool(pvalue_spa(spa, cfg["reps_spa"])["p"] <= quota)


def iniettata_nodo(f_ewma, bersaglio, diluizione: np.ndarray, quota: float, cfg: dict = INIETTATA,
                   processi: int = 1) -> dict:
    """Controllo positivo sui dati veri (R10), prima del forward. Origini divise: TARATURA (tutte tranne le ultime 504)
    e PROVA (ultime 504, disgiunte). Sulla taratura si trova w con guadagno medio = EFFETTO_RIFERIMENTO per
    f_inj = f_ewma^(1−w)·v^w (variante con look-ahead, un oracolo parziale); sulla prova si ricampiona (bootstrap
    stazionario, `repliche`) e si fa lo SPA della variante iniettata INSIEME alle varianti di diluizione. Passa se
    rifiuta in >= criterio. Un nodo che fallisce esce prima del forward."""
    n = len(f_ewma)
    tar, pro = slice(0, n - N_FORWARD), slice(n - N_FORWARD, n)
    w = tara_w(f_ewma[tar], bersaglio[tar], EFFETTO_RIFERIMENTO)
    if not np.isfinite(w):
        raise RuntimeError("iniettata: guadagno di riferimento irraggiungibile sulla taratura")
    f_inj = f_ewma[pro] ** (1 - w) * bersaglio[pro] ** w
    lb = P.qlike(f_ewma[pro], bersaglio[pro])
    lm = np.column_stack([P.qlike(f_inj, bersaglio[pro])] +
                         [P.qlike(diluizione[pro, j], bersaglio[pro]) for j in range(diluizione.shape[1])])
    ris = _mappa(_replica_iniettata, [(lb, lm, quota, k, cfg) for k in range(cfg["repliche"])], processi)
    f = float(np.mean(ris))
    return {"peso_iniettato": float(w), "origini_taratura": int(n - N_FORWARD), "origini_prova": N_FORWARD,
            "frequenza_rifiuto": f, "esito": "PASSA" if f >= cfg["criterio"] else "FALLISCE"}


def iniettata(processi: int = 1, repliche: int | None = None) -> dict:
    """Non legge il VIX: per il nodo vix la diluizione e' EWMA × rumore lognormale (due copie), per il nodo garch le tre
    varianti vere (serie gia' contate). Origini: quelle valide per EWMA e GARCH. 0 trial."""
    g = _guardie()
    cfg = dict(INIETTATA, repliche=repliche or INIETTATA["repliche"])
    prev, b = _sviluppo(con_vix=False)
    t = origini_nodo("garch", prev, b)
    fe, bb = prev[BENCHMARK][t], b[t]
    rng = np.random.default_rng([cfg["seme"], 99])
    s = cfg["sigma_diluizione"]
    dil_vix = np.column_stack([fe * np.exp(s * rng.standard_normal(len(fe)) - s ** 2 / 2)
                               for _ in range(cfg["n_diluizione"])])
    dil_garch = np.column_stack([prev[m][t] for m in VARIANTI["garch"]])
    per_nodo = {"vix": iniettata_nodo(fe, bb, dil_vix, QUOTE["vix"], cfg, processi),
                "garch": iniettata_nodo(fe, bb, dil_garch, QUOTE["garch"], cfg, processi)}
    esito = {"controllo": "iniettata_ridisegno", **g, "per_nodo": per_nodo,
             "disegno": {k: v for k, v in cfg.items()},
             "nota": "variante iniettata tarata sulla taratura (guadagno 0,05), provata sulle ultime 504 origini di "
                     "sviluppo; il VIX non si legge; un nodo che FALLISCE esce prima del forward"}
    _scrivi("ridisegno_iniettata.json", esito, ufficiale=cfg["repliche"] == INIETTATA["repliche"])
    return esito


# ------------------------------------------------------------------------------------------------ 2. dispersione
def dispersione() -> dict:
    """sd HAC massima e MDE ex ante per nodo sullo sviluppo SPX500, con i conteggi delle origini escluse. I 2 trial di
    V1 e V2 devono essere gia' nel contatore committato (il comando si rifiuta altrimenti); GARCH 0."""
    from motore.core.verifiche import mde
    g = _guardie()
    _leggi_esito("ridisegno_iniettata.json")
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
    esito = {"controllo": "dispersione_ridisegno", **g, "ritardi": RITARDI_NW, "per_nodo": per_nodo,
             "trial": {"vix": TRIAL_VIX, "garch": 0},
             "nota": "nessuna media ne' segno; MDE a una coda alla quota del nodo su 504 origini"}
    _scrivi("ridisegno_dispersione.json", esito, ufficiale=True)
    return esito


# ------------------------------------------------------------------------------------------------ 3. dimensione
def _replica_dimensione(args):
    from motore.core.verifiche import pvalue_spa, spa_studentizzato
    d0, quota, blocco, seme, k, cfg = args
    rng = np.random.default_rng([seme, blocco, k])
    db = d0[indici_stazionari(len(d0), cfg["lunghezza"], blocco, rng)]
    seme_spa = int(np.random.SeedSequence([seme, blocco, k, 1]).generate_state(1)[0])
    spa = spa_studentizzato(np.zeros(len(db)), -db, reps=cfg["reps_spa"], seed=seme_spa)
    p = pvalue_spa(spa, cfg["reps_spa"])["p"]
    return bool(p <= quota), bool(p <= cfg["livello_massimo"])


def dimensione_nodo(d: np.ndarray, quota: float, seme: int, cfg: dict = DIMENSIONE, processi: int = 1) -> dict:
    """Bootstrap dei differenziali (n, k) riportati a media zero; SPA studentizzato su `lunghezza` giorni; p puntuale.
    Passa se rifiuta in <= criterio × quota con tutti i blocchi."""
    d0 = np.asarray(d, float)
    d0 = d0 - d0.mean(axis=0)                               # la media si toglie e non esce
    out = {}
    for blocco in cfg["blocchi"]:
        ris = _mappa(_replica_dimensione, [(d0, quota, blocco, seme, k, cfg) for k in range(cfg["repliche"])],
                     processi)
        out["blocco_%d" % blocco] = {"frequenza_rifiuto": float(np.mean([a for a, _ in ris])),
                                     "frequenza_rifiuto_5pct": float(np.mean([b for _, b in ris]))}
    passa = all(x["frequenza_rifiuto"] <= cfg["criterio_volte_quota"] * quota for x in out.values())
    out["esito"] = "PASSA" if passa else "FALLISCE"
    return out


def dimensione(processi: int = 1, repliche: int | None = None) -> dict:
    g = _guardie()
    _leggi_esito("ridisegno_dispersione.json", commit=g["commit"])
    cfg = dict(DIMENSIONE, repliche=repliche or DIMENSIONE["repliche"])
    prev, b = _sviluppo(con_vix=True)
    per_nodo = {}
    for nodo in VARIANTI:
        lb, lm, _t = perdite_nodo(nodo, prev, b)
        per_nodo[nodo] = dimensione_nodo(np.asarray(lb)[:, None] - lm, QUOTE[nodo], cfg["semi"][nodo], cfg, processi)
    esito = {"controllo": "dimensione_ridisegno", **g, "per_nodo": per_nodo,
             "disegno": {k: (list(v) if isinstance(v, tuple) else v) for k, v in cfg.items() if k != "semi"},
             "nota": "un nodo che FALLISCE esce prima del forward, quota riservata al round 2"}
    _scrivi("ridisegno_dimensione.json", esito, ufficiale=cfg["repliche"] == DIMENSIONE["repliche"])
    return esito


# ------------------------------------------------------------------------------------------------ 4-5. G9
def _sigma_rumore_spx() -> float:
    return float(json.loads((ESITI / "sviluppo.json").read_text(encoding="utf-8"))["sigma_rumore"][STRUMENTO])


def parametri_processo() -> tuple:
    """Parametri GJR (omega, alpha, gamma, beta) dei positivi, stimati una volta sullo sviluppo SPX500 (D13)."""
    return tuple(_leggi_esito("ridisegno_processo.json")["parametri"])


def serie_simulata(rng, n: int, parametri: tuple | None = None):
    """Processo dei positivi: GJR coi parametri dell'SPX500 (D13, 28/11), al posto di (0,02; 0,03; 0,10; 0,90) del
    13/11, che rendeva la varianza troppo poco prevedibile (un oracolo batteva l'EWMA di 0,039 di QLIKE)."""
    r, s2 = C.simula("gjr", n, rng, parametri=parametri or parametri_processo())
    return C.riscala_valutazione(r, s2, N_FORWARD)


def processo() -> dict:
    """D13: GJR(1,1,1), media zero, gaussiana, stimato UNA volta su tutti i rendimenti di sviluppo SPX500 (serie gia'
    contate fra le 54, 0 trial). Nessun VIX. Si scrive prima di `effetto`."""
    from arch import arch_model
    g = _guardie()
    d = G.carica(STRUMENTO)
    res = arch_model(d["r"].to_numpy(), mean="Zero", vol="GARCH", p=1, o=1, q=1, dist="normal",
                     rescale=False).fit(disp="off")
    om, al, ga, be = (float(res.params[k]) for k in ("omega", "alpha[1]", "gamma[1]", "beta[1]"))
    pers = al + ga / 2 + be
    if not 0 < pers < 1:
        raise RuntimeError("GJR non stazionario sullo sviluppo: persistenza %.4f" % pers)
    esito = {"controllo": "processo_ridisegno", **g, "parametri": [om, al, ga, be], "persistenza": pers,
             "origini": int(len(d)), "nota": "processo dei positivi simulati (D13); stima unica, nessuna ristima"}
    _scrivi("ridisegno_processo.json", esito, ufficiale=True)
    return esito


def vix_simulato(tipo: str, s2, f_ewma, sigma_v: float, rng) -> np.ndarray:
    """vix_prev[t] tale che V1[t] = vix_prev[t]²/252 = (varianza vera di t+1 nei positivi, EWMA di t nel negativo) ×
    exp(sigma_v·eps − sigma_v²/2). Nel negativo il candidato e' strettamente peggiore: trova guasti, non prova il
    confine del nullo (lo prova la dimensione, R11)."""
    n = len(s2)
    rumore = np.exp(sigma_v * rng.standard_normal(n) - sigma_v ** 2 / 2)
    base = np.r_[s2[1:], np.nan] if tipo.startswith("positivo") else np.asarray(f_ewma, float)
    return np.sqrt(K_ANNO * base * rumore)


def _differenziale_lungo(nodo, sigma_v, sigma_rumore, n_lungo, seme):
    rng = np.random.default_rng(seme)
    r, s2 = serie_simulata(rng, n_lungo)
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


def effetto_atteso(nodo: str, sigma_rumore: float, sigma_v: float = 0.0, n_lungo: int = 40_000,
                   seme: int = 20261205) -> dict:
    """Guadagno atteso della migliore variante sull'EWMA nel positivo (simulazione lunga), con errore standard HAC."""
    d = _differenziale_lungo(nodo, sigma_v, sigma_rumore, n_lungo, seme)
    j = int(np.argmax(d.mean(axis=0)))                      # dati SIMULATI: la media qui non e' un dato reale
    sd = float(max(sd_newey_west(d[:, q], RITARDI_NW) for q in range(d.shape[1])))
    return {"effetto_atteso": float(d[:, j].mean()), "sd": sd,
            "errore_standard": float(sd_newey_west(d[:, j], RITARDI_NW) / np.sqrt(len(d)))}


def tara_sigma_v(sigma_rumore: float, obiettivo: float = EFFETTO_RIFERIMENTO, lo=0.05, hi=3.0) -> float:
    """sigma_v con guadagno atteso pari all'effetto di riferimento (bisezione su simulazione lunga, solo simulato).
    La radice deve stare in [lo, hi]: si controlla ai due estremi (R7 (e))."""
    def g(s):
        return effetto_atteso("vix", sigma_rumore, s)["effetto_atteso"] - obiettivo
    if not (g(lo) > 0 > g(hi)):
        raise RuntimeError("tara_sigma_v: la radice non sta fra %.2f e %.2f" % (lo, hi))
    for _ in range(14):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if g(mid) > 0 else (lo, mid)
    return (lo + hi) / 2


def effetto() -> dict:
    """Rapporto effetto/MDE dei positivi, scritto PRIMA del G9. Solo simulazioni (0 trial); sigma del rumore
    dell'SPX500 gia' visto (sviluppo.json)."""
    from motore.core.verifiche import mde
    g = _guardie()
    _leggi_esito("ridisegno_processo.json", commit=g["commit"])
    sr = _sigma_rumore_spx()
    sv = tara_sigma_v(sr)
    per_nodo = {}
    for nodo, kw in (("vix", dict(sigma_v=sv)), ("garch", dict(n_lungo=20_000, seme=20261207))):
        e = effetto_atteso(nodo, sr, **kw)
        m = mde(e["sd"], N_FORWARD, alpha=QUOTE[nodo], code=1)
        per_nodo[nodo] = {"effetto_atteso": e["effetto_atteso"], "errore_standard": e["errore_standard"],
                          "mde_atteso": m, "rapporto": e["effetto_atteso"] / m}
    esito = {"controllo": "effetto_ridisegno", **g, "sigma_rumore": sr, "sigma_v": sv, "per_nodo": per_nodo,
             "nota": "solo simulazioni; processo GJR stimato sull'SPX500 (D13); il positivo VIX misura la potenza a 0,05 (tarato), "
                     "il positivo_forte (sigma_v 0,1) controlla la pipeline; il positivo GARCH usa lo stesso processo"}
    _scrivi("ridisegno_effetto.json", esito, ufficiale=True)
    return esito


def _replica_g9(args):
    from motore.core.verifiche import pvalue_spa, spa_studentizzato
    nodo, tipo, k, sigma_v, sigma_rumore, parametri = args
    rng = np.random.default_rng([G9["seme"], CODICI_G9[(nodo, tipo)], k])
    n = G9["n_serie"][nodo]                                 # vix: kappa del negativo aspetta 1.000 giorni di EWMA
    if nodo == "garch" and tipo == "negativo":
        r, s2 = C.riscala_valutazione(*C.simula("igarch", n, rng), N_FORWARD)
    else:
        r, s2 = serie_simulata(rng, n, parametri)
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
    fuori[n - N_FORWARD - 2: n - 2] = False                    # ultime 504 origini valide
    lb, lm, _ = perdite_nodo(nodo, prev, b, escluse=fuori)
    if len(lb) != N_FORWARD:
        raise RuntimeError("G9 %s %s: %d origini invece di %d" % (nodo, tipo, len(lb), N_FORWARD))
    seme_spa = int(np.random.SeedSequence([G9["seme"], CODICI_G9[(nodo, tipo)], k, 7]).generate_state(1)[0])
    p = pvalue_spa(spa_studentizzato(lb, lm, reps=G9["reps_spa"], seed=seme_spa), G9["reps_spa"])["p"]
    return bool(p <= QUOTE[nodo])


def g9(processi: int = 1, repliche: int | None = None) -> dict:
    """Lettura (R7 (b)): il positivo_forte FALLISCE = guasto della pipeline (si cerca e si ripara, nessuna uscita);
    il positivo (tarato a 0,05) FALLISCE con il forte che passa = due anni non bastano a vedere 0,05: il nodo esce."""
    g = _guardie()
    eff = _leggi_esito("ridisegno_effetto.json", commit=g["commit"])
    sr, sv, par = _sigma_rumore_spx(), eff["sigma_v"], parametri_processo()
    rep = repliche or G9["repliche"]
    per_nodo = {}
    for nodo, tipi in TIPI_G9.items():
        per_nodo[nodo] = {}
        for tipo in tipi:
            f = float(np.mean(_mappa(_replica_g9, [(nodo, tipo, k, sv, sr, par) for k in range(rep)], processi)))
            ok = (f >= G9["criterio_positivo"]) if tipo.startswith("positivo") else \
                (f <= G9["criterio_negativo_volte_quota"] * QUOTE[nodo])
            per_nodo[nodo][tipo] = {"frequenza_rifiuto": f, "esito": "PASSA" if ok else "FALLISCE"}
    esito = {"controllo": "g9_ridisegno", **g, "repliche": rep, "sigma_v": sv, "sigma_rumore": sr,
             "per_nodo": per_nodo, "nota": "un positivo che fallisce fa uscire il nodo prima del forward"}
    _scrivi("ridisegno_g9.json", esito, ufficiale=rep == G9["repliche"])
    return esito


# ------------------------------------------------------------------------------------------------ uscite dei nodi
def nodi_attivi(esiti: dict) -> dict:
    """Nodi che entrano nel forward, dalle uscite scritte prima: iniettata, dimensione, G9 (positivo e negativo; un
    positivo_forte che fallisce e' un guasto da riparare, non un'uscita), e MDE ex ante reale > 0,05 (D12, Matteo
    28/11). Restituisce {nodo: quota}."""
    attivi = {}
    for nodo, quota in QUOTE.items():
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


# ------------------------------------------------------------------------------------------------ 6. verdetto
def verdetto() -> dict:
    """Dopo il forward. Per ogni nodo attivo: le prime 504 origini valide dal FORWARD_INIZIO, SPA studentizzato
    (100.000 ripetizioni × 4 semi del 13/11, regola dell'intervallo), procedura grafica sui nodi attivi, MDE ex post.
    Escono solo p, intervalli, rifiuti, MDE e conteggi: nessuna perdita su origini precedenti al FORWARD_INIZIO."""
    from motore.core.verifiche import mde, procedura_grafica_nodi, pvalue_mc, spa_studentizzato
    import pandas as pd
    _valida_forward()
    g = _guardie()
    esiti = {k: _leggi_esito("ridisegno_%s.json" % k) for k in ("iniettata", "dispersione", "dimensione", "g9")}
    attivi = nodi_attivi(esiti)
    if not attivi:
        raise RuntimeError("nessun nodo attivo: il forward non ha nulla da verificare")
    oggi = pd.Timestamp.now().normalize()
    with solo_stima():
        d = G.carica(STRUMENTO, fino_a=oggi)
        vix = G.carica_vix(fino_a=oggi)
    r, v = d["r"].to_numpy(), d["v"].to_numpy()
    b = P.bersagli(v, d["escluso"].to_numpy())[:, 0]
    prev = previsioni_nodi(r, v, vix_ieri(d.index, vix))
    return verdetto_da_previsioni(prev, b, d.index, attivi, g["commit"], mde, procedura_grafica_nodi, pvalue_mc,
                                  spa_studentizzato)


def verdetto_da_previsioni(prev, b, date, attivi, commit, mde, procedura_grafica_nodi, pvalue_mc, spa_studentizzato,
                           reps: int = REPS_VERDETTO, semi=SEMI_VERDETTO) -> dict:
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
        pv[nodo], iv[nodo] = {nodo: p["p"]}, {nodo: (p["low"], p["high"])}
        mde_post[nodo] = mde(dispersione_max(lb, lm), N_FORWARD, alpha=attivi[nodo], code=1)
        origini[nodo] = {"prima": str(pd_data(date, t[0])), "ultima": str(pd_data(date, t[N_FORWARD - 1]))}
    proc = procedura_grafica_nodi(pv, dict(attivi), intervalli=iv)
    return {"p": pv, "intervalli": iv, "rifiutate": proc["rifiutate"], "mde_ex_post": mde_post,
            "origini": origini, "commit": commit}


def pd_data(date, i):
    import pandas as pd
    return pd.DatetimeIndex(date)[i].date()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("comando", choices=("iniettata", "dispersione", "dimensione", "processo", "effetto", "g9",
                                        "verdetto"))
    ap.add_argument("--processi", type=int, default=1)
    ap.add_argument("--repliche", type=int, default=None)
    a = ap.parse_args()
    if a.comando == "iniettata":
        iniettata(a.processi, a.repliche)
    elif a.comando == "dispersione":
        dispersione()
    elif a.comando == "dimensione":
        dimensione(a.processi, a.repliche)
    elif a.comando == "processo":
        processo()
    elif a.comando == "effetto":
        effetto()
    elif a.comando == "g9":
        g9(a.processi, a.repliche)
    else:
        print(json.dumps(verdetto(), indent=1, default=str))


if __name__ == "__main__":
    main()
