"""Origini valide nel blocco 2024-11-11 -> 2026-11-10, per orizzonte (tredicesima passata del gatekeeper, B1). 0 trial.

Solo **conteggi dalle maschere di validita'** (come `controllo_struttura`, P6 punto 2): nessun rendimento, nessuna
perdita, nessuna matrice esce. Le finestre di EWMA e costante si avviano nello sviluppo e proseguono nel blocco,
come farebbe la pipeline del verdetto; si contano le origini con data nel blocco. Due universi:
- **con BUND**: l'universo fissato dal controllo di struttura (16);
- **senza BUND**: lo stesso meno il BUND, per la decisione B1 (scelta da prendere, non presa).
Per ognuno: sedute del blocco, sedute escluse per unione, origini h1 e h5 nel blocco.

python magazzino/registro/codice/struttura/origini_blocco.py   -> esiti/origini_blocco.json
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

QUI = Path(__file__).resolve().parent
sys.path.insert(0, str(QUI))
import controllo_struttura as CS  # noqa: E402
import dati as D  # noqa: E402
import guardie as G  # noqa: E402
import previsioni as V  # noqa: E402

ESITO = "origini_blocco.json"
CHIAVI = {"commit", "versioni", "sha256", "universi"}
CHIAVI_UNIVERSO = {"strumenti", "sedute_blocco", "escluse_unione_blocco", "origini_blocco", "decaduti_blocco"}


def conta(valido: np.ndarray, sel: np.ndarray, blocco: np.ndarray) -> dict:
    """`valido` (T, N) sull'intero periodo comune; `blocco` (T,) le sedute del blocco dentro `sel`."""
    v = valido[sel]
    b = blocco[sel]
    orig = V.origini_da_maschere(v)
    o = {"h%d" % h: int(np.isin(idx, np.flatnonzero(b)).sum()) for h, idx in orig.items()}
    return {"sedute_blocco": int(b.sum()), "escluse_unione_blocco": int((~v[b].all(axis=1)).sum()),
            "origini_blocco": o, "decaduti_blocco": [h for h in V.ORIZZONTI if o["h%d" % h] < CS.MIN_ORIGINI]}


def main() -> None:
    G.richiedi(CS.ESITO)
    g = G.verifica()
    cs = G.leggi_esito(CS.ESITO)
    universo = cs["universo"]
    c = CS.costruisci(list(G.VECCHI + G.NUOVI))
    giorni, st = c["giorni"], c["strumenti"]
    sel = np.asarray(giorni >= np.datetime64(cs["inizio_comune"]))    # stesso inizio dello sviluppo (2019-01-22)
    blocco = np.asarray(giorni >= D.INIZIO_BLOCCO)
    universi = {}
    for nome, u in (("con_bund", universo), ("senza_bund", [n for n in universo if n != "BUND"])):
        valido = np.column_stack([st[n]["valido"] for n in u])
        rec = {"strumenti": len(u), **conta(valido, sel, blocco)}
        G.controlla_chiavi(rec, CHIAVI_UNIVERSO, " (%s)" % nome)
        universi[nome] = rec
    out = {"commit": g["commit"], "versioni": g["versioni"], "sha256": g["sha256"], "universi": universi}
    G.controlla_chiavi(out, CHIAVI)
    dest = G.scrivi_esito(ESITO, out)
    print("scritto", dest.name)


if __name__ == "__main__":
    G.protetto(main)
