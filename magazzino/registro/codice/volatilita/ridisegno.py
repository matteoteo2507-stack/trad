"""Ridisegno della famiglia `volatilita`, round 1: codice del commit di congelamento.

Decisioni: DECISIONS 2026-11-24 (7), 2026-11-27 (2), 2026-11-28, 2026-11-28 (2); referto
`magazzino/registro/referti/proprieta_volatilita_ridisegno_2026-11-27.md`.

Disegno: SPX500, h = 1, bersaglio v_{t+1} del §3 del 13/11, perdita QLIKE, benchmark EWMA 0,94 riscalata con c_t.
- nodo **vix** (1,25%): V1 = VIX_{t-1}² / 252 (VIX Cboe di chiusura del giorno di borsa PRECEDENTE: il VIX delle 16:15
  di t e' un look-ahead sul giorno XNYS che chiude alle 16:00); V2 = kappa_t · V1, kappa_t = somma v_{u+1} / somma V1_u
  sulle coppie della finestra di 1.000 giorni gia' osservate all'origine (almeno 900 coppie valide, altrimenti NaN).
- nodo **garch** (2,5%): GARCH(1,1), GJR, EGARCH di `pipeline.py`, con c_t.
- GEX fuori dal round 1 (quota 1,25% riservata).

Comandi (dalla radice di `trad`):
  python magazzino/registro/codice/volatilita/ridisegno.py dispersione     # sd HAC massima per nodo (VIX: 2 trial)
  python magazzino/registro/codice/volatilita/ridisegno.py dimensione [--processi 8] [--repliche N]
  python magazzino/registro/codice/volatilita/ridisegno.py effetto         # rapporto effetto/MDE dei positivi, PRIMA del G9
  python magazzino/registro/codice/volatilita/ridisegno.py g9 [--processi 8] [--repliche N]
  python magazzino/registro/codice/volatilita/ridisegno.py verdetto        # solo dopo il forward (FORWARD_INIZIO)

GUARDIE. (1) Sullo sviluppo escono solo deviazioni, frequenze e conteggi (CHIAVI_AMMESSE): mai medie o segni dei
differenziali. (2) `solo_stima()` consente di leggere il blocco 2024-11-11 -> inizio del forward SOLO come finestra di
stima; `verdetto` rifiuta finche' FORWARD_INIZIO e' None e non fa uscire perdite, kappa, c o aggregati su origini
precedenti a FORWARD_INIZIO (`filtra_forward`). Residuo dichiarato: dalle previsioni del forward salvate si puo'
risalire a kappa_t delle prime origini.
"""
from __future__ import annotations

import argparse
import contextlib
import json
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
import modelli as M  # noqa: E402
import pipeline as P  # noqa: E402
from potenza import sd_newey_west, tara_w  # noqa: E402

ESITI = QUI / "esiti"
STRUMENTO = "SPX500"
QUOTE = {"vix": 0.0125, "garch": 0.025}
RISERVATE = {"gex": 0.0125}
VARIANTI = {"vix": ("v1", "v2"), "garch": ("garch", "gjr", "egarch")}
BENCHMARK = "ewma"
W = M.W                                   # 1.000 giorni di borsa (finestre di c_t, kappa_t, stima)
K_ANNO = 252                              # V1 = VIX² / 252: varianza per giorno di borsa
MIN_COPPIE = 900                          # coppie valide minime per kappa_t (90% della finestra)
RITARDI_NW = 4                            # max(h − 1, 4) con h = 1
N_FORWARD = 504                           # due anni di borsa (decisione 7)
EFFETTO_RIFERIMENTO = 0.05                # QLIKE, unico per i due nodi (R7)
FORWARD_INIZIO = None                     # data d'approvazione della pre-registrazione: si scrive li', non prima

DIMENSIONE = dict(blocchi=(21, 63), repliche=2000, reps_spa=10_000, lunghezza=N_FORWARD,
                  semi={"vix": 20261201, "garch": 20261202}, criterio_volte_quota=2.0, livello_massimo=0.05)
G9 = dict(repliche=200, reps_spa=10_000, seme=20261204, n_serie={"garch": W + N_FORWARD + 8, "vix": 2 * W + N_FORWARD + 8},
          passo_stima=20,
          criterio_positivo=0.80, criterio_negativo_volte_quota=2.0)
CODICI_G9 = {("vix", "positivo"): 1, ("vix", "negativo"): 2, ("garch", "positivo"): 3, ("garch", "negativo"): 4}
CHIAVI_AMMESSE = {"controllo", "commit", "nodo", "sd_hac_max", "origini", "ritardi", "trial", "frequenza_rifiuto",
                  "frequenza_rifiuto_5pct", "esito", "disegno", "repliche", "sigma_v", "sigma_rumore", "effetto_atteso",
                  "mde_atteso", "rapporto", "nota", "sotto_soglia", "kappa_nan", "per_nodo"}


# ------------------------------------------------------------------------------------------------ guardie
def _controlla_chiavi(d):
    if isinstance(d, dict):
        extra = set(d) - CHIAVI_AMMESSE - set(VARIANTI) - {"blocco_21", "blocco_63", "positivo", "negativo"}
        if extra:
            raise AssertionError("chiavi non ammesse in uscita: %s" % sorted(extra))
        for x in d.values():
            _controlla_chiavi(x)


@contextlib.contextmanager
def solo_stima():
    """Consente a `giorni` di leggere oltre il taglio dello sviluppo SOLO come finestra di stima (decisione 1, 27/11).
    E' un flag distinto da HOLDOUT_APERTO, che resta legato al passo 8 della pre-registrazione del 13/11."""
    if FORWARD_INIZIO is None:
        raise PermissionError("solo_stima: FORWARD_INIZIO non fissato (pre-registrazione non approvata)")
    prima = G.SOLO_STIMA
    G.SOLO_STIMA = True
    try:
        yield
    finally:
        G.SOLO_STIMA = prima


def filtra_forward(date, *serie):
    """Tiene solo le origini dal FORWARD_INIZIO in poi; rifiuta se FORWARD_INIZIO e' None."""
    import pandas as pd
    if FORWARD_INIZIO is None:
        raise PermissionError("filtra_forward: FORWARD_INIZIO non fissato")
    tieni = np.asarray(pd.DatetimeIndex(date) >= pd.Timestamp(FORWARD_INIZIO))
    return [np.asarray(s)[tieni] for s in serie], tieni


# ------------------------------------------------------------------------------------------------ previsioni VIX
def vix_ieri(date, vix) -> np.ndarray:
    """VIX di chiusura del giorno di borsa PRECEDENTE (riga t−1 dell'indice dei giorni), NaN se manca o per t = 0."""
    import pandas as pd
    v = pd.Series(vix).reindex(pd.DatetimeIndex(date)).to_numpy(float)
    return np.r_[np.nan, v[:-1]]


def prevedi_vix(vix_prev: np.ndarray, v: np.ndarray, w: int = W, minimo: int = MIN_COPPIE) -> dict:
    """V1[t] = vix_prev[t]² / 252; V2[t] = kappa_t · V1[t], kappa_t sulle coppie (V1[u], v[u+1]) con u in [t−w, t−1]
    (v[u+1] noto all'origine t), solo coppie con entrambi finiti; NaN con meno di `minimo` coppie."""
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
def previsioni_nodi(r, v, vix_prev, passo: int = M.PASSO, modelli_garch=True) -> dict:
    """{nome: previsione per v_{t+1} all'origine t} sulla scala di v."""
    voluti = [BENCHMARK] + (list(VARIANTI["garch"]) if modelli_garch else [])
    out = P.previsioni(r, v, modelli=voluti, passo=passo)
    prev = {m: out["previsioni"][m][:, 0] for m in voluti}
    prev.update({k: x for k, x in prevedi_vix(vix_prev, v).items() if k in ("v1", "v2")})
    return prev


def perdite_nodo(nodo, prev, bersaglio, escluse=None):
    """Origini comuni DENTRO il nodo (varianti + EWMA), bersaglio valido. Restituisce (lb, lm, origini)."""
    nomi = [BENCHMARK] + list(VARIANTI[nodo])
    ok = np.isfinite(bersaglio)
    for m in nomi:
        ok &= np.isfinite(prev[m])
    if escluse is not None:
        ok &= ~escluse
    t = np.flatnonzero(ok)
    lb = P.qlike(prev[BENCHMARK][t], bersaglio[t])
    lm = np.column_stack([P.qlike(prev[m][t], bersaglio[t]) for m in VARIANTI[nodo]])
    return lb, lm, t


def dispersione_max(lb, lm, ritardi: int = RITARDI_NW) -> float:
    """Solo la sd di Newey-West MASSIMA fra le varianti del differenziale benchmark − variante (R8: niente argmax sulla
    media). `sd_newey_west` toglie la media al suo interno e restituisce solo la deviazione."""
    d = np.asarray(lb)[:, None] - np.asarray(lm)
    return float(max(sd_newey_west(d[:, j], ritardi) for j in range(d.shape[1])))


def _commit() -> str:
    return subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True, cwd=QUI).stdout.strip()


def _scrivi(nome: str, esito: dict) -> None:
    _controlla_chiavi(esito)
    (ESITI / nome).write_text(json.dumps(esito, indent=1), encoding="utf-8")
    print(json.dumps(esito, indent=1))


def _differenziali_sviluppo() -> dict:
    """Differenziali di sviluppo per nodo (benchmark − varianti), in memoria: non escono da qui."""
    d = G.carica(STRUMENTO)
    r, v = d["r"].to_numpy(), d["v"].to_numpy()
    b = P.bersagli(v, d["escluso"].to_numpy())[:, 0]
    prev = previsioni_nodi(r, v, vix_ieri(d.index, G.carica_vix()))
    out = {}
    for nodo in VARIANTI:
        lb, lm, t = perdite_nodo(nodo, prev, b)
        out[nodo] = (lb, lm, t)
    return out


def dispersione() -> dict:
    """Passo (c): sd HAC massima per nodo sullo sviluppo SPX500. Conta 2 trial (V1, V2) al primo calcolo; GARCH 0."""
    diff = _differenziali_sviluppo()
    esito = {"controllo": "dispersione_ridisegno", "commit": _commit(), "ritardi": RITARDI_NW,
             "per_nodo": {n: {"sd_hac_max": dispersione_max(lb, lm), "origini": int(len(t))}
                          for n, (lb, lm, t) in diff.items()},
             "trial": {"vix": 2, "garch": 0},
             "nota": "nessuna media ne' segno; serie V1 e V2 contate al primo calcolo (B2)"}
    _scrivi("ridisegno_dispersione.json", esito)
    return esito


# ------------------------------------------------------------------------------------------------ dimensione
def indici_stazionari(n: int, lunghezza: int, blocco: float, rng) -> np.ndarray:
    """Bootstrap stazionario circolare (Politis-Romano): a ogni passo nuova partenza con probabilita' 1/blocco."""
    salti = rng.random(lunghezza) < 1.0 / blocco
    salti[0] = True
    partenze = rng.integers(0, n, size=lunghezza)
    idx = np.empty(lunghezza, int)
    for i in range(lunghezza):
        idx[i] = partenze[i] if salti[i] else (idx[i - 1] + 1) % n
    return idx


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
        compiti = [(d0, quota, blocco, seme, k, cfg) for k in range(cfg["repliche"])]
        if processi > 1:
            with Pool(processi) as pool:
                ris = pool.map(_replica_dimensione, compiti)
        else:
            ris = [_replica_dimensione(c) for c in compiti]
        out["blocco_%d" % blocco] = {"frequenza_rifiuto": float(np.mean([a for a, _ in ris])),
                                     "frequenza_rifiuto_5pct": float(np.mean([b for _, b in ris]))}
    passa = all(x["frequenza_rifiuto"] <= cfg["criterio_volte_quota"] * quota for x in out.values())
    out["esito"] = "PASSA" if passa else "FALLISCE"
    return out


def dimensione(processi: int = 1, repliche: int | None = None) -> dict:
    cfg = dict(DIMENSIONE, repliche=repliche or DIMENSIONE["repliche"])
    diff = _differenziali_sviluppo()
    per_nodo = {}
    for nodo, (lb, lm, _t) in diff.items():
        d = np.asarray(lb)[:, None] - lm
        per_nodo[nodo] = dimensione_nodo(d, QUOTE[nodo], cfg["semi"][nodo], cfg, processi)
    esito = {"controllo": "dimensione_ridisegno", "commit": _commit(), "per_nodo": per_nodo,
             "disegno": {k: (list(v) if isinstance(v, tuple) else v) for k, v in cfg.items() if k != "semi"},
             "nota": "un nodo che FALLISCE esce prima del forward, quota riservata al round 2"}
    _scrivi("ridisegno_dimensione.json", esito)
    return esito


# ------------------------------------------------------------------------------------------------ G9
def _sigma_rumore_spx() -> float:
    return float(json.loads((ESITI / "sviluppo.json").read_text(encoding="utf-8"))["sigma_rumore"][STRUMENTO])


def serie_simulata(rng, n: int):
    r, s2 = C.simula("gjr", n, rng)
    r, s2 = C.riscala_valutazione(r, s2, N_FORWARD)
    return r, s2


def vix_simulato(tipo: str, s2, f_ewma, sigma_v: float, rng) -> np.ndarray:
    """vix_prev[t] tale che V1[t] = vix_prev[t]²/252 = (varianza vera di t+1 nel positivo, EWMA di t nel negativo) ×
    exp(sigma_v·eps − sigma_v²/2). Nel negativo il candidato e' strettamente peggiore: trova guasti, non prova il
    confine del nullo (lo prova la dimensione, R11)."""
    n = len(s2)
    rumore = np.exp(sigma_v * rng.standard_normal(n) - sigma_v ** 2 / 2)
    base = np.r_[s2[1:], np.nan] if tipo == "positivo" else np.asarray(f_ewma, float)
    return np.sqrt(K_ANNO * base * rumore)


def effetto_atteso_vix(sigma_v: float, sigma_rumore: float, n_lungo: int = 40_000, seme: int = 20261205) -> dict:
    """Guadagno di QLIKE atteso di V1 sull'EWMA nel positivo, da una simulazione lunga (per tarare sigma_v e scrivere il
    rapporto effetto/MDE prima del G9)."""
    rng = np.random.default_rng(seme)
    r, s2 = serie_simulata(rng, n_lungo)
    v = C.bersaglio_simulato(s2, sigma_rumore, rng)
    f_ewma = P.previsioni(r, v, modelli=[BENCHMARK], passo=G9["passo_stima"])["previsioni"][BENCHMARK][:, 0]
    vp = vix_simulato("positivo", s2, f_ewma, sigma_v, rng)
    prev = {BENCHMARK: f_ewma, **{k: x for k, x in prevedi_vix(vp, v).items() if k in ("v1", "v2")}}
    b = P.bersagli(v, np.zeros(n_lungo, bool))[:, 0]
    lb, lm, _ = perdite_nodo("vix", prev, b)
    d = lb[:, None] - lm
    guad = float(d.mean(axis=0).max())
    sd = float(max(sd_newey_west(d[:, j], RITARDI_NW) for j in range(d.shape[1])))
    return {"effetto_atteso": guad, "sd": sd}


def effetto_atteso_garch(sigma_rumore: float, n_lungo: int = 20_000, seme: int = 20261207) -> dict:
    """Guadagno atteso della migliore variante GARCH sull'EWMA sotto il processo GJR del positivo (simulazione lunga)."""
    rng = np.random.default_rng(seme)
    r, s2 = serie_simulata(rng, n_lungo)
    v = C.bersaglio_simulato(s2, sigma_rumore, rng)
    voluti = [BENCHMARK] + list(VARIANTI["garch"])
    out = P.previsioni(r, v, modelli=voluti, passo=G9["passo_stima"])["previsioni"]
    prev = {m: out[m][:, 0] for m in voluti}
    b = P.bersagli(v, np.zeros(n_lungo, bool))[:, 0]
    lb, lm, _ = perdite_nodo("garch", prev, b)
    d = lb[:, None] - lm
    return {"effetto_atteso": float(d.mean(axis=0).max()),
            "sd": float(max(sd_newey_west(d[:, j], RITARDI_NW) for j in range(d.shape[1])))}


def tara_sigma_v(sigma_rumore: float, obiettivo: float = EFFETTO_RIFERIMENTO) -> float:
    """sigma_v con guadagno atteso pari all'effetto di riferimento (bisezione su simulazione lunga, solo simulato)."""
    lo, hi = 0.05, 3.0
    for _ in range(14):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if effetto_atteso_vix(mid, sigma_rumore)["effetto_atteso"] > obiettivo else (lo, mid)
    return (lo + hi) / 2


def effetto() -> dict:
    """Passo (d): rapporto effetto/MDE dei positivi, scritto PRIMA del G9. Solo simulazioni (0 trial)."""
    from motore.core.verifiche import mde
    sr = _sigma_rumore_spx()
    sv = tara_sigma_v(sr)
    e = effetto_atteso_vix(sv, sr)
    m = mde(e["sd"], N_FORWARD, alpha=QUOTE["vix"], code=1)
    eg = effetto_atteso_garch(sr)
    mg = mde(eg["sd"], N_FORWARD, alpha=QUOTE["garch"], code=1)
    esito = {"controllo": "effetto_ridisegno", "commit": _commit(), "sigma_rumore": sr, "sigma_v": sv,
             "vix": {"effetto_atteso": e["effetto_atteso"], "mde_atteso": m, "rapporto": e["effetto_atteso"] / m},
             "garch": {"effetto_atteso": eg["effetto_atteso"], "mde_atteso": mg, "rapporto": eg["effetto_atteso"] / mg},
             "nota": "solo simulazioni; processo GJR del 13/11, sigma del rumore dell'SPX500 (sviluppo.json, gia' visto)"}
    _scrivi("ridisegno_effetto.json", esito)
    return esito


def _replica_g9(args):
    from motore.core.verifiche import pvalue_spa, spa_studentizzato
    nodo, tipo, k, sigma_v, sigma_rumore = args
    rng = np.random.default_rng([G9["seme"], CODICI_G9[(nodo, tipo)], k])
    n = G9["n_serie"][nodo]                                 # vix: kappa del negativo aspetta 1.000 giorni di EWMA
    if nodo == "garch":
        r, s2 = C.simula("igarch" if tipo == "negativo" else "gjr", n, rng)
        r, s2 = C.riscala_valutazione(r, s2, N_FORWARD)
    else:
        r, s2 = serie_simulata(rng, n)
    v = C.bersaglio_simulato(s2, sigma_rumore, rng)
    voluti = [BENCHMARK] + (list(VARIANTI["garch"]) if nodo == "garch" else [])
    out = P.previsioni(r, v, modelli=voluti, passo=G9["passo_stima"])["previsioni"]
    prev = {m: out[m][:, 0] for m in voluti}
    if nodo == "vix":
        vp = vix_simulato(tipo, s2, prev[BENCHMARK], sigma_v, rng)
        prev.update({x: y for x, y in prevedi_vix(vp, v).items() if x in ("v1", "v2")})
    b = P.bersagli(v, np.zeros(n, bool))[:, 0]
    fuori = np.ones(n, bool)
    fuori[n - N_FORWARD - 2: n - 2] = False                    # ultime 504 origini valide
    lb, lm, _ = perdite_nodo(nodo, prev, b, escluse=fuori)
    if len(lb) != N_FORWARD:
        raise RuntimeError("G9 %s %s: %d origini invece di %d" % (nodo, tipo, len(lb), N_FORWARD))
    seme_spa = int(np.random.SeedSequence([G9["seme"], k, 7]).generate_state(1)[0])
    p = pvalue_spa(spa_studentizzato(lb, lm, reps=G9["reps_spa"], seed=seme_spa), G9["reps_spa"])["p"]
    return bool(p <= QUOTE[nodo])


def g9(processi: int = 1, repliche: int | None = None) -> dict:
    sr = _sigma_rumore_spx()
    eff = ESITI / "ridisegno_effetto.json"
    if not eff.exists():
        raise RuntimeError("il rapporto effetto/MDE va scritto prima del G9 (`effetto`)")
    sv = json.loads(eff.read_text(encoding="utf-8"))["sigma_v"]
    rep = repliche or G9["repliche"]
    per_nodo = {}
    for nodo in VARIANTI:
        per_nodo[nodo] = {}
        for tipo in ("positivo", "negativo"):
            compiti = [(nodo, tipo, k, sv, sr) for k in range(rep)]
            if processi > 1:
                with Pool(processi) as pool:
                    ris = pool.map(_replica_g9, compiti)
            else:
                ris = [_replica_g9(c) for c in compiti]
            f = float(np.mean(ris))
            soglia_ok = (f >= G9["criterio_positivo"]) if tipo == "positivo" else \
                (f <= G9["criterio_negativo_volte_quota"] * QUOTE[nodo])
            per_nodo[nodo][tipo] = {"frequenza_rifiuto": f, "esito": "PASSA" if soglia_ok else "FALLISCE"}
    esito = {"controllo": "g9_ridisegno", "commit": _commit(), "repliche": rep, "sigma_v": sv, "sigma_rumore": sr,
             "per_nodo": per_nodo, "nota": "un positivo che fallisce fa uscire il nodo prima del forward, quota riservata"}
    _scrivi("ridisegno_g9.json", esito)
    return esito


# ------------------------------------------------------------------------------------------------ verdetto
def verdetto() -> dict:
    """Solo dopo 504 giorni di forward dal FORWARD_INIZIO. SPA studentizzato per nodo (100.000 ripetizioni × 4 semi,
    regola dell'intervallo), procedura grafica sui nodi attivi, MDE ex post, controllo iniettato (R10)."""
    from motore.core.verifiche import mde, procedura_grafica_nodi, pvalue_mc, spa_studentizzato
    import pandas as pd
    oggi = pd.Timestamp.now().normalize()
    with solo_stima():
        d = G.carica(STRUMENTO, fino_a=oggi)
        vix = G.carica_vix(fino_a=oggi)
    r, v = d["r"].to_numpy(), d["v"].to_numpy()
    b = P.bersagli(v, d["escluso"].to_numpy())[:, 0]
    prev = previsioni_nodi(r, v, vix_ieri(d.index, vix))
    (_, ), tieni = filtra_forward(d.index, b)
    escluse = ~tieni
    pv, iv, mde_post, iniettata = {}, {}, {}, {}
    for nodo in VARIANTI:
        lb, lm, t = perdite_nodo(nodo, prev, b, escluse=escluse)
        if len(t) < N_FORWARD:
            raise RuntimeError("forward incompleto per %s: %d origini" % (nodo, len(t)))
        lb, lm = lb[:N_FORWARD], lm[:N_FORWARD]
        b_sup, B = 0, 0
        for s in range(4):
            spa = spa_studentizzato(lb, lm, reps=100_000, seed=20261206 + s)
            b_sup += int(round(float(spa.pvalues["consistent"]) * 100_000))
            B += 100_000
        p = pvalue_mc(b_sup, B)
        pv[nodo], iv[nodo] = {nodo: p["p"]}, {nodo: (p["low"], p["high"])}
        mde_post[nodo] = mde(dispersione_max(lb, lm), N_FORWARD, alpha=QUOTE[nodo], code=1)
        tt = t[:N_FORWARD]
        w = tara_w(prev[BENCHMARK][tt], b[tt], mde_post[nodo])
        fi = prev[BENCHMARK][tt] ** (1 - w) * b[tt] ** w
        spa_i = spa_studentizzato(lb, P.qlike(fi, b[tt])[:, None], reps=10_000, seed=20261210)
        iniettata[nodo] = float(spa_i.pvalues["consistent"])
    proc = procedura_grafica_nodi(pv, dict(QUOTE), intervalli=iv)
    return {"p": pv, "intervalli": iv, "rifiutate": proc["rifiutate"], "mde_ex_post": mde_post,
            "p_iniettata": iniettata, "commit": _commit()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("comando", choices=("dispersione", "dimensione", "effetto", "g9", "verdetto"))
    ap.add_argument("--processi", type=int, default=1)
    ap.add_argument("--repliche", type=int, default=None)
    a = ap.parse_args()
    if a.comando == "dispersione":
        dispersione()
    elif a.comando == "dimensione":
        dimensione(a.processi, a.repliche)
    elif a.comando == "effetto":
        effetto()
    elif a.comando == "g9":
        g9(a.processi, a.repliche)
    else:
        print(json.dumps(verdetto(), indent=1, default=str))


if __name__ == "__main__":
    main()
