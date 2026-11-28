"""Test sintetici del ridisegno (round 1). Nessun dato reale. Uso: python -m pytest magazzino/registro/codice/volatilita/test_ridisegno.py"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

QUI = Path(__file__).resolve().parent
sys.path[:0] = [str(QUI)]

import giorni as G  # noqa: E402
import ridisegno as R  # noqa: E402


def _serie(n=1300, seme=1):
    rng = np.random.default_rng(seme)
    vix = 15 + 5 * rng.random(n)
    v = (vix / np.sqrt(252)) ** 2 * np.exp(0.5 * rng.standard_normal(n) - 0.125)
    return vix, v


def test_vix_ieri_usa_il_giorno_precedente():
    date = pd.bdate_range("2020-01-01", periods=5)
    vix = pd.Series([10.0, 20.0, 30.0, 40.0, 50.0], index=date)
    out = R.vix_ieri(date, vix)
    assert np.isnan(out[0]) and list(out[1:]) == [10.0, 20.0, 30.0, 40.0]
    vix2 = vix.copy()
    vix2.iloc[3] = 999.0                                    # cambiare il VIX di t non cambia la previsione di t
    assert R.vix_ieri(date, vix2)[3] == out[3]


def test_vix_ieri_mancante_e_nan():
    date = pd.bdate_range("2020-01-01", periods=4)
    vix = pd.Series([10.0, 20.0, 40.0], index=date[[0, 1, 3]])
    assert np.isnan(R.vix_ieri(date, vix)[3])               # il giorno prima (riga 2) non ha VIX


def test_v1_scala():
    out = R.prevedi_vix(np.array([20.0] * 3), np.ones(3), w=2, minimo=1)
    assert out["v1"][0] == pytest.approx(400 / 252)


def test_kappa_solo_passato():
    vix, v = _serie()
    a = R.prevedi_vix(vix, v)
    t = 1200
    v2 = v.copy()
    v2[t + 1:] *= 50                                        # il futuro non entra in kappa_t
    b = R.prevedi_vix(vix, v2)
    assert a["kappa"][t] == b["kappa"][t]
    v3 = v.copy()
    v3[t] *= 50                                             # v[t] e' noto all'origine t: entra (coppia u = t−1)
    assert R.prevedi_vix(vix, v3)["kappa"][t] != a["kappa"][t]


def test_kappa_minimo_coppie():
    vix, v = _serie()
    vix = vix.copy()
    vix[100:250] = np.nan                                   # 150 coppie mancanti: 850 < 900
    out = R.prevedi_vix(vix, v)
    assert np.isnan(out["kappa"][1000]) and np.isfinite(out["kappa"][1260])


def test_kappa_formula():
    vix, v = _serie()
    out = R.prevedi_vix(vix, v)
    t = 1100
    u = np.arange(t - R.W, t)
    v1 = vix ** 2 / 252
    assert out["kappa"][t] == pytest.approx(v[u + 1].sum() / v1[u].sum())


def test_dispersione_restituisce_solo_un_numero():
    rng = np.random.default_rng(3)
    lb = rng.random(500)
    lm = rng.random((500, 2))
    x = R.dispersione_max(lb, lm)
    assert isinstance(x, float) and x > 0
    lm2 = lm + 10.0                                         # spostare la media non cambia la dispersione
    assert R.dispersione_max(lb, lm2) == pytest.approx(x)


def test_indici_stazionari_blocco_medio():
    rng = np.random.default_rng(4)
    idx = R.indici_stazionari(1000, 200_000, 21, rng)
    salti = np.mean(np.diff(idx) % 1000 != 1)
    assert 1 / salti == pytest.approx(21, rel=0.05)


def test_forward_prima_del_minimo_rifiutato(monkeypatch):
    """B3: una data d'inizio dentro il blocco sigillato non alza il flag e non filtra."""
    monkeypatch.setattr(R, "FORWARD_INIZIO", "2024-11-11")
    with pytest.raises(PermissionError):
        with R.solo_stima():
            pass
    with pytest.raises(PermissionError):
        R.filtra_forward(pd.bdate_range("2024-11-11", periods=3), np.ones(3))
    assert G.SOLO_STIMA is False


def test_scrivi_una_volta_e_non_scrive_le_prove(tmp_path, monkeypatch):
    monkeypatch.setattr(R, "ESITI", tmp_path)
    R._scrivi("x.json", {"controllo": "c"}, ufficiale=False)
    assert not (tmp_path / "x.json").exists()
    R._scrivi("x.json", {"controllo": "c"}, ufficiale=True)
    with pytest.raises(FileExistsError):
        R._scrivi("x.json", {"controllo": "c"}, ufficiale=True)


def test_sviluppo_col_vix_richiede_i_trial_contati(tmp_path, monkeypatch):
    import json
    led = {"famiglie": [{"id": "volatilita", "sottofamiglie": [{"id": "vix", "trial_cumulati": 0}]}]}
    f = tmp_path / "l.json"
    f.write_text(json.dumps(led), encoding="utf-8")
    monkeypatch.setattr(R, "LEDGER", f)
    with pytest.raises(PermissionError):
        R._sviluppo(con_vix=True)


def test_nodi_attivi():
    passa = {"esito": "PASSA"}
    es = {"iniettata": {"per_nodo": {"vix": passa, "garch": passa}},
          "dimensione": {"per_nodo": {"vix": passa, "garch": {"esito": "FALLISCE"}}},
          "dispersione": {"per_nodo": {"vix": {"mde_ex_ante": 0.03}, "garch": {"mde_ex_ante": 0.03}}},
          "g9": {"per_nodo": {"vix": {"positivo": passa, "positivo_forte": passa, "negativo": passa},
                              "garch": {"positivo": passa, "negativo": passa}}}}
    assert R.nodi_attivi(es) == {"vix": 0.0125}
    es["dispersione"]["per_nodo"]["vix"]["mde_ex_ante"] = 0.06
    assert R.nodi_attivi(es) == {}
    es["g9"]["per_nodo"]["vix"]["positivo_forte"] = {"esito": "FALLISCE"}
    with pytest.raises(RuntimeError):
        R.nodi_attivi(es)


def test_verdetto_solo_origini_del_forward(monkeypatch):
    from motore.core.verifiche import mde, procedura_grafica_nodi, pvalue_mc, spa_studentizzato
    monkeypatch.setattr(R, "FORWARD_INIZIO", "2027-01-04")
    date = pd.bdate_range("2026-01-01", periods=900)
    rng = np.random.default_rng(8)
    b = np.exp(rng.standard_normal(900))
    prev = {"ewma": np.ones(900), "v1": np.full(900, 1.1), "v2": np.full(900, 0.9)}
    out = R.verdetto_da_previsioni(prev, b, date, {"vix": 0.0125}, "x", mde, procedura_grafica_nodi, pvalue_mc,
                                   spa_studentizzato, reps=200, semi=(1,))
    assert pd.Timestamp(out["origini"]["vix"]["prima"]) >= pd.Timestamp("2027-01-04")
    assert set(out) == {"p", "intervalli", "rifiutate", "mde_ex_post", "origini", "commit"}
    with pytest.raises(RuntimeError):                       # meno di 504 origini nel forward
        R.verdetto_da_previsioni({k: x[:700] for k, x in prev.items()}, b[:700], date[:700], {"vix": 0.0125}, "x", mde,
                                 procedura_grafica_nodi,
                                 pvalue_mc, spa_studentizzato, reps=200, semi=(1,))


def test_iniettata_nodo_sintetica():
    rng = np.random.default_rng(9)
    n = 1500
    f = np.exp(0.3 * rng.standard_normal(n))
    v = f * np.exp(0.8 * rng.standard_normal(n) - 0.32)
    dil = np.column_stack([f * np.exp(0.5 * rng.standard_normal(n) - 0.125)])
    cfg = dict(R.INIETTATA, repliche=10, reps_spa=200)
    out = R.iniettata_nodo(f, v, dil, 0.0125, cfg)
    assert 0 < out["peso_iniettato"] < 1 and out["origini_prova"] == 504
    R._controlla_chiavi(out)


def test_tara_sigma_v_radice_fuori_intervallo(monkeypatch):
    monkeypatch.setattr(R, "effetto_atteso", lambda *a, **k: {"effetto_atteso": 1.0})
    with pytest.raises(RuntimeError):
        R.tara_sigma_v(0.6)


def test_dimensione_nulla_su_rumore():
    rng = np.random.default_rng(5)
    d = rng.standard_normal((1500, 2))
    cfg = dict(R.DIMENSIONE, repliche=40, reps_spa=200, blocchi=(21,))
    out = R.dimensione_nodo(d, 0.0125, 7, cfg)
    assert set(out) == {"blocco_21", "esito"}
    assert 0.0 <= out["blocco_21"]["frequenza_rifiuto"] <= 0.15


def test_chiavi_non_ammesse_rifiutate():
    with pytest.raises(AssertionError):
        R._controlla_chiavi({"media": 1.0})
    R._controlla_chiavi({"per_nodo": {"vix": {"sd_hac_max": 1.0, "origini": 3}}})


def test_guardia_forward_senza_data():
    assert R.FORWARD_INIZIO is None
    with pytest.raises(PermissionError):
        R.filtra_forward(pd.bdate_range("2027-01-01", periods=3), np.ones(3))
    with pytest.raises(PermissionError):
        with R.solo_stima():
            pass
    with pytest.raises(PermissionError):
        R.verdetto()


def test_filtra_forward_e_flag(monkeypatch):
    monkeypatch.setattr(R, "FORWARD_INIZIO", "2027-01-04")
    date = pd.bdate_range("2026-12-30", periods=6)
    (x,), tieni = R.filtra_forward(date, np.arange(6))
    assert list(x) == [3, 4, 5] and tieni.sum() == 3
    assert G.SOLO_STIMA is False
    with R.solo_stima():
        assert G.SOLO_STIMA is True and G.HOLDOUT_APERTO is False
    assert G.SOLO_STIMA is False


def test_loader_rifiuta_oltre_il_taglio_senza_flag():
    with pytest.raises(PermissionError):
        G.leggi_barre("SPX500", fino_a=pd.Timestamp("2025-01-01"))
    with pytest.raises(PermissionError):
        G.carica_vix(fino_a=pd.Timestamp("2025-01-01"))


def test_serie_simulata_coi_parametri_dati():
    rng = np.random.default_rng(10)
    r, s2 = R.serie_simulata(rng, 1600, parametri=(0.03, 0.0, 0.15, 0.88))
    assert len(r) == 1600 and np.all(s2 > 0)
    assert s2[-504:].mean() == pytest.approx(1.0)          # riscalata sulla valutazione


def test_vix_simulato_positivo_e_negativo():
    rng = np.random.default_rng(6)
    s2 = np.linspace(1, 2, 10)
    f = np.full(10, 1.5)
    pos = R.vix_simulato("positivo", s2, f, 1e-9, rng)
    assert pos[3] ** 2 / 252 == pytest.approx(s2[4], rel=1e-6) and np.isnan(pos[-1])
    neg = R.vix_simulato("negativo", s2, f, 1e-9, rng)
    assert neg[3] ** 2 / 252 == pytest.approx(1.5, rel=1e-6)
