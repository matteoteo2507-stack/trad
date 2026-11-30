"""Campo `riapre_con` del contatore e vista `--spazio` (DECISIONS 2026-11-09; fatto il 30/11, DECISIONS 2026-11-30).

Prima del 30/11 il motivo di chiusura c'era, ma cosa riapre una famiglia stava sparso fra DECISIONS, note e memoria:
non si vedeva quale dato comprare per primo (DECISIONS 2026-11-07). Registri sintetici, salvo l'ultimo test.
"""
from motore.core.trial_ledger import verifica, spazio, load, righe_dati_backlog

BUDGET = {"round_rifinitura_per_famiglia": 3, "prereg_esterne_per_trimestre": 3,
          "prereg_esterne_per_trimestre_soglia_allarme": 2, "prereg_hub_per_trimestre": 1,
          "holdout_aperture_per_famiglia": 1, "llm_knowledge_cutoff": "2026-05-31"}
RIGHE_G = {"G2": "Spread e fill reali", "G7": "Tick + book (order flow)"}
BUONA = {"condizioni": ["un risultato pubblicato"], "non_riaprono": ["un altro indicatore"], "dati": ["G7"],
         "fonte": "DECISIONS 2026-10-25 (5)"}


def _fam(fid, grandezza, **campi):
    f = {"id": fid, "stato": "CLOSED", "motivo_chiusura": "potenza", "round_rifinitura": 0, "fonti": ["x"],
         "grandezze": [grandezza], "provenienza_ipotesi": "umana_esterna", "finestra_dati_fine": "2026-10-01"}
    f.update(campi)
    return f


def _dati(famiglie):
    return {"budget": BUDGET, "trimestre_corrente": "2026-Q4", "aggiornato": "2026-11-30", "famiglie": famiglie}


def _probl(f):
    return [p for p in verifica(_dati([f]), registro={}) if "riapre_con" in p]


def test_closed_senza_campo_e_un_problema():
    assert any("CLOSED senza riapre_con" in p for p in _probl(_fam("a", "tendenza")))


def test_null_e_ammesso_e_vuol_dire_solo_la_regola_generale():
    assert _probl(_fam("a", "tendenza", riapre_con=None)) == []


def test_condizione_con_fonte_esistente_passa():
    assert _probl(_fam("a", "tendenza", riapre_con=BUONA)) == []


def test_fonte_che_non_e_una_voce_di_decisions_e_un_problema():
    r = dict(BUONA, fonte="DECISIONS 1999-01-01")
    assert any("non ha una voce del 1999-01-01" in p for p in _probl(_fam("a", "tendenza", riapre_con=r)))


def test_senza_fonte_e_un_problema():
    r = dict(BUONA, fonte="")
    assert any("senza fonte" in p for p in _probl(_fam("a", "tendenza", riapre_con=r)))


def test_condizioni_vuote_sono_un_problema():
    r = dict(BUONA, condizioni=[])
    assert any("condizioni vuote" in p for p in _probl(_fam("a", "tendenza", riapre_con=r)))


def test_campi_in_piu_o_in_meno_sono_un_problema():
    assert any("esattamente i campi" in p for p in _probl(_fam("a", "tendenza", riapre_con={"condizioni": ["x"]})))
    assert any("esattamente i campi" in p for p in _probl(_fam("a", "tendenza", riapre_con=dict(BUONA, extra=1))))


def test_un_dato_che_non_e_una_riga_g_del_backlog_e_un_problema():
    r = dict(BUONA, dati=["G99"])
    assert any("G99" in p for p in _probl(_fam("a", "tendenza", riapre_con=r)))


def test_una_famiglia_aperta_non_dichiara_cosa_la_riapre():
    f = _fam("a", "tendenza", stato="APPROVATA", riapre_con=BUONA)
    del f["motivo_chiusura"]
    assert any("non e' CLOSED" in p for p in _probl(f))


def test_la_vista_mostra_grandezze_libere_e_dati_che_riaprono():
    dati = _dati([_fam("a", "tendenza", riapre_con=BUONA), _fam("b", "livelli", riapre_con=dict(BUONA, dati=["G7", "G2"])),
                  _fam("c", "candela", riapre_con=None)])
    v = spazio(dati, righe_g=RIGHE_G)
    assert "volume                 nessuna famiglia nel contatore" in v and "sez.H" in v
    assert "NON la riaprono: un altro indicatore" in v
    assert "G7" in v and "-> a, b" in v
    assert "G2" in v and "-> b" in v
    assert "solo sez.7/7b" in v and "c" in v.split("senza condizione propria")[1]


def test_il_backlog_vero_ha_le_righe_g():
    g = righe_dati_backlog()
    assert {"G1", "G2", "G6", "G7", "G9"} <= set(g)


def test_il_contatore_vero_dichiara_cosa_riapre_ogni_famiglia_chiusa():
    dati = load()
    chiuse = [f for f in dati["famiglie"] if f["stato"] == "CLOSED"]
    assert chiuse and all("riapre_con" in f for f in chiuse)
    assert not [p for p in verifica(dati, registro={}) if "riapre_con" in p]


def test_non_riaprono_deve_essere_una_lista_di_frasi():
    for cattivo in ("un altro indicatore", [""], None):
        r = dict(BUONA, non_riaprono=cattivo)
        assert any("non_riaprono" in p for p in _probl(_fam("a", "tendenza", riapre_con=r)))
    assert _probl(_fam("a", "tendenza", riapre_con=dict(BUONA, non_riaprono=[]))) == []
