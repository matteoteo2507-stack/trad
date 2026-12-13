"""Test sintetici del ridisegno (round 1). Nessun dato reale. Uso: python -m pytest magazzino/registro/codice/volatilita/test_ridisegno.py"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

QUI = Path(__file__).resolve().parent
sys.path[:0] = [str(QUI)]

import controlli as C  # noqa: E402
import giorni as G  # noqa: E402
import guardie as GU  # noqa: E402
import ridisegno as R  # noqa: E402

CONG = "a" * 40
TESTA = "b" * 40


def _serie(n=1300, seme=1):
    rng = np.random.default_rng(seme)
    vix = 15 + 5 * rng.random(n)
    v = (vix / np.sqrt(252)) ** 2 * np.exp(0.5 * rng.standard_normal(n) - 0.125)
    return vix, v


def _prev_sintetiche(n=1600, seme=11, nan_vix=(300, 305)):
    """Previsioni e bersaglio sintetici con le chiavi di `_sviluppo` (EWMA dall'origine 50, qualche VIX mancante)."""
    rng = np.random.default_rng(seme)
    s2 = np.exp(np.convolve(0.3 * rng.standard_normal(n), np.ones(20) / 20, mode="same"))
    b = s2 * np.exp(0.6 * rng.standard_normal(n) - 0.18)
    prev = {m: s2 * np.exp(0.3 * rng.standard_normal(n) - 0.045) for m in ("ewma", "garch", "gjr", "egarch", "v1", "v2")}
    prev["ewma"][:50] = np.nan
    prev["v1"][nan_vix[0]:nan_vix[1]] = np.nan
    prev["v2"][nan_vix[0]:nan_vix[1] + 3] = np.nan
    prev["kappa"] = np.where(np.isfinite(prev["v2"]), 1.0, np.nan)
    b[-1] = np.nan
    return prev, b


# ------------------------------------------------------------------------------------------------ previsioni VIX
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


# ------------------------------------------------------------------------------------------------ forward e flag
def test_forward_prima_del_minimo_rifiutato(monkeypatch):
    """B3: una data d'inizio dentro il blocco sigillato non alza il flag e non filtra."""
    monkeypatch.setattr(R, "FORWARD_INIZIO", "2024-11-11")
    with pytest.raises(PermissionError):
        with R.solo_stima():
            pass
    with pytest.raises(PermissionError):
        R.filtra_forward(pd.bdate_range("2024-11-11", periods=3), np.ones(3))
    assert G.SOLO_STIMA is False


def test_guardia_forward_senza_data(monkeypatch):
    monkeypatch.setattr(R, "FORWARD_INIZIO", None)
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


# ------------------------------------------------------------------------------------------------ bloccante 1: catena
def _git(radice, *a):
    return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", "-c", "core.autocrlf=false", *a],
                          cwd=radice, check=True, capture_output=True, text=True).stdout.strip()


def _scrivi_file(radice, rel, testo):
    f = radice / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(testo, encoding="utf-8", newline="\n")


def _commit(radice, msg="c"):
    _git(radice, "add", "-A")
    _git(radice, "commit", "-qm", msg)
    return _git(radice, "rev-parse", "HEAD")


@pytest.fixture
def repo(tmp_path):
    """Repo di prova coi percorsi protetti; il primo commit e' il congelamento."""
    _git(tmp_path, "init", "-q")
    c = R.CARTELLA_REL
    _scrivi_file(tmp_path, c + "/ridisegno.py",
                 'COMMIT_CONGELAMENTO = None                # hash\nFORWARD_INIZIO = None                     # data\n'
                 'QUOTE = 1\n')
    _scrivi_file(tmp_path, c + "/modelli.py", "W = 1000\n")
    _scrivi_file(tmp_path, c + "/esiti/sviluppo.json", "{}\n")
    _scrivi_file(tmp_path, "decisioni/trial_ledger.json", "{}\n")
    _scrivi_file(tmp_path, "motore/core/verifiche.py", "x = 1\n")
    return tmp_path, _commit(tmp_path, "congelamento")


def test_catena_diff_ammesso(repo):
    radice, cong = repo
    c = R.CARTELLA_REL
    testo = (radice / c / "ridisegno.py").read_text(encoding="utf-8")
    testo = testo.replace("COMMIT_CONGELAMENTO = None", 'COMMIT_CONGELAMENTO = "%s"' % cong)
    _scrivi_file(radice, c + "/ridisegno.py", testo)
    _commit(radice, "hash")                                 # commit successivo: solo la riga dell'hash
    _scrivi_file(radice, c + "/esiti/ridisegno_dispersione.json", "{}\n")
    _commit(radice, "esito")
    _scrivi_file(radice, c + "/istantanee.py", "x = 1\n")    # R5
    _scrivi_file(radice, c + "/istantanee.json", "{}\n")
    _scrivi_file(radice, "decisioni/trial_ledger.json", '{"a": 1}\n')
    testo = testo.replace("FORWARD_INIZIO = None", 'FORWARD_INIZIO = "2027-01-04"')
    _scrivi_file(radice, c + "/ridisegno.py", testo)
    _commit(radice, "approvazione")
    _scrivi_file(radice, c + "/esiti/ridisegno_dimensione.json", "{}\n")    # esito nuovo non tracciato: ammesso
    assert R.verifica_catena(cong, "HEAD", albero=True, radice=radice) == _git(radice, "rev-parse", "HEAD")


@pytest.mark.parametrize("caso", ["riga_di_codice", "modulo", "esito_riscritto", "data_malformata", "verifiche",
                                  "forward_due_volte", "riga_piu_piu", "seconda_definizione"])
def test_catena_diff_non_ammesso(repo, caso):
    radice, cong = repo
    c = R.CARTELLA_REL
    if caso == "esito_riscritto":
        _scrivi_file(radice, c + "/esiti/ridisegno_g9.json", "{}\n")
        _commit(radice)
        _scrivi_file(radice, c + "/esiti/ridisegno_g9.json", '{"x": 1}\n')
    elif caso == "riga_di_codice":
        _scrivi_file(radice, c + "/ridisegno.py", (radice / c / "ridisegno.py").read_text().replace("QUOTE = 1",
                                                                                                    "QUOTE = 2"))
    elif caso == "data_malformata":
        _scrivi_file(radice, c + "/ridisegno.py", (radice / c / "ridisegno.py").read_text().replace(
            "FORWARD_INIZIO = None", "FORWARD_INIZIO = None; QUOTE = 3"))
    elif caso == "modulo":
        _scrivi_file(radice, c + "/modelli.py", "W = 500\n")
    elif caso == "forward_due_volte":                       # None -> data -> altra data: il diff netto non lo vede
        f = radice / c / "ridisegno.py"
        _scrivi_file(radice, c + "/ridisegno.py", f.read_text().replace("FORWARD_INIZIO = None",
                                                                        'FORWARD_INIZIO = "2027-01-04"'))
        _commit(radice)
        _scrivi_file(radice, c + "/ridisegno.py", f.read_text().replace("2027-01-04", "2027-06-01"))
    elif caso == "riga_piu_piu":                            # una riga di codice che comincia con ++
        _scrivi_file(radice, c + "/ridisegno.py", (radice / c / "ridisegno.py").read_text() + "++1; QUOTE = 2\n")
    elif caso == "seconda_definizione":
        _scrivi_file(radice, c + "/ridisegno.py", (radice / c / "ridisegno.py").read_text()
                     + 'FORWARD_INIZIO = "2027-01-04"\n')
    else:
        _scrivi_file(radice, "motore/core/verifiche.py", "x = 2\n")
    _commit(radice)
    with pytest.raises(GU.GuardiaFallita):
        R.verifica_catena(cong, "HEAD", radice=radice)


def test_catena_albero_sporco_e_non_discendente(repo):
    radice, cong = repo
    c = R.CARTELLA_REL
    _scrivi_file(radice, c + "/esiti/altro.json", "{}\n")    # non tracciato ma non e' un esito del ridisegno
    with pytest.raises(GU.GuardiaFallita):
        R.verifica_catena(cong, "HEAD", albero=True, radice=radice)
    assert R.verifica_catena(cong, "HEAD", albero=False, radice=radice)   # il commit in se' e' pulito
    (radice / c / "esiti" / "altro.json").unlink()
    _scrivi_file(radice, c + "/modelli.py", "W = 1\n")       # modifica non committata
    with pytest.raises(GU.GuardiaFallita):
        R.verifica_catena(cong, "HEAD", albero=True, radice=radice)
    _git(radice, "checkout", "--", c + "/modelli.py")
    _scrivi_file(radice, "decisioni/trial_ledger.json", '{"b": 2}\n')
    nuovo = _commit(radice)
    with pytest.raises(GU.GuardiaFallita):                  # il congelamento dichiarato non e' un antenato
        R.verifica_catena(nuovo, cong, radice=radice)


def _ramo(radice):
    return _git(radice, "rev-parse", "--abbrev-ref", "HEAD")


def test_catena_esito_riscritto_in_una_fusione(repo):
    radice, cong = repo
    c = R.CARTELLA_REL
    principale = _ramo(radice)
    _scrivi_file(radice, c + "/esiti/ridisegno_g9.json", '{"a": 1}\n')
    _commit(radice)
    _git(radice, "checkout", "-q", "-b", "lato")
    _scrivi_file(radice, "decisioni/trial_ledger.json", '{"i3": 1}\n')
    _commit(radice)
    _git(radice, "checkout", "-q", principale)
    _git(radice, "merge", "-q", "--no-ff", "--no-commit", "lato")
    _scrivi_file(radice, c + "/esiti/ridisegno_g9.json", '{"a": 2}\n')   # fusione "cattiva"
    _commit(radice, "fusione")
    with pytest.raises(GU.GuardiaFallita):
        R.verifica_catena(cong, "HEAD", radice=radice)


def test_catena_esito_su_due_rami(repo):
    radice, cong = repo
    c = R.CARTELLA_REL
    principale = _ramo(radice)
    _git(radice, "checkout", "-q", "-b", "lato")
    _scrivi_file(radice, c + "/esiti/ridisegno_g9.json", '{"b": 1}\n')
    _commit(radice)
    _git(radice, "checkout", "-q", principale)
    _scrivi_file(radice, c + "/esiti/ridisegno_g9.json", '{"a": 1}\n')
    _commit(radice)
    _git(radice, "merge", "-q", "-s", "ours", "-m", "fusione", "lato")
    with pytest.raises(GU.GuardiaFallita):
        R.verifica_catena(cong, "HEAD", radice=radice)


def test_catena_fusione_lecita_del_contatore(repo):
    """Il caso lecito: hash, esito, fusione di un ramo che tocca il contatore e un modulo fuori dalla catena."""
    radice, cong = repo
    c = R.CARTELLA_REL
    principale = _ramo(radice)
    f = radice / c / "ridisegno.py"
    _scrivi_file(radice, c + "/ridisegno.py", f.read_text().replace("COMMIT_CONGELAMENTO = None",
                                                                    'COMMIT_CONGELAMENTO = "%s"' % cong))
    _commit(radice)
    _git(radice, "checkout", "-q", "-b", "lato")
    _scrivi_file(radice, "decisioni/trial_ledger.json", '{"i3": 1}\n')
    _scrivi_file(radice, "motore/core/altro.py", "y = 1\n")    # fuori dalla chiusura degli import
    _commit(radice)
    _git(radice, "checkout", "-q", principale)
    _scrivi_file(radice, c + "/esiti/ridisegno_dispersione.json", "{}\n")
    _commit(radice)
    _git(radice, "merge", "-q", "--no-ff", "-m", "fusione", "lato")
    assert R.verifica_catena(cong, "HEAD", albero=True, radice=radice)


def test_catena_file_ignorato_nella_cartella(repo):
    radice, cong = repo
    _scrivi_file(radice, ".gitignore", "arch.py\n")
    _scrivi_file(radice, R.CARTELLA_REL + "/arch.py", "x = 1\n")      # farebbe ombra alla libreria
    with pytest.raises(GU.GuardiaFallita):
        R.verifica_catena(cong, "HEAD", albero=True, radice=radice)
    (radice / R.CARTELLA_REL / "arch.py").unlink()
    _scrivi_file(radice, R.CARTELLA_REL + "/__pycache__/x.pyc", "")
    _scrivi_file(radice, ".gitignore", "__pycache__/\n")
    assert R.verifica_catena(cong, "HEAD", albero=True, radice=radice)


def test_catena_ricongelamento_su_commit_modificato(repo):
    radice, cong = repo
    c = R.CARTELLA_REL
    f = radice / c / "ridisegno.py"
    _scrivi_file(radice, c + "/ridisegno.py", f.read_text().replace("COMMIT_CONGELAMENTO = None",
                                                                    'COMMIT_CONGELAMENTO = "%s"' % cong))
    nuovo = _commit(radice)                                 # il "congelamento" dichiarato ha gia' l'hash scritto
    with pytest.raises(GU.GuardiaFallita):
        R.verifica_catena(nuovo, "HEAD", radice=radice)


def test_forward_retrodatato(repo, monkeypatch):
    radice, cong = repo
    c = R.CARTELLA_REL
    f = radice / c / "ridisegno.py"
    _scrivi_file(radice, c + "/ridisegno.py", f.read_text().replace("FORWARD_INIZIO = None",
                                                                    'FORWARD_INIZIO = "2027-01-04"'))
    monkeypatch.setenv("GIT_COMMITTER_DATE", "2027-02-01T12:00:00")
    _commit(radice)
    monkeypatch.setattr(R, "FORWARD_INIZIO", "2027-01-04")
    assert R.data_forward_dichiarata(cong, radice) == "2027-02-01"
    with pytest.raises(PermissionError):                    # scritto il 1/2 con inizio il 4/1: retrodatato
        R.verifica_data_forward(cong, radice)
    monkeypatch.setattr(R, "FORWARD_INIZIO", "2027-02-01")
    R.verifica_data_forward(cong, radice)


def test_esito_letto_solo_se_committato(repo):
    radice, _cong = repo
    rel = R.CARTELLA_REL + "/esiti/ridisegno_g9.json"
    _scrivi_file(radice, rel, "{}\n")
    with pytest.raises(GU.GuardiaFallita):                  # non tracciato
        R.esito_committato(rel, radice)
    _commit(radice)
    R.esito_committato(rel, radice)
    _scrivi_file(radice, rel, '{"x": 1}\n')
    with pytest.raises(GU.GuardiaFallita):                  # diverso da HEAD
        R.esito_committato(rel, radice)


def test_niente_comandi_prima_del_congelamento(monkeypatch):
    monkeypatch.setattr(R, "COMMIT_CONGELAMENTO", None)
    with pytest.raises(PermissionError):
        R._guardie()
    with pytest.raises(PermissionError):
        R.verifica_catena(None)


# ------------------------------------------------------------------------------------------------ bloccante 2: scrittura
def _meta_reali():
    return {"commit": TESTA, "congelamento": CONG, "versioni": dict(GU.VERSIONI),
            "sha256": {n: "0" * 64 for n in GU.DATI}, "controllo": "c", "disegno": dict(R.G9), "nota": "n"}


def test_scrivi_metadati_fuori_dal_controllo_e_una_volta(tmp_path, monkeypatch):
    monkeypatch.setattr(R, "ESITI", tmp_path)
    ris = {"per_nodo": {"vix": {"sd_hac_max": 1.0}}}
    R._scrivi("x.json", ris, _meta_reali(), ufficiale=False)
    assert not (tmp_path / "x.json").exists()
    R._scrivi("x.json", ris, _meta_reali(), ufficiale=True)
    letto = json.loads((tmp_path / "x.json").read_text(encoding="utf-8"))
    assert letto["meta"]["sha256"]["SPX500"] == "0" * 64 and letto["per_nodo"]["vix"]["sd_hac_max"] == 1.0
    with pytest.raises(FileExistsError):
        R._scrivi("x.json", ris, _meta_reali(), ufficiale=True)
    with pytest.raises(AssertionError):                     # chiave vietata nei risultati
        R._scrivi("y.json", {"per_nodo": {"vix": {"media": 0.1}}}, _meta_reali(), ufficiale=True)
    with pytest.raises(AssertionError):                     # metadato sconosciuto
        R._scrivi("y.json", ris, {**_meta_reali(), "media": 0.1}, ufficiale=True)
    assert not (tmp_path / "y.json").exists()


def test_chiavi_non_ammesse_rifiutate():
    with pytest.raises(AssertionError):
        R._controlla_chiavi({"media": 1.0})
    with pytest.raises(AssertionError):
        R._controlla_chiavi({"per_nodo": [{"segno": 1}]})
    R._controlla_chiavi({"per_nodo": {"vix": {"sd_hac_max": 1.0, "origini": 3}}})


def test_sviluppo_col_vix_richiede_i_trial_contati(tmp_path, monkeypatch):
    led = {"famiglie": [{"id": "volatilita", "sottofamiglie": [{"id": "vix", "trial_cumulati": 0}]}]}
    f = tmp_path / "l.json"
    f.write_text(json.dumps(led), encoding="utf-8")
    monkeypatch.setattr(R, "LEDGER", f)
    with pytest.raises(PermissionError):
        R._sviluppo(con_vix=True)


@pytest.fixture
def catena(tmp_path, monkeypatch):
    """Tutti i comandi sui dati sintetici: guardie vere salvo git, dati, versioni e contatore; parametri ridotti."""
    monkeypatch.setattr(R, "ESITI", tmp_path)
    (tmp_path / "sviluppo.json").write_text(json.dumps({"sigma_rumore": {"SPX500": 0.6}}), encoding="utf-8")
    monkeypatch.setattr(R, "COMMIT_CONGELAMENTO", CONG)
    letture = []

    def finta_catena(cong, commit="HEAD", albero=False, radice=None):
        assert cong == CONG
        letture.append((commit, albero))
        return TESTA if commit == "HEAD" else commit
    monkeypatch.setattr(R, "verifica_catena", finta_catena)
    monkeypatch.setattr(R, "esito_committato", lambda percorso, radice=None: letture.append((percorso, "esito")))
    monkeypatch.setattr(GU, "controlla_versioni", lambda: dict(GU.VERSIONI))
    monkeypatch.setattr(GU, "controlla_dati", lambda: {n: "0" * 64 for n in GU.DATI})
    monkeypatch.setattr(R, "_verifica_contatore", lambda: None)
    prev, b = _prev_sintetiche()
    monkeypatch.setattr(R, "_sviluppo", lambda con_vix: ({k: x.copy() for k, x in prev.items()}, b.copy()))
    rng = np.random.default_rng(12)
    r, _s2 = C.simula("gjr", 6000, rng, parametri=(0.05, 0.08, 0.15, 0.80))   # oracolo ~0,058: radice
    monkeypatch.setattr(G, "carica", lambda nome, fino_a=None: pd.DataFrame({"r": r}))
    monkeypatch.setattr(R, "DIMENSIONE", dict(R.DIMENSIONE, repliche=4, reps_spa=100))
    monkeypatch.setattr(R, "INIETTATA", dict(R.INIETTATA, repliche=4, reps_spa=100))
    monkeypatch.setattr(R, "EFFETTO", dict(R.EFFETTO, n_lungo_vix=3000, n_lungo_garch=1600, passi_bisezione=2))
    monkeypatch.setattr(R, "G9", dict(R.G9, repliche=1, reps_spa=100, passo_stima=250))
    return tmp_path, letture


def test_ogni_comando_arriva_alla_scrittura(catena, monkeypatch):
    """Bloccante 2: ogni comando, nell'ordine, scrive il suo esito coi metadati veri; ogni esito letto passa dalla
    verifica della catena col commit dell'esito; il verdetto scrive una volta."""
    cartella, letture = catena
    semi = []
    vera = R.dimensione_nodo
    monkeypatch.setattr(R, "dimensione_nodo", lambda d, q, seme, cfg, processi=1: semi.append(seme) or vera(
        d, q, seme, cfg, processi))
    with pytest.raises(RuntimeError):                       # ordine obbligato
        R.dimensione()
    R.dispersione()
    R.dimensione(repliche=2)                                # prova: semi diversi, nessun file
    assert not (cartella / "ridisegno_dimensione.json").exists()
    assert set(semi) == {R.DIMENSIONE["semi"][n] + R.SCARTO_PROVA for n in R.VARIANTI}
    R.dimensione()
    R.iniettata()
    R.processo()
    R.effetto()
    g = R.g9()
    assert set(g["per_nodo"]["vix"]) == set(R.TIPI_G9["vix"])        # ramo con la radice, non D14
    for passo in R.PASSI:
        e = json.loads((cartella / ("ridisegno_%s.json" % passo)).read_text(encoding="utf-8"))
        assert e["meta"]["commit"] == TESTA and e["meta"]["congelamento"] == CONG
        assert set(e["meta"]["sha256"]) == set(GU.DATI) and e["meta"]["versioni"] == GU.VERSIONI
    assert (TESTA, False) in letture and all(a for c, a in letture if c == "HEAD")
    with pytest.raises(FileExistsError):
        R.dispersione()
    # verdetto: forward sintetico, previsioni sintetiche, nodi attivi forzati (la loro regola ha un test a parte)
    monkeypatch.setattr(R, "FORWARD_INIZIO", "2027-01-04")
    date = pd.bdate_range("2026-06-01", periods=900)
    prev, _b = _prev_sintetiche(n=900, nan_vix=(10, 12))
    rng = np.random.default_rng(13)
    d = pd.DataFrame({"r": rng.standard_normal(900), "v": np.exp(rng.standard_normal(900)),
                      "escluso": np.zeros(900, bool)}, index=date)
    monkeypatch.setattr(R, "_carica_forward", lambda fino_a: (d, pd.Series(20.0, index=date)))
    monkeypatch.setattr(R, "previsioni_nodi", lambda r, v, vix_prev: prev)
    monkeypatch.setattr(R, "nodi_attivi", lambda esiti: {"vix": 0.0125, "garch": 0.025})
    monkeypatch.setattr(R, "REPS_VERDETTO", 200)
    monkeypatch.setattr(R, "SEMI_VERDETTO", (1,))
    monkeypatch.setattr(R, "verifica_data_forward", lambda cong, radice=None: None)   # ha il suo test
    R.verdetto()
    v = json.loads((cartella / "ridisegno_verdetto.json").read_text(encoding="utf-8"))
    assert set(v) == {"meta", "attivi", "p", "intervalli", "rifiutate", "mde_ex_post", "origini"}
    assert pd.Timestamp(v["origini"]["vix"]["prima"]) >= pd.Timestamp("2027-01-04")
    with pytest.raises(FileExistsError):
        R.verdetto()


def test_processo_richiede_l_iniettata(catena):
    with pytest.raises(RuntimeError):
        R.processo()


def test_esito_di_un_altro_congelamento_rifiutato(catena, monkeypatch):
    cartella, _ = catena
    R.dispersione()
    monkeypatch.setattr(R, "COMMIT_CONGELAMENTO", "c" * 40)
    with pytest.raises(RuntimeError):
        R._leggi_esito("ridisegno_dispersione.json")


# ------------------------------------------------------------------------------------------------ bloccante 3: iniettata
def _differenziali(n=1500, sd=0.2, seme=9):
    rng = np.random.default_rng(seme)
    return 0.3 + sd * rng.standard_normal((n, 2))          # media reale 0,3: deve sparire con la media zero


def test_iniettata_negativa_effetto_zero_fallisce():
    cfg = dict(R.INIETTATA, repliche=30, reps_spa=300, effetto=0.0)
    out = R.iniettata_nodo(_differenziali(), 0.0125, 1, cfg, nomi=("v1", "v2"))
    assert out["esito"] == "FALLISCE" and out["frequenza_rifiuto"] <= 0.1
    assert abs(out["guadagno_realizzato"]) < 0.02          # la media reale (0,3) non passa
    R._controlla_chiavi(out)


def test_iniettata_positiva_a_005_passa():
    cfg = dict(R.INIETTATA, repliche=30, reps_spa=300)
    out = R.iniettata_nodo(_differenziali(), 0.0125, 1, cfg, nomi=("v1", "v2"))
    assert out["esito"] == "PASSA" and out["effetto_iniettato"] == 0.05
    assert out["guadagno_realizzato"] == pytest.approx(0.05, abs=0.02)
    assert out["colonna_iniettata"] in ("v1", "v2")


def test_iniettata_sceglie_la_colonna_a_sd_massima():
    d = _differenziali()
    d[:, 1] *= 3
    cfg = dict(R.INIETTATA, repliche=2, reps_spa=100)
    assert R.iniettata_nodo(d, 0.0125, 1, cfg, nomi=("a", "b"))["colonna_iniettata"] == "b"


def test_dimensione_nulla_su_rumore():
    rng = np.random.default_rng(5)
    d = rng.standard_normal((1500, 2))
    cfg = dict(R.DIMENSIONE, repliche=40, reps_spa=200, blocchi=(21,))
    out = R.dimensione_nodo(d, 0.0125, 7, cfg)
    assert set(out) == {"blocco_21", "esito"}
    assert 0.0 <= out["blocco_21"]["frequenza_rifiuto"] <= 0.15


# ------------------------------------------------------------------------------------------------ D14, D15
def test_tara_radice_mancante_esce_per_potenza(monkeypatch):
    monkeypatch.setattr(R, "effetto_atteso", lambda *a, **k: {"effetto_atteso": 0.03, "errore_standard": 0.002})
    assert R.tara_sigma_v(0.6, (0.02, 0.03, 0.1, 0.85)) == {"sigma_v": None, "effetto_oracolo": 0.03,
                                                             "errore_oracolo": 0.002}


def test_tara_guadagno_impossibile_e_un_guasto(monkeypatch):
    monkeypatch.setattr(R, "effetto_atteso", lambda *a, **k: {"effetto_atteso": 1.0, "errore_standard": 0.0})
    with pytest.raises(RuntimeError):
        R.tara_sigma_v(0.6, (0.02, 0.03, 0.1, 0.85))


def test_tara_trova_la_radice(monkeypatch):
    monkeypatch.setattr(R, "effetto_atteso", lambda nodo, sr, par, s, *a, **k: {"effetto_atteso": 0.1 - 0.05 * s,
                                                                                 "errore_standard": 0.0})
    out = R.tara_sigma_v(0.6, (0.02, 0.03, 0.1, 0.85))
    assert out["sigma_v"] == pytest.approx(1.0, abs=0.01)


def test_d14_nodo_vix_esce_senza_fermare_la_catena(catena, monkeypatch):
    cartella, _ = catena
    R._scrivi("ridisegno_processo.json", {"parametri": [0.03, 0.02, 0.15, 0.85], "esito": "PASSA"},
              {"commit": TESTA, "congelamento": CONG}, ufficiale=True)
    monkeypatch.setattr(R, "tara_sigma_v", lambda *a, **k: {"sigma_v": None, "effetto_oracolo": 0.04,
                                                                       "errore_oracolo": 0.002})
    monkeypatch.setattr(R, "effetto_atteso", lambda *a, **k: {"effetto_atteso": 0.04, "sd": 0.3, "sd_migliore": 0.3,
                                                              "errore_standard": 0.01})
    e = R.effetto()
    assert e["per_nodo"]["vix"]["esito"] == "USCITA_POTENZA" and "rapporto" in e["per_nodo"]["garch"]
    monkeypatch.setattr(R, "_replica_g9", lambda args: True)
    g = R.g9()
    assert g["per_nodo"]["vix"]["esito"] == "NON_ESEGUITO" and set(g["per_nodo"]["garch"]) == {"positivo", "negativo"}
    passa = {"esito": "PASSA"}
    es = {"effetto": e, "g9": {"per_nodo": {"vix": g["per_nodo"]["vix"], "garch": {"positivo": passa, "negativo": passa}}},
          "iniettata": {"per_nodo": {"vix": passa, "garch": passa}},
          "dimensione": {"per_nodo": {"vix": passa, "garch": passa}},
          "dispersione": {"per_nodo": {"vix": {"mde_ex_ante": 0.03}, "garch": {"mde_ex_ante": 0.03}}}}
    assert R.nodi_attivi(es) == {"garch": 0.025}


def _esito_finto(nome, risultati):
    R._scrivi(nome, risultati, {"commit": TESTA, "congelamento": CONG}, ufficiale=True)


def test_d17_processo_non_stimabile_fa_uscire_i_due_nodi(catena, monkeypatch):
    _esito_finto("ridisegno_iniettata.json", {"per_nodo": {}})

    def fallisce(r):
        raise R.ProcessoNonStimabile("GJR non stazionario")
    monkeypatch.setattr(R, "stima_processo", fallisce)
    assert R.processo()["esito"] == "USCITA_PROCESSO"
    e = R.effetto()
    assert {x["esito"] for x in e["per_nodo"].values()} == {"USCITA_PROCESSO"}
    g = R.g9()
    assert {x["esito"] for x in g["per_nodo"].values()} == {"NON_ESEGUITO"}
    assert R.nodi_attivi({"effetto": e, "g9": g}) == {}


def test_d16_forte_poco_potente_fa_uscire_il_vix(catena, monkeypatch):
    _esito_finto("ridisegno_processo.json", {"parametri": [0.03, 0.02, 0.15, 0.85], "esito": "PASSA"})
    monkeypatch.setattr(R, "tara_sigma_v", lambda *a, **k: {"sigma_v": 0.2, "effetto_oracolo": 0.06,
                                                            "errore_oracolo": 0.002})
    monkeypatch.setattr(R, "effetto_atteso", lambda *a, **k: {"effetto_atteso": 0.001, "sd": 0.3, "sd_migliore": 0.3,
                                                              "errore_standard": 0.01})
    e = R.effetto()
    assert e["per_nodo"]["vix"]["positivo_forte"]["potenza_attesa"] < R.POTENZA_MINIMA_FORTE
    assert e["per_nodo"]["vix"]["esito"] == "USCITA_POTENZA" and "D16" in e["per_nodo"]["vix"]["nota"]


def test_d15_positivo_forte_su_2520_origini():
    par = (0.03, 0.05, 0.12, 0.85)
    assert R.G9["origini_forte"] == 2520
    assert R._replica_g9(("vix", "positivo_forte", 0, None, 0.6, par, 1)) in (True, False)   # 2520 origini o errore


def test_potenza_attesa():
    assert R.potenza_attesa(0.0, 1.0, 504, 0.0125) == pytest.approx(0.0125, rel=1e-6)
    from motore.core.verifiche import mde
    assert R.potenza_attesa(mde(0.3, 504, alpha=0.0125, code=1), 0.3, 504, 0.0125) == pytest.approx(0.80, abs=1e-6)


def test_stima_processo_converge_su_un_gjr():
    rng = np.random.default_rng(14)
    r, _ = C.simula("gjr", 4000, rng, parametri=(0.03, 0.02, 0.15, 0.85))
    out = R.stima_processo(r)
    assert out["convergenza"]["partenze"] == 3 and 0 < out["persistenza"] < 1
    R._controlla_chiavi(out)


# ------------------------------------------------------------------------------------------------ uscite e verdetto
def test_nodi_attivi():
    passa = {"esito": "PASSA"}
    es = {"effetto": {"per_nodo": {"vix": passa, "garch": {}}},
          "iniettata": {"per_nodo": {"vix": passa, "garch": passa}},
          "dimensione": {"per_nodo": {"vix": passa, "garch": {"esito": "FALLISCE"}}},
          "dispersione": {"per_nodo": {"vix": {"mde_ex_ante": 0.03}, "garch": {"mde_ex_ante": 0.03}}},
          "g9": {"per_nodo": {"vix": {"positivo": passa, "positivo_forte": passa, "negativo": passa},
                              "garch": {"positivo": passa, "negativo": passa}}}}
    assert R.nodi_attivi(es) == {"vix": 0.0125}
    es["dispersione"]["per_nodo"]["vix"]["mde_ex_ante"] = 0.06          # D12
    assert R.nodi_attivi(es) == {}
    es["g9"]["per_nodo"]["vix"]["positivo_forte"] = {"esito": "FALLISCE"}
    with pytest.raises(RuntimeError):
        R.nodi_attivi(es)


def test_verdetto_solo_origini_del_forward(monkeypatch):
    monkeypatch.setattr(R, "FORWARD_INIZIO", "2027-01-04")
    date = pd.bdate_range("2026-01-01", periods=900)
    rng = np.random.default_rng(8)
    b = np.exp(rng.standard_normal(900))
    prev = {"ewma": np.ones(900), "v1": np.full(900, 1.1), "v2": np.full(900, 0.9)}
    out = R.verdetto_da_previsioni(prev, b, date, {"vix": 0.0125}, reps=200, semi=(1,))
    assert pd.Timestamp(out["origini"]["vix"]["prima"]) >= pd.Timestamp("2027-01-04")
    R._controlla_chiavi(out)
    with pytest.raises(RuntimeError):                       # meno di 504 origini nel forward
        R.verdetto_da_previsioni({k: x[:700] for k, x in prev.items()}, b[:700], date[:700], {"vix": 0.0125},
                                 reps=200, semi=(1,))


def test_serie_simulata_coi_parametri_dati():
    rng = np.random.default_rng(10)
    r, s2 = R.serie_simulata(rng, 1600, (0.03, 0.0, 0.15, 0.88))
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
