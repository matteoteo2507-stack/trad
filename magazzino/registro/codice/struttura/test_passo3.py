"""Test del passo 3 di I3 (candidati, DCC, StepM, G9) su dati sintetici. Nessun dato reale."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

QUI = Path(__file__).resolve().parent
sys.path.insert(0, str(QUI))
sys.path.insert(0, str(QUI.parents[3]))
import candidati as K  # noqa: E402
import difetti as DF  # noqa: E402
import g9  # noqa: E402
import misura as M  # noqa: E402
import previsioni as V  # noqa: E402
import simula_n2 as S  # noqa: E402
import guardie as G  # noqa: E402
import verdetto as VD  # noqa: E402

U15 = ["SPX500", "NAS100", "DOW", "RUSSELL", "DAX", "XAUUSD", "XAGUSD", "WTI", "NATGAS", "EURUSD", "USDJPY",
       "GBPUSD", "AUDUSD", "COPPER", "BTCUSD"]


def _correlazioni(T, N, seme=0):
    rng = np.random.default_rng(seme)
    out = np.empty((T, N, N))
    for t in range(T):
        A = rng.standard_normal((N + 3, N))
        out[t] = M.normalizza(A.T @ A)
    return out


def test_candidati_diagonale_uno_e_definiti_positivi():
    T, N = 30, 15
    E, C = _correlazioni(T, N, 1), _correlazioni(T, N, 2)
    inizi = np.zeros(T, bool)
    inizi[::5] = True
    H, _ = K.candidati(E, C, U15, inizi)
    for nome, X in H.items():
        assert np.allclose(np.einsum("tii->ti", X), 1.0), nome
        assert np.linalg.eigvalsh(X)[:, 0].min() > 1e-10, nome


def test_blocchi_autovalore_minimo_non_scende():
    E = _correlazioni(20, 15, 3)
    Hb = K.blocchi(E, U15)
    assert np.all(np.linalg.eigvalsh(Hb)[:, 0] >= np.linalg.eigvalsh(E)[:, 0] - 1e-12)
    cl = [K.CLASSI[n] for n in U15]
    i, j = cl.index("cambi"), cl.index("cambi") + 1
    assert np.isclose(Hb[0, i, j], Hb[0, i, j + 1])                 # un valore per blocco


def test_k_limiti_e_settimanale():
    T, N = 12, 15
    C = np.broadcast_to(np.eye(N), (T, N, N)).copy()                # nessun autovalore sopra la soglia -> k = 1
    assert np.all(K.k_marchenko_pastur(C) == 1)
    C[:] = 0.99
    C[:, np.arange(N), np.arange(N)] = 1.0
    assert np.all(K.k_marchenko_pastur(C) == 1)                     # un solo fattore forte
    inizi = np.array([True, False, False, False, False, True] + [False] * 6)
    C2 = np.broadcast_to(np.eye(N), (T, N, N)).copy()
    k = K.k_settimanale(C2, inizi)
    assert np.all(k == 1)


def test_pca_pavimento_contato():
    N = 15
    E = np.full((1, N, N), 0.999)
    E[0, np.arange(N), np.arange(N)] = 1.0
    H, scatti = K.pca(E, np.array([N - 1.0]))
    assert scatti == 1 and np.allclose(np.diag(H[0]), 1.0) and np.linalg.eigvalsh(H[0])[0] > 0


def test_inizi_settimana():
    g = pd.DatetimeIndex(["2024-11-08", "2024-11-11", "2024-11-12", "2024-11-18"])
    assert list(K.inizi_settimana(g)) == [True, True, False, True]


def _dcc_simulato(T, N, a, b, seme):
    rng = np.random.default_rng(seme)
    Rb = S.r_bar(U15[:N]) if N == 15 else np.eye(N) * 0.5 + 0.5
    Q = Rb.copy()
    Sig, Sig0 = np.empty((T, N, N)), np.empty((T, N, N))
    for t in range(T):
        R = M.normalizza(Q)
        z = rng.standard_normal((13, N)) @ np.linalg.cholesky(R).T / np.sqrt(13)
        Sig0[t] = z.T @ z
        Sig[t] = Sig0[t]
        Q = (1 - a - b) * Rb + a * Sig[t] + b * Q
    return Sig, Sig0


def test_stima_dcc_ritrova_i_parametri():
    Sig, Sig0 = _dcc_simulato(1500, 4, 0.06, 0.90, 7)
    a, b, ok = K.stima_dcc(Sig, Sig0)
    assert ok and abs(a - 0.06) < 0.03 and abs((a + b) - 0.96) < 0.03


def test_previsione_r_in_avanti():
    T, N = 520, 4
    Sig, Sig0 = _dcc_simulato(T, N, 0.05, 0.9, 8)
    pronto = np.ones(T, bool)
    inizi = np.zeros(T, bool)
    inizi[505] = True
    out, (ristime, fallite) = K.previsioni_dcc(Sig, Sig0, pronto, inizi, np.array([506, 508]))
    assert ristime == 1 and fallite == 0
    for t in (506, 508):
        assert np.allclose(np.diag(out[1][t]), 1) and np.allclose(np.diag(out[5][t]), 1)
    assert np.isnan(out[1][507]).all()
    w = np.arange(506 - 500 + 1 - 1, 506)                            # finestra della ristima del 505
    w = np.arange(505 - 499, 506)
    a, b, _ = K.stima_dcc(Sig[w], Sig0[w])
    Qbar = Sig[w].mean(axis=0)
    Q = Qbar.copy()
    for j in range(w[0], 507):
        Q = (1 - a - b) * Qbar + a * Sig[j] + b * Q
    R1 = M.normalizza(Q)
    assert np.allclose(out[1][506], R1, atol=1e-8)
    Rbar = M.normalizza(Qbar)
    atteso = np.mean([(1 - (a + b) ** (k - 1)) * Rbar + (a + b) ** (k - 1) * R1 for k in range(1, 6)], axis=0)
    assert np.allclose(out[5][506], atteso, atol=1e-8)


def test_stepm_ingresso_equivale_alle_perdite_piene():
    from motore.core.verifiche import _ingresso_studentizzato
    rng = np.random.default_rng(3)
    Le = rng.gamma(2.0, size=300)
    Lm = Le[:, None] + rng.normal(0, 0.5, (300, 3)) - np.array([0.3, 0.0, -0.1])
    a = _ingresso_studentizzato(Le, Lm, 21)
    b = _ingresso_studentizzato(np.zeros(300), Lm - Le[:, None], 21)
    assert np.allclose(a[1], b[1]) and a[2] == b[2]


def test_gjr_scala_varianza_media_vicina_a_uno():
    rng = np.random.default_rng(4)
    X = np.cumsum(rng.standard_normal((4000, 27, 2)) / np.sqrt(26), axis=1)
    X[:, 0] = 0
    Y = g9.gjr_scala(X, [(0.05, 0.08, 0.88), (0.0, 0.0, 0.0)])
    assert abs(np.var(Y[:, -1, 0]) - 1.0) < 0.15
    assert np.allclose(Y[:, :, 1], X[:, :, 1])


def _cal(T, T_blocco):
    giorni = pd.bdate_range("2019-01-02", periods=T)
    blocco = np.zeros(T, bool)
    blocco[-T_blocco:] = True
    return {"giorni": giorni, "anni": np.asarray(giorni.year).astype(str),
            "periodi": np.where(blocco, "blocco", "sviluppo"), "blocco": blocco, "inizi": K.inizi_settimana(giorni)}


@pytest.mark.parametrize("modo", ["n2", "n1"])
def test_replica_negativa_intera(modo):
    U = U15[:5]
    cal = _cal(1250, 200)
    dif = S.nessun_difetto(1250, 5)
    f = np.random.SeedSequence(11).spawn(1)[0]
    r = g9.replica_negativa((f, modo, cal, U, dif, [(0.05, 0.05, 0.9)] * 5, 180))
    assert r["non_valide"] == 0
    if modo == "n2":                                                 # nessun difetto: δ esattamente 0
        assert all(r[("delta", n, h)] == 0.0 for n in K.MODELLI for h in (1, 5))
    out = g9.riassumi_negativo([r, r])
    assert out["esito"] in ("PASSA", "RIFIUTA") and set(out) == g9.CHIAVI_NEG


def test_replica_positiva_intera():
    U = U15[:4]
    cal = _cal(1250, 200)
    dif = S.nessun_difetto(1250, 4)
    f = np.random.SeedSequence(12).spawn(1)[0]
    r = g9.replica_positiva((f, cal, U, dif, (0.05, 0.93, S.r_bar(U)), 200, 180))
    assert r["non_valide"] == 0 and not r["insufficiente"] and r["ristime"] > 0
    out = g9.riassumi_positivo([r])
    assert set(out) == g9.CHIAVI_POS and out["esito"] in ("PASSA", "SOTTO_80")


def test_difetti_per_periodo():
    from test_dati import _conteggi_sintetici
    c = _conteggi_sintetici(["SPX500", "DAX"])
    c["anni"]["blocco"] = {k: dict(v) for k, v in c["anni"]["sviluppo"].items()}
    for n in ("SPX500", "DAX"):
        c["strumenti"][n]["blocco"] = {k: dict(v) for k, v in c["strumenti"][n]["sviluppo"].items()}
    a = sorted(c["anni"]["sviluppo"])[0]
    c["strumenti"]["DAX"]["blocco"][a]["sedute_senza_prezzi"] = 0
    anni = np.array([a] * 4)
    d0 = DF.da_conteggi(c, ["SPX500", "DAX"], anni)
    d1 = DF.da_conteggi(c, ["SPX500", "DAX"], anni, periodi=np.array(["sviluppo", "sviluppo", "blocco", "blocco"]))
    assert np.allclose(d0["p_ora"], d1["p_ora"])
    assert d1["p_giorno"][2, 1] == 0.0 and np.allclose(d1["p_giorno"][:2], d0["p_giorno"][:2])


def test_positivo_guasto_se_troppe_ristime_non_convergenti():
    base = {"insufficiente": False, "non_valide": 0, "scatti": 0, "trova_h1": True, "trova_h5": True,
            "rapporto_h1": 2.0, "rapporto_h5": 2.0}
    ok = g9.riassumi_positivo([{**base, "ristime": 100, "fallite": 5}])
    ko = g9.riassumi_positivo([{**base, "ristime": 100, "fallite": 6}])
    assert ok["esito"] == "PASSA" and ko["esito"] == "GUASTO"


def test_gjr_non_stazionario_si_ferma(monkeypatch):
    class Fit:
        params = {"alpha[1]": 0.1, "gamma[1]": 0.1, "beta[1]": 0.86}
        convergence_flag = 0

    class Modello:
        def __init__(self, *a, **k):
            pass

        def fit(self, **k):
            return Fit()

    import arch
    monkeypatch.setattr(arch, "arch_model", Modello)
    rng = np.random.default_rng(1)
    m = {"rendimento_seduta": rng.standard_normal((300, 1)), "valido_i": np.ones((300, 1), bool)}
    with pytest.raises(G.GuardiaFallita):
        g9.stima_gjr(m)


def test_congelamento_richiesto(monkeypatch):
    f = G.QUI / "congelamento_prova.txt"
    monkeypatch.setattr(G, "CONGELAMENTO", f)
    with pytest.raises(G.GuardiaFallita):                            # manca il file
        G.controlla_congelamento()
    try:
        f.write_text("non-un-hash", encoding="utf-8")
        with pytest.raises(G.GuardiaFallita):
            G.controlla_congelamento()
        f.write_text("0" * 40, encoding="utf-8")
        with pytest.raises(G.GuardiaFallita):                        # file mai committato: nessuna storia
            G.controlla_congelamento()
    finally:
        f.unlink(missing_ok=True)


def test_verdetto_intero_su_dati_sintetici():
    """Il verdetto gira su una misura sintetica (nessun dato reale) e restituisce solo le chiavi ammesse."""
    U = U15[:4]
    T = 1250
    giorni = pd.bdate_range("2023-01-02", periods=T)
    vero = S.rendimenti_veri(T, np.random.default_rng(5), S.r_bar(U), 0.06, 0.93)
    m = M.matrici(vero["X"])
    blocco_da = giorni[-200]
    import dati as Dm
    vecchio = Dm.INIZIO_BLOCCO
    try:
        Dm.INIZIO_BLOCCO = blocco_da
        out = VD.calcola(m, giorni, U, seme=1, reps=200)
    finally:
        Dm.INIZIO_BLOCCO = vecchio
    assert set(out) == VD.CHIAVI - {"commit", "congelamento", "versioni", "sha256"}
    assert out["n_origini"] > 100 and out["esito"] in ("BATTE L'EWMA", "NON DIMOSTRATO")
    assert set(out["colonne"]) == {"%s_h%d" % (n, h) for n in K.MODELLI for h in (1, 5)}


def test_positivo_usa_le_funzioni_del_verdetto():
    import inspect
    src = inspect.getsource(g9.replica_positiva)
    assert "VD.stepm(" in src and "VD.differenziali(" in src and "VD.colonne(" in src
    assert not hasattr(g9, "stepm") and not hasattr(g9, "differenziali")


def _git_finto(storia, genitori):
    def f(*args):
        if args[0] == "log":
            return "\n".join(storia)
        if args[0] == "rev-list":
            return " ".join([storia[0], *genitori]) if storia else ""
        if args[0] == "diff":
            return ""
        raise AssertionError(args)
    return f


def test_ancora_del_congelamento_immutabile(tmp_path, monkeypatch):
    """B1 della diciassettesima: un solo commit per congelamento.txt, con genitore uguale all'hash."""
    c = "a" * 40
    monkeypatch.setattr(G, "CONGELAMENTO", G.QUI / "congelamento_finto.txt")
    (G.QUI / "congelamento_finto.txt").write_text(c, encoding="utf-8")
    try:
        monkeypatch.setattr(G, "_git", _git_finto(["b" * 40, "d" * 40], [c]))        # riscritto: due commit
        with pytest.raises(G.GuardiaFallita):
            G.controlla_congelamento()
        monkeypatch.setattr(G, "_git", _git_finto(["b" * 40], ["e" * 40]))          # genitore diverso dall'hash
        with pytest.raises(G.GuardiaFallita):
            G.controlla_congelamento()
    finally:
        (G.QUI / "congelamento_finto.txt").unlink()


def test_codice_condiviso_coperto(monkeypatch):
    """B2 della diciassettesima: il confronto col congelamento include motore/core/verifiche.py."""
    visti = []
    monkeypatch.setattr(G, "_git", lambda *a: visti.append(a) or "motore/core/verifiche.py")
    with pytest.raises(G.GuardiaFallita):
        G.codice_invariato_da("a" * 40)
    assert "motore/core/verifiche.py" in visti[0]
