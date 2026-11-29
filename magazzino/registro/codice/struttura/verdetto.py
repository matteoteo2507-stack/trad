"""Verdetto del round 1 di I3 sull'holdout 2024-11-11 / 2026-11-10 (referto, sezioni "Decisioni B1 e B3", "Bozza del
passo 3", "Quattordicesima passata"; bloccante B2 della sedicesima). Conta 4 trial (i 4 candidati) al primo calcolo.

Le funzioni di previsione, allineamento, differenziali e StepM stanno **qui** e il controllo positivo del G9
(`g9.py`) le importa: la procedura del positivo e' la stessa del verdetto per costruzione.

Verdetto: StepM studentizzato (`motore.core.verifiche.stepm_studentizzato`) sulle 8 colonne modello × orizzonte
(contrazione, PCA, blocchi, combinazione; h = 1, 5) contro l'EWMA, ingresso `perdite_benchmark = 0`,
`perdite_modelli = d` con d = L(modello) − L(EWMA) (Stein), origini allineate del blocco (valide a h = 5, tutte le
previsioni definite), α 5%, 5.000 bootstrap stazionari, blocco medio 21, seme 20261163. Un modello batte l'EWMA a un
orizzonte se la sua colonna e' nell'insieme superiore; p-value dello SPA studentizzato sulle 8 colonne. Descrittivi (non
decidono): DM-HLN per colonna, costante contro EWMA e contrazione contro costante (R5, Rb2), differenziale per anno con
errore standard HAC e numero di celle guardate (Rb3), Frobenius, MDE (fattori 2,486 e 3,339).

Parte solo con il passo 3 congelato, i tre G9 PASSA committati, e il contatore che segna gia' i 4 trial e la data
d'apertura dell'holdout (scritti in un commit prima della corsa).

python magazzino/registro/codice/struttura/verdetto.py   -> esiti/u15/verdetto.json
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
from scipy import stats

QUI = Path(__file__).resolve().parent
sys.path.insert(0, str(QUI))
sys.path.insert(0, str(QUI.parents[3]))
import candidati as K  # noqa: E402
import dati as D  # noqa: E402
import guardie as G  # noqa: E402
import misura as M  # noqa: E402
import previsioni as V  # noqa: E402

ESITO = "verdetto.json"
SEME_VERDETTO = 20261163
STEPM_REPS = 5000
BLOCCO_MEDIO = 21
ALFA = 0.05
FATTORI = {"0.05": 2.486, "0.00625": 3.339}
G9_RICHIESTI = ("g9_n2.json", "g9_n1.json", "g9_positivo.json")
TRIAL_ROUND_1 = 4
CHIAVI = {"commit", "congelamento", "versioni", "sha256", "universo", "n_origini", "seme", "superiori", "spa",
          "colonne", "costante_contro_ewma", "contrazione_contro_costante", "per_anno", "celle_per_anno", "esito"}


# ------------------------------------------------------------------------------------------------ comuni al G9

def previsioni(m: dict, universo, inizi: np.ndarray) -> tuple[dict, int]:
    E = V.ewma_q(m["Sigma"], m["pronto"])
    C = V.costante(m["correl_grezza"], m["comune"])
    cand, scatti = K.candidati(E, C, universo, inizi)
    return {"ewma": E, "costante": C, **cand}, scatti


def origini_allineate(m: dict, prev: dict, blocco: np.ndarray) -> np.ndarray:
    """Origini del blocco valide a h = 5 (quindi a h = 1) con tutte le previsioni in `prev` definite."""
    _, ok5 = V.bersagli(m["Sigma"], m["pronto"], 5)
    v = ok5 & m["pronto"] & blocco
    for H in prev.values():
        v &= np.isfinite(H).all(axis=(1, 2))
    return np.flatnonzero(v)


def per_orizzonte(prev: dict, modelli) -> dict:
    return {(n, h): prev[n] for n in ("ewma", *modelli) for h in V.ORIZZONTI}


def differenziali(m: dict, prev_h: dict, origini: np.ndarray) -> dict:
    """{(modello, h): d} sulle `origini`, d = L(modello) − L(EWMA); `prev_h[(modello, h)]` le previsioni."""
    out = {}
    for h in V.ORIZZONTI:
        B, _ = V.bersagli(m["Sigma"], m["pronto"], h)
        for (nome, hh), H in prev_h.items():
            if hh == h and nome != "ewma":
                out[(nome, h)] = V.differenziale_stein(H[origini], prev_h[("ewma", h)][origini], B[origini])
    return out


def colonne(d: dict, modelli) -> tuple[np.ndarray, list]:
    nomi = [(n, h) for h in V.ORIZZONTI for n in modelli]
    return np.column_stack([d[c] for c in nomi]), nomi


def stepm(d_mat: np.ndarray, seme: int, reps: int = STEPM_REPS) -> list:
    """Indici delle colonne che battono l'EWMA (perdite_benchmark = 0, perdite_modelli = d: Stein da' solo
    differenziali; equivalente al passaggio delle perdite piene, test)."""
    from motore.core.verifiche import stepm_studentizzato
    return stepm_studentizzato(np.zeros(len(d_mat)), d_mat, size=ALFA, block_size=BLOCCO_MEDIO, reps=reps, seed=seme)


# ------------------------------------------------------------------------------------------------ descrittivi

def dm_hln(d: np.ndarray, h: int) -> float:
    """t di Diebold-Mariano con correzione HLN (negativo = il primo modello perde meno)."""
    n = len(d)
    t = d.mean() / (V.sd_hac(d, V.ritardi_hac(h)) / np.sqrt(n))
    return float(t * np.sqrt((n + 1 - 2 * h + h * (h - 1) / n) / n))


def riga_descrittiva(d: np.ndarray, h: int) -> dict:
    sd = V.sd_hac(d, V.ritardi_hac(h))
    t = dm_hln(d, h)
    return {"media": float(d.mean()), "sd_hac": sd, "t_hln": t, "p_una_coda": float(stats.t.cdf(t, len(d) - 1)),
            "mde": {a: f * sd / np.sqrt(len(d)) for a, f in FATTORI.items()}}


def per_anno(d: dict, giorni_origini, h_di) -> dict:
    anni = np.asarray(giorni_origini.year)
    out = {}
    for col, x in d.items():
        h = h_di(col)
        out["%s_h%d" % col] = {str(a): {"media": float(x[anni == a].mean()), "n": int((anni == a).sum()),
                                        "se_hac": float(V.sd_hac(x[anni == a], V.ritardi_hac(h)) / np.sqrt((anni == a).sum()))}
                               for a in np.unique(anni) if (anni == a).sum() > V.ritardi_hac(h) + 1}
    return out


def frobenius(m: dict, prev_h: dict, origini: np.ndarray) -> dict:
    out = {}
    for h in V.ORIZZONTI:
        B, _ = V.bersagli(m["Sigma"], m["pronto"], h)
        Bc = M.normalizza(B[origini])
        e = np.sum((prev_h[("ewma", h)][origini] - Bc) ** 2, axis=(1, 2))
        for (nome, hh), H in prev_h.items():
            if hh == h and nome != "ewma":
                out["%s_h%d" % (nome, h)] = float(np.mean(np.sum((H[origini] - Bc) ** 2, axis=(1, 2)) - e))
    return out


# ------------------------------------------------------------------------------------------------ dati reali

def pause_per_periodo(conteggi: dict, nome: str, giorni) -> np.ndarray:
    pausa = np.zeros((len(giorni), D.N_BARRE), bool)
    for t, g in enumerate(giorni):
        p = "blocco" if g >= D.INIZIO_BLOCCO else "sviluppo"
        pausa[t, conteggi["strumenti"][nome][p][str(g.year)]["orari_pausa"]] = True
    return pausa


def misura_intera(conteggi: dict, universo) -> tuple[dict, object]:
    giorni, _ = D.sedute(conteggi["inizio_comune"], D.FINE)
    P = np.full((len(giorni), D.N_PREZZI, len(universo)), np.nan)
    it = np.zeros((len(giorni), D.N_PREZZI - 1, len(universo)), bool)
    for i, n in enumerate(universo):
        b = D.a_new_york(D.leggi_barre(n))
        Pi, pres = D.griglia(b, giorni)
        P[:, :, i] = Pi
        it[:, :, i] = D.interrotti(pres, pause_per_periodo(conteggi, n, giorni), giorni)
    return M.matrici(P, interrotti=it), giorni


def calcola(m: dict, giorni, universo, seme: int = SEME_VERDETTO, reps: int = STEPM_REPS) -> dict:
    blocco = np.asarray(giorni >= D.INIZIO_BLOCCO)
    prev, _ = previsioni(m, universo, K.inizi_settimana(giorni))
    base = {k: prev[k] for k in ("ewma", "costante", *K.MODELLI)}
    o = origini_allineate(m, base, blocco)
    if len(o) < 50:
        raise G.GuardiaFallita("meno di 50 origini allineate nell'holdout")
    prev_h = per_orizzonte(prev, ("costante", *K.MODELLI))
    d = differenziali(m, prev_h, o)
    mat, nomi = colonne(d, K.MODELLI)
    sup = stepm(mat, seme, reps)
    from motore.core.verifiche import pvalue_spa, spa_studentizzato
    spa = spa_studentizzato(np.zeros(len(mat)), mat, block_size=BLOCCO_MEDIO, reps=reps, seed=seme)
    cand = {c: d[c] for c in nomi}
    return {
        "universo": list(universo), "n_origini": int(len(o)), "seme": seme,
        "superiori": ["%s_h%d" % nomi[i] for i in sup],
        "spa": {k: float(v) for k, v in pvalue_spa(spa, reps).items()},
        "colonne": {"%s_h%d" % c: {**riga_descrittiva(cand[c], c[1]),
                                   "frobenius": frobenius(m, prev_h, o)["%s_h%d" % c]} for c in nomi},
        "costante_contro_ewma": {"h%d" % h: riga_descrittiva(d[("costante", h)], h) for h in V.ORIZZONTI},
        "contrazione_contro_costante": {"h%d" % h: riga_descrittiva(d[("contrazione", h)] - d[("costante", h)], h)
                                        for h in V.ORIZZONTI},
        "per_anno": per_anno(cand, giorni[o], lambda c: c[1]),
        "celle_per_anno": int(len(np.unique(np.asarray(giorni[o].year))) * len(nomi)),
        "esito": "BATTE L'EWMA" if sup else "NON DIMOSTRATO",
    }


def controlla_contatore_aperto() -> None:
    led = json.loads((G.ROOT / "decisioni/trial_ledger.json").read_text(encoding="utf-8"))
    f = next((x for x in led["famiglie"] if x["id"] == "struttura"), None)
    if f is None or f.get("trial_cumulati") != TRIAL_ROUND_1 or not f.get("holdout_aperto"):
        raise G.GuardiaFallita("contatore: struttura deve segnare %d trial e la data d'apertura prima del verdetto"
                               % TRIAL_ROUND_1)


def main() -> None:
    g = G.verifica()
    cong = G.controlla_congelamento()
    G.richiedi("controllo_struttura.json", *G9_RICHIESTI)
    for e in G9_RICHIESTI:
        if G.leggi_esito(e)["esito"] != "PASSA":
            raise G.GuardiaFallita("%s non e' PASSA: il verdetto non parte" % e)
    G.storia_pulita("controllo_struttura.json", *G9_RICHIESTI)
    controlla_contatore_aperto()
    if (G.ESITI / ESITO).exists():
        raise G.GuardiaFallita("verdetto gia' scritto: l'holdout si apre una volta")
    conteggi = G.leggi_esito("controllo_struttura.json")
    universo = tuple(conteggi["universo"])
    m, giorni = misura_intera(conteggi, universo)
    out = {"commit": g["commit"], "congelamento": cong, "versioni": g["versioni"], "sha256": g["sha256"],
           **calcola(m, giorni, universo)}
    G.controlla_chiavi(out, CHIAVI)
    dest = G.scrivi_esito(ESITO, out)
    print("scritto", dest.name, "|", out["esito"])


if __name__ == "__main__":
    G.protetto(main)
