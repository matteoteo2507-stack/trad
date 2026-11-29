"""Candidati del round 1 di I3 e benchmark forte DCC (referto, sezioni "Bozza del passo 3" e "Decisioni B1 e B3";
DECISIONS 2026-11-28 (4), (5), (6)). 0 trial: il codice non calcola perdite su dati reali (lo fa solo il verdetto,
dopo il congelamento).

Tutte le previsioni sono matrici di correlazione (diagonale 1) fatte alla chiusura della seduta t, con E_t = EWMA
normalizzata e C_t = costante del §6 (note a t):
- **contrazione**: 0,5·E_t + 0,5·C_t (peso fisso);
- **PCA**: L = V_k Λ_k V_kᵀ dai primi k autovettori di E_t, residuo u_i = max(1 − L_ii; 0,01), H = D^(−1/2)(L +
  diag(u))D^(−1/2); k = autovalori di C_t sopra (1 + √(N/500))², troncato a [1, N − 1], ricalcolato alla prima seduta
  di ogni settimana e fisso fino alla successiva (euristica dichiarata);
- **blocchi**: media degli elementi fuori diagonale di E_t per coppia di classi (e dentro le classi con almeno due
  strumenti), diagonale 1; nessuna regolarizzazione (definita positiva per costruzione: un autovalore <= 1e-10 e' un
  bug, contato come matrice non valida);
- **combinazione**: media delle tre.
Le quattro previsioni valgono per entrambi gli orizzonti (come EWMA e costante).

**DCC(1,1)** su matrici realizzate (§6): Q_{t+1} = (1 − a − b)·Q̄ + a·Σ_t + b·Q_t, Q̄ = media delle Σ della finestra,
R = Q normalizzata; (a, b) per quasi-verosimiglianza gaussiana dei rendimenti a 30 minuti standardizzati (covarianza di
una mezz'ora R_t / 13, ritardo 0: si minimizza Σ_t log|R_t| + tr(R_t⁻¹ Σ0_t), Σ0 la realizzata a ritardo 0) sulle
ultime 500 sedute pronte, ristima alla prima seduta di ogni settimana. Previsione a piu' passi, approssimazione (2) di
Engle-Sheppard (R in avanti): E_t[R_{t+k}] = (1 − (a+b)^(k−1))·R̄ + (a+b)^(k−1)·R_{t+1}, R̄ = Q̄ normalizzata; a h = 5
la media su k = 1..5.
"""
from __future__ import annotations

import numpy as np
from scipy import optimize

import misura as M

CLASSI = {"SPX500": "azioni_usa", "NAS100": "azioni_usa", "DOW": "azioni_usa", "RUSSELL": "azioni_usa",
          "DAX": "azioni_europa", "XAUUSD": "metalli_preziosi", "XAGUSD": "metalli_preziosi",
          "WTI": "energia", "NATGAS": "energia", "EURUSD": "cambi", "USDJPY": "cambi", "GBPUSD": "cambi",
          "AUDUSD": "cambi", "BUND": "obbligazioni", "USTBOND": "obbligazioni", "COPPER": "metalli_industriali",
          "BTCUSD": "crypto"}                                   # mappa del §7, scritta prima dei dati (R6)
PESO_CONTRAZIONE = 0.5
PAVIMENTO_PCA = 0.01
FINESTRA_DCC = 500
MODELLI = ("contrazione", "pca", "blocchi", "combinazione")


def inizi_settimana(giorni) -> np.ndarray:
    """True alla prima seduta di ogni settimana ISO (la prima seduta della serie compresa)."""
    iso = np.array([(d.isocalendar()[0], d.isocalendar()[1]) for d in giorni])
    out = np.ones(len(giorni), bool)
    out[1:] = (iso[1:] != iso[:-1]).any(axis=1)
    return out


def contrazione(E: np.ndarray, C: np.ndarray, peso: float = PESO_CONTRAZIONE) -> np.ndarray:
    return (1.0 - peso) * E + peso * C


def k_marchenko_pastur(C: np.ndarray, finestra: int = 500) -> np.ndarray:
    """Numero di fattori per seduta (pila di C), troncato a [1, N − 1]; NaN dove C non esiste."""
    T, N, _ = C.shape
    ok = np.isfinite(C).all(axis=(1, 2))
    k = np.full(T, np.nan)
    if ok.any():
        soglia = (1.0 + np.sqrt(N / finestra)) ** 2
        e = np.linalg.eigvalsh(C[ok])
        k[ok] = np.clip((e > soglia).sum(axis=1), 1, N - 1)
    return k


def k_settimanale(C: np.ndarray, inizi: np.ndarray) -> np.ndarray:
    """k ricalcolato alla prima seduta di ogni settimana (dove C esiste) e tenuto fino alla successiva."""
    k_giorno = k_marchenko_pastur(C)
    out = np.full(len(C), np.nan)
    corrente = np.nan
    for t in range(len(C)):
        if inizi[t] and np.isfinite(k_giorno[t]):
            corrente = k_giorno[t]
        out[t] = corrente
    return out


def pca(E: np.ndarray, k: np.ndarray, pavimento: float = PAVIMENTO_PCA) -> tuple[np.ndarray, int]:
    """(H, numero di sedute in cui il pavimento del residuo e' scattato)."""
    T, N, _ = E.shape
    H = np.full((T, N, N), np.nan)
    ok = np.isfinite(E).all(axis=(1, 2)) & np.isfinite(k)
    scatti = 0
    for t in np.flatnonzero(ok):
        e, V = np.linalg.eigh(E[t])
        kk = int(k[t])
        Vk, lk = V[:, -kk:], e[-kk:]
        L = (Vk * lk) @ Vk.T
        u = 1.0 - np.diag(L)
        if np.any(u < pavimento):
            scatti += 1
        A = L + np.diag(np.maximum(u, pavimento))
        H[t] = M.normalizza(A)
    return H, scatti


def blocchi(E: np.ndarray, universo) -> np.ndarray:
    cl = [CLASSI[n] for n in universo]
    nomi = sorted(set(cl), key=cl.index)
    gruppi = [np.array([i for i, c in enumerate(cl) if c == g]) for g in nomi]
    T, N, _ = E.shape
    H = np.full_like(E, np.nan)
    ok = np.isfinite(E).all(axis=(1, 2))
    X = E[ok]
    Y = np.empty_like(X)
    for a, ga in enumerate(gruppi):
        for b, gb in enumerate(gruppi):
            blocco = X[:, ga][:, :, gb]
            if a == b:
                if len(ga) == 1:
                    continue
                m = (blocco.sum(axis=(1, 2)) - np.einsum("tii->t", blocco)) / (len(ga) * (len(ga) - 1))
            else:
                m = blocco.mean(axis=(1, 2))
            Y[:, ga[:, None], gb[None, :]] = m[:, None, None]
    idx = np.arange(N)
    Y[:, idx, idx] = 1.0
    H[ok] = Y
    return H


def candidati(E: np.ndarray, C: np.ndarray, universo, inizi: np.ndarray) -> tuple[dict, int]:
    """({modello: H}, scatti del pavimento PCA). H NaN dove E o C mancano."""
    Hc = contrazione(E, C)
    Hp, scatti = pca(E, k_settimanale(C, inizi))
    Hb = blocchi(E, universo)
    Hm = (Hc + Hp + Hb) / 3.0
    return {"contrazione": Hc, "pca": Hp, "blocchi": Hb, "combinazione": Hm}, scatti


# ------------------------------------------------------------------------------------------------ DCC

def _ricorsione(Sigma_w: np.ndarray, Qbar: np.ndarray, a: float, b: float) -> np.ndarray:
    """Q previste per le sedute della finestra: Q[0] = Q̄, Q[j] = (1−a−b)Q̄ + aΣ[j−1] + bQ[j−1]."""
    n = len(Sigma_w)
    Q = np.empty_like(Sigma_w)
    Q[0] = Qbar
    c = (1.0 - a - b) * Qbar
    for j in range(1, n):
        Q[j] = c + a * Sigma_w[j - 1] + b * Q[j - 1]
    return Q


def _da_parametri(x: np.ndarray) -> tuple[float, float]:
    """x reale -> (a, b) con a, b > 0 e a + b < 1 (persistenza e quota di a via logistiche)."""
    p = 1.0 / (1.0 + np.exp(-x[0]))
    q = 1.0 / (1.0 + np.exp(-x[1]))
    return p * q, p * (1.0 - q)


def quasi_verosimiglianza(ab, Sigma_w: np.ndarray, Sigma0_w: np.ndarray) -> float:
    a, b = ab
    Qbar = Sigma_w.mean(axis=0)
    R = M.normalizza(_ricorsione(Sigma_w, Qbar, a, b))[1:]
    segno, logdet = np.linalg.slogdet(R)
    if np.any(segno <= 0):
        return np.inf
    tr = np.einsum("tij,tji->t", np.linalg.inv(R), Sigma0_w[1:])
    return float(np.sum(logdet + tr))


def stima_dcc(Sigma_w: np.ndarray, Sigma0_w: np.ndarray, partenza=(0.05, 0.90)) -> tuple[float, float, bool]:
    """(a, b, convergita) per quasi-verosimiglianza sulla finestra (pile di Σ e Σ0 delle sedute pronte, in ordine).
    `convergita` e' falso se l'ottimizzatore non converge o il minimo non e' finito (riserva 4 della sedicesima)."""
    a0, b0 = partenza
    p0 = a0 + b0
    x0 = np.array([np.log(p0 / (1 - p0)), np.log((a0 / p0) / (1 - a0 / p0))])
    f = lambda x: quasi_verosimiglianza(_da_parametri(x), Sigma_w, Sigma0_w)   # noqa: E731
    r = optimize.minimize(f, x0, method="Nelder-Mead", options={"xatol": 1e-4, "fatol": 1e-3, "maxiter": 400})
    a, b = _da_parametri(r.x)
    return a, b, bool(r.success and np.isfinite(r.fun))


def previsioni_dcc(Sigma: np.ndarray, Sigma0: np.ndarray, pronto: np.ndarray, inizi: np.ndarray,
                   origini: np.ndarray, finestra: int = FINESTRA_DCC) -> dict:
    """({h: H} per h in (1, 5), definite solo alle `origini` (pronte), (ristime, non convergite)). Ristima alla prima seduta pronta di ogni
    settimana che contiene un'origine, sulle ultime `finestra` sedute pronte fino a quella seduta compresa; la Q
    all'origine si ottiene facendo girare la ricorsione con quei parametri dall'inizio della finestra all'origine."""
    T, N, _ = Sigma.shape
    out = {1: np.full((T, N, N), np.nan), 5: np.full((T, N, N), np.nan)}
    ristime, fallite = 0, 0
    pos = np.flatnonzero(pronto)
    rango = np.full(T, -1)
    rango[pos] = np.arange(len(pos))
    sett = np.cumsum(inizi)
    origini = np.asarray(origini)
    for s in np.unique(sett[origini]):
        nella = origini[sett[origini] == s]
        giorni_sett = np.flatnonzero((sett == s) & pronto)
        g0 = giorni_sett[0]
        r0 = rango[g0]
        if r0 + 1 < finestra:
            continue
        w = pos[r0 + 1 - finestra:r0 + 1]
        a, b, ok = stima_dcc(Sigma[w], Sigma0[w])
        ristime += 1
        fallite += int(not ok)
        Qbar = Sigma[w].mean(axis=0)
        Rbar = M.normalizza(Qbar)
        ultimo = rango[nella.max()]
        seq = pos[r0 + 1 - finestra:ultimo + 1]
        Q = _ricorsione(np.concatenate([Sigma[seq], Sigma[seq[-1:]]]), Qbar, a, b)   # Q[j] previsione per seq[j]
        for t in nella:
            j = rango[t] - (r0 + 1 - finestra)
            R1 = M.normalizza(Q[j + 1])                                              # previsione per t+1
            out[1][t] = R1
            p = a + b
            pesi = [p ** (k - 1) for k in range(1, 6)]
            out[5][t] = np.mean([(1 - w_) * Rbar + w_ * R1 for w_ in pesi], axis=0)
    return out, (ristime, fallite)
