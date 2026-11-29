"""Controllo della pipeline del passo 3 di I3 (G9): ripetizione di N2 sui candidati, N1 e controllo positivo DCC
(referto, sezioni "Bozza del passo 3", "Decisioni B1 e B3" e "Quattordicesima passata"). 0 trial.

Tutte e tre le simulazioni usano l'universo di 15 dell'edizione u15, le **date XNYS reali** dall'inizio comune alla fine
del blocco (chiusure anticipate escluse), e decidono sulle **origini allineate del blocco** (valide a h = 5, quindi
anche a h = 1, con tutte le previsioni definite). Ordine obbligato, ognuna committata prima della successiva:

- `n2`: processo di N2 (a = 0,06, b = 0,93, R̄ a blocchi), difetti dal generatore c1 con le celle dello **sviluppo**
  per le sedute di sviluppo e del **blocco** per quelle del blocco; gemello sincrono. Per ogni colonna (4 candidati × 2
  orizzonti) δ = (media d con difetti − media d sincrono) / (sd HAC del sincrono / √n), d = L(candidato) − L(EWMA),
  n = origini h5 del blocco dei conteggi u15. **RIFIUTA** se la mediana di δ (repliche senza campione = −∞) e' sotto
  −0,5 in una colonna; la guardia DM sul gemello sincrono e' solo descrittiva (i candidati vincono per merito).
- `n1`: stesso processo con marginali **GJR(1,1,1)** per strumento (α, γ, β stimati sui rendimenti di seduta dello
  sviluppo reale, mai riportati; varianza incondizionata 1) e quotazioni sincrone; gemello a volatilita' costante;
  stessa regola di δ.
- `positivo`: correlazione vera DCC(1,1) con (a, b, Q̄) stimati sulle ultime 500 sedute pronte dello sviluppo reale
  (mai riportati), volatilita' costante, difetti del blocco; in ogni replica il DCC si ristima (finestra 500, ristima
  settimanale) e lo **StepM studentizzato** a 8 colonne (contrazione, PCA, blocchi, DCC × h1, h5; 5.000 bootstrap,
  blocco 21, α 5%) contro l'EWMA decide; "trova" = una colonna DCC nell'insieme superiore. Soglia 80%. Si riporta anche
  la mediana del rapporto effetto/MDE (media di L(EWMA) − L(DCC) diviso 3,339 × sd HAC / √n).

Escono solo quantili di δ, conteggi, quote e rapporti: nessuna perdita, media o parametro stimato.

python magazzino/registro/codice/struttura/g9.py n2|n1|positivo   -> esiti/u15/g9_<modo>.json
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

import numpy as np

QUI = Path(__file__).resolve().parent
sys.path.insert(0, str(QUI))
sys.path.insert(0, str(QUI.parents[3]))
import candidati as K  # noqa: E402
import dati as D  # noqa: E402
import difetti as DF  # noqa: E402
import guardie as G  # noqa: E402
import misura as M  # noqa: E402
import potenza as PO  # noqa: E402
import previsioni as V  # noqa: E402
import simula_n2 as S  # noqa: E402

MODI = ("n2", "n1", "positivo")
SEMI_G9 = {"n2": 20261160, "n1": 20261161, "positivo": 20261162}
REPLICHE = 500
STEPM_REPS = 5000
BLOCCO_MEDIO = 21
ALFA = 0.05
SOGLIA_POSITIVO = 0.80
FATTORE_PRUDENTE = 3.339
CORREZIONI = (1,)
CHIAVI = {"commit", "versioni", "modo", "seme", "repliche", "universo", "sedute", "n_holdout", "risultato", "esito"}
CHIAVI_NEG = {"repliche", "non_valide", "scatti_pavimento_pca", "colonne", "orizzonti_decaduti", "esito"}
CHIAVI_COL = {"delta", "campione_insufficiente", "guardia_sincrono", "mediana_decisione"}
CHIAVI_POS = {"repliche", "non_valide", "scatti_pavimento_pca", "campione_insufficiente", "quota_trova",
              "quota_trova_h1", "quota_trova_h5", "rapporto_effetto_mde_h1", "rapporto_effetto_mde_h5", "esito"}


def nome_esito(modo: str) -> str:
    return "g9_%s.json" % modo


# ------------------------------------------------------------------------------------------------ calendario

def calendario(conteggi: dict) -> dict:
    giorni, _ = D.sedute(conteggi["inizio_comune"], D.FINE)
    blocco = np.asarray(giorni >= D.INIZIO_BLOCCO)
    return {"giorni": giorni, "anni": np.asarray(giorni.year).astype(str),
            "periodi": np.where(blocco, "blocco", "sviluppo"), "blocco": blocco, "inizi": K.inizi_settimana(giorni)}


# ------------------------------------------------------------------------------------------------ previsioni

def origini_allineate(m: dict, prev: dict, blocco: np.ndarray) -> np.ndarray:
    """Origini del blocco valide a h = 5 (quindi a h = 1) con tutte le previsioni in `prev` definite."""
    _, ok5 = V.bersagli(m["Sigma"], m["pronto"], 5)
    v = ok5 & m["pronto"] & blocco
    for H in prev.values():
        v &= np.isfinite(H).all(axis=(1, 2))
    return np.flatnonzero(v)


def previsioni(m: dict, universo, inizi: np.ndarray) -> tuple[dict, int]:
    E = V.ewma_q(m["Sigma"], m["pronto"])
    C = V.costante(m["correl_grezza"], m["comune"])
    cand, scatti = K.candidati(E, C, universo, inizi)
    return {"ewma": E, "costante": C, **cand}, scatti


def differenziali(m: dict, prev_h: dict, origini: np.ndarray) -> dict:
    """{(modello, h): d} sulle `origini`, d = L(modello) − L(EWMA); `prev_h[(modello, h)]` le previsioni."""
    out = {}
    for h in V.ORIZZONTI:
        B, _ = V.bersagli(m["Sigma"], m["pronto"], h)
        for (nome, hh), H in prev_h.items():
            if hh == h and nome != "ewma":
                out[(nome, h)] = V.differenziale_stein(H[origini], prev_h[("ewma", h)][origini], B[origini])
    return out


def non_valide(m: dict, prev: dict, eig_q: np.ndarray | None = None) -> int:
    return S.matrici_non_valide(m, prev, np.ones(1) if eig_q is None else eig_q)


def _per_orizzonte(prev: dict, modelli) -> dict:
    return {(n, h): prev[n] for n in ("ewma", *modelli) for h in V.ORIZZONTI}


# ------------------------------------------------------------------------------------------------ negativi

def delta_colonna(od, d_d, os_, d_s, h: int, n: int) -> float:
    comuni, i_d, i_s = np.intersect1d(od, os_, return_indices=True)
    if len(comuni) < S.MIN_ORIGINI:
        return float("nan")
    x_d, x_s = d_d[i_d], d_s[i_s]
    return float((x_d.mean() - x_s.mean()) / (V.sd_hac(x_s, V.ritardi_hac(h)) / np.sqrt(n)))


def gjr_scala(X: np.ndarray, parametri: list) -> np.ndarray:
    """Prezzi con marginali GJR: il rendimento di seduta vero x_t (varianza 1) diventa ε_t = σ_t x_t, con
    σ²_t = ω + (α + γ·1[ε_{t−1} < 0]) ε²_{t−1} + β σ²_{t−1}, ω = 1 − α − γ/2 − β (varianza incondizionata 1)."""
    T, _, N = X.shape
    Y = np.empty_like(X)
    for i, (al, ga, be) in enumerate(parametri):
        om = 1.0 - al - ga / 2.0 - be
        s2, eps = 1.0, 0.0
        for t in range(T):
            if t:
                s2 = om + (al + ga * (eps < 0)) * eps * eps + be * s2
            sig = np.sqrt(s2)
            Y[t, :, i] = X[t, :, i] * sig
            eps = X[t, -1, i] * sig
    return Y


def replica_negativa(args) -> dict:
    figlio, modo, cal, universo, difetti, gjr, n_hold = args
    s_veri, s_dif = figlio.spawn(2)
    vero = S.rendimenti_veri(len(cal["giorni"]), np.random.default_rng(s_veri), S.r_bar(list(universo)))
    X = vero["X"]
    if modo == "n2":
        rng_d = np.random.default_rng(s_dif)
        Y = S.applica_difetti(X, rng_d, difetti)
        it = S.estrai_interrotti(rng_d, difetti)
    else:
        Y, it = gjr_scala(X, gjr), None
    gemelli = {}
    nv, scatti = 0, 0
    for nome, P, interr in (("sincrono", X, None), ("altro", Y, it)):
        m = M.matrici(P, interrotti=interr)
        prev, sc = previsioni(m, universo, cal["inizi"])
        o = origini_allineate(m, prev, cal["blocco"])
        gemelli[nome] = (o, differenziali(m, _per_orizzonte(prev, K.MODELLI), o))
        nv += non_valide(m, prev, vero["eig_min"])
        scatti += sc
    out = {"non_valide": nv, "scatti": scatti}
    (os_, ds), (od, dd) = gemelli["sincrono"], gemelli["altro"]
    for col in ds:
        h = col[1]
        out[("delta",) + col] = delta_colonna(od, dd[col], os_, ds[col], h, n_hold)
        out[("guardia",) + col] = S.dm_rifiuta(ds[col], h) if len(os_) >= S.MIN_ORIGINI else False
    return out


def riassumi_negativo(righe: list) -> dict:
    n = len(righe)
    out = {"repliche": n, "non_valide": int(sum(r["non_valide"] for r in righe)),
           "scatti_pavimento_pca": int(sum(r["scatti"] for r in righe)), "colonne": {}}
    decaduti = set()
    mediane = []
    for nome in K.MODELLI:
        for h in V.ORIZZONTI:
            x = np.array([r[("delta", nome, h)] for r in righe], float)
            fin = x[np.isfinite(x)]
            insuff = int(np.sum(~np.isfinite(x)))
            if insuff * 2 > n:
                decaduti.add(h)
            med = float(np.median(np.where(np.isfinite(x), x, -np.inf)))
            col = {"delta": [round(float(q), 3) for q in np.quantile(fin, S.QUANTILI)] if len(fin) else None,
                   "campione_insufficiente": insuff,
                   "guardia_sincrono": int(sum(r[("guardia", nome, h)] for r in righe)),
                   "mediana_decisione": round(med, 3) if np.isfinite(med) else None}
            G.controlla_chiavi(col, CHIAVI_COL, " (colonna)")
            out["colonne"]["%s_h%d" % (nome, h)] = col
            mediane.append((h, med))
    out["orizzonti_decaduti"] = sorted(decaduti)
    rimasti = [m for h, m in mediane if h not in decaduti]
    if out["non_valide"] > 0 or not rimasti:
        out["esito"] = "GUASTO"
    elif min(rimasti) < -S.TAU:
        out["esito"] = "RIFIUTA"
    else:
        out["esito"] = "PASSA"
    return out


# ------------------------------------------------------------------------------------------------ positivo

def colonne_stepm(d: dict, modelli) -> tuple[np.ndarray, list]:
    nomi = [(n, h) for h in V.ORIZZONTI for n in modelli]
    return np.column_stack([d[c] for c in nomi]), nomi


def stepm(d_mat: np.ndarray, seme: int, reps: int = STEPM_REPS) -> list:
    """Indici delle colonne che battono l'EWMA: perdite_benchmark = 0, perdite_modelli = d (Stein da' solo
    differenziali; equivalente al passaggio delle perdite piene, test)."""
    from motore.core.verifiche import stepm_studentizzato
    return stepm_studentizzato(np.zeros(len(d_mat)), d_mat, size=ALFA, block_size=BLOCCO_MEDIO, reps=reps, seed=seme)


def replica_positiva(args) -> dict:
    figlio, cal, universo, difetti, dcc_vero, reps = args
    s_veri, s_dif, s_boot = figlio.spawn(3)
    a, b, Rb = dcc_vero
    vero = S.rendimenti_veri(len(cal["giorni"]), np.random.default_rng(s_veri), Rb, a, b)
    rng_d = np.random.default_rng(s_dif)
    Y = S.applica_difetti(vero["X"], rng_d, difetti)
    it = S.estrai_interrotti(rng_d, difetti)
    m = M.matrici(Y, interrotti=it)
    prev, scatti = previsioni(m, universo, cal["inizi"])
    modelli = ("contrazione", "pca", "blocchi")
    base = {k: prev[k] for k in ("ewma", "costante", *modelli)}
    o = origini_allineate(m, base, cal["blocco"])
    out = {"non_valide": non_valide(m, base, vero["eig_min"]), "scatti": scatti, "insufficiente": len(o) < S.MIN_ORIGINI}
    if out["insufficiente"]:
        return out
    dcc = K.previsioni_dcc(m["Sigma"], m["Sigma0"], m["pronto"], cal["inizi"], o)
    o = o[np.isfinite(dcc[5][o]).all(axis=(1, 2))]
    out["non_valide"] += non_valide(m, {"dcc1": dcc[1][o], "dcc5": dcc[5][o]}) if len(o) else 0
    if len(o) < S.MIN_ORIGINI:
        out["insufficiente"] = True
        return out
    prev_h = {(n, h): prev[n] for n in ("ewma", *modelli) for h in V.ORIZZONTI}
    prev_h[("dcc", 1)], prev_h[("dcc", 5)] = dcc[1], dcc[5]
    d = differenziali(m, prev_h, o)
    mat, nomi = colonne_stepm(d, (*modelli, "dcc"))
    sup = stepm(mat, int(s_boot.generate_state(1)[0]), reps)
    trovati = {nomi[i] for i in sup}
    out["trova_h1"], out["trova_h5"] = ("dcc", 1) in trovati, ("dcc", 5) in trovati
    for h in V.ORIZZONTI:
        x = d[("dcc", h)]
        out["rapporto_h%d" % h] = float(-x.mean() / (FATTORE_PRUDENTE * V.sd_hac(x, V.ritardi_hac(h)) / np.sqrt(len(x))))
    return out


def riassumi_positivo(righe: list) -> dict:
    n = len(righe)
    ok = [r for r in righe if not r["insufficiente"]]
    t1 = np.array([r["trova_h1"] for r in ok], bool)
    t5 = np.array([r["trova_h5"] for r in ok], bool)
    out = {"repliche": n, "non_valide": int(sum(r["non_valide"] for r in righe)),
           "scatti_pavimento_pca": int(sum(r["scatti"] for r in righe)),
           "campione_insufficiente": n - len(ok),
           "quota_trova": round(float(np.sum(t1 | t5)) / n, 4),            # una replica senza campione non trova
           "quota_trova_h1": round(float(t1.sum()) / n, 4), "quota_trova_h5": round(float(t5.sum()) / n, 4),
           "rapporto_effetto_mde_h1": round(float(np.median([r["rapporto_h1"] for r in ok])), 3) if ok else None,
           "rapporto_effetto_mde_h5": round(float(np.median([r["rapporto_h5"] for r in ok])), 3) if ok else None}
    if out["non_valide"] > 0:
        out["esito"] = "GUASTO"
    elif out["quota_trova"] >= SOGLIA_POSITIVO:
        out["esito"] = "PASSA"
    else:
        out["esito"] = "SOTTO_80"
    return out


# ------------------------------------------------------------------------------------------------ stime sui dati veri

def misura_sviluppo(conteggi: dict, universo) -> dict:
    """Misura sui prezzi reali dello sviluppo (data limite alla lettura, come la potenza). Solo in memoria."""
    giorni, _ = D.sedute(conteggi["inizio_comune"], conteggi["fine_sviluppo"])
    PO.controlla_data(giorni)
    P = np.full((len(giorni), D.N_PREZZI, len(universo)), np.nan)
    it = np.zeros((len(giorni), D.N_PREZZI - 1, len(universo)), bool)
    for i, n in enumerate(universo):
        b = D.a_new_york(D.leggi_barre(n, fino_a=D.TAGLIO_SVILUPPO_UTC))
        Pi, pres = D.griglia(b, giorni)
        P[:, :, i] = Pi
        it[:, :, i] = D.interrotti(pres, PO.pause_dai_conteggi(conteggi, n, giorni), giorni)
    m = M.matrici(P, interrotti=it)
    r, oss = M.rendimenti(P, M.PASSO_MISURA, it)
    m["rendimento_seduta"] = np.where(oss, r, 0.0).sum(axis=1)
    return m


def stima_gjr(m: dict) -> list:
    """(α, γ, β) per strumento sui rendimenti di seduta validi dello sviluppo (media zero, gaussiana). Non riportati."""
    from arch import arch_model
    out = []
    for i in range(m["rendimento_seduta"].shape[1]):
        x = m["rendimento_seduta"][m["valido_i"][:, i], i]
        res = arch_model(100 * x / x.std(), mean="Zero", vol="GARCH", p=1, o=1, q=1, dist="normal").fit(disp="off")
        p = res.params
        out.append((float(p["alpha[1]"]), float(p["gamma[1]"]), float(p["beta[1]"])))
    return out


def stima_dcc_sviluppo(m: dict) -> tuple:
    """(a, b, R̄) del DCC sulle ultime 500 sedute pronte dello sviluppo reale. Non riportati."""
    w = np.flatnonzero(m["pronto"])[-K.FINESTRA_DCC:]
    a, b = K.stima_dcc(m["Sigma"][w], m["Sigma0"][w])
    return a, b, M.normalizza(m["Sigma"][w].mean(axis=0))


# ------------------------------------------------------------------------------------------------ corsa

def _mappa(funzione, compiti, processi: int):
    if processi > 1:
        from concurrent.futures import ProcessPoolExecutor
        with ProcessPoolExecutor(processi) as ex:
            return list(ex.map(funzione, compiti, chunksize=2))
    return [funzione(c) for c in compiti]


def esegui(modo: str, conteggi: dict, repliche: int = REPLICHE, processi: int = 1, stime=None,
           reps_stepm: int = STEPM_REPS, seme: int | None = None) -> dict:
    universo = tuple(conteggi["universo"])
    cal = calendario(conteggi)
    n_hold = int(conteggi["origini_blocco"]["h5"])
    seme = SEMI_G9[modo] if seme is None else seme
    figli = np.random.SeedSequence(seme).spawn(repliche)
    difetti = None
    if modo in ("n2", "positivo"):
        difetti = DF.da_conteggi(conteggi, universo, cal["anni"], CORREZIONI, periodi=cal["periodi"])
    if modo == "positivo":
        dcc = stime if stime is not None else stima_dcc_sviluppo(misura_sviluppo(conteggi, universo))
        r = riassumi_positivo(_mappa(replica_positiva,
                                     [(f, cal, universo, difetti, dcc, reps_stepm) for f in figli], processi))
        G.controlla_chiavi(r, CHIAVI_POS, " (positivo)")
    else:
        gjr = None
        if modo == "n1":
            gjr = stime if stime is not None else stima_gjr(misura_sviluppo(conteggi, universo))
        r = riassumi_negativo(_mappa(replica_negativa,
                                     [(f, modo, cal, universo, difetti, gjr, n_hold) for f in figli], processi))
        G.controlla_chiavi(r, CHIAVI_NEG, " (negativo)")
    return {"modo": modo, "seme": seme, "repliche": repliche, "universo": list(universo),
            "sedute": int(len(cal["giorni"])), "n_holdout": n_hold, "risultato": r, "esito": r["esito"]}


def main() -> None:
    if len(sys.argv) != 2 or sys.argv[1] not in MODI:
        raise G.GuardiaFallita("uso: g9.py n2|n1|positivo")
    modo = sys.argv[1]
    g = G.verifica()
    G.richiedi("controllo_struttura.json", "n2_c1.json", "potenza.json")
    if G.leggi_esito("n2_c1.json")["esito"] != "PASSA":
        raise G.GuardiaFallita("N2 dell'edizione non e' PASSA")
    precedenti = list(MODI[:MODI.index(modo)])
    for p in precedenti:
        G.richiedi(nome_esito(p))
        if G.leggi_esito(nome_esito(p))["esito"] != "PASSA":
            raise G.GuardiaFallita("%s non e' PASSA: %s non parte" % (nome_esito(p), modo))
    if (G.ESITI / nome_esito(modo)).exists():
        raise G.GuardiaFallita("%s esiste gia'" % nome_esito(modo))
    G.storia_pulita("controllo_struttura.json", "n2_c1.json", "potenza.json", *map(nome_esito, precedenti))
    if precedenti:
        G.codice_invariato_da(G.leggi_esito(nome_esito(precedenti[0]))["commit"])
    conteggi = G.leggi_esito("controllo_struttura.json")
    out = {"commit": g["commit"], "versioni": g["versioni"], **esegui(modo, conteggi, processi=os.cpu_count())}
    G.controlla_chiavi(out, CHIAVI)
    dest = G.scrivi_esito(nome_esito(modo), out)
    print("scritto", dest.name, "|", out["esito"])


if __name__ == "__main__":
    G.protetto(main)
