"""AVVISI MANUALI (06/12/2026)
Se il conto FundedNext NON ha l'EA Add-on: niente trade automatici. I trade li apre l'utente A MANO.
Questo programma legge i segnali dei bot NinjaTrader (file del ponte ponte_mt5.csv, scritto dall'AddOn PonteMT5 da Sim101)
e manda su Telegram cosa aprire su MT5: simbolo, direzione, LOTTI gia' calcolati sul saldo, stop e target in prezzo CFD.
Poi avvisa se il bot sposta lo stop/target o chiude.
NON invia ordini: legge solo prezzi e saldo da MT5."""
import sys, time, datetime as dt
from pathlib import Path
import MetaTrader5 as mt5
sys.path.insert(0, "D:/motore_profitto/notifiche")
import telegram as T

FILE = Path.home() / "AppData/Roaming/MetaQuotes/Terminal/Common/Files/ponte_mt5.csv"
LOG = Path("D:/motore_profitto/ponte/avvisi_manuali.log")
PRESET = Path("D:/motore_profitto/ponte/PonteMT5_CHALLENGE.set")      # rischi per bot (stessi del ponte)
TERMINALE = "C:/Program Files/MetaTrader 5/terminal64.exe"
MAPPA = {"MGC": "XAUUSD", "GC": "XAUUSD", "MNQ": "NDX100", "NQ": "NDX100", "MES": "SPX500", "ES": "SPX500"}
NOMI = {"OFG": "ORO GROSSI", "OFF": "ORO FADE", "OFS": "ORO SPINTA", "NQG": "NASDAQ SCALP", "LS": "ORO LIVELLI", "OFP": "ORO aggiunta"}
MAX_LOTTI = 3.0
ATTESA_STOP = 5.0          # secondi: lo stop del bot arriva subito dopo l'entrata

def log(t):
    r = f"{dt.datetime.now():%d/%m %H:%M:%S} {t}"; print(r, flush=True)
    with open(LOG, "a", encoding="utf-8") as f: f.write(r + "\n")

def manda(t):
    log(t.replace("\n", " | "))
    try: T.manda(t.replace("<", "sotto ").replace(">", "sopra ").replace("&", "e"))
    except Exception as e: log(f"telegram fallito: {e}")

def rischi():
    txt = PRESET.read_bytes().decode("utf-16")
    riga = next(r for r in txt.splitlines() if r.startswith("RischiBot="))
    return {k: float(v) for k, v in (p.split("=") for p in riga.split("=", 1)[1].split(",") if "=" in p)}

def rischio_di(R, id_):
    for p in (id_[:3], id_[:2]):
        if p in R: return R[p]
    return 0.0

def nome(id_):
    return NOMI.get(id_[:3]) or NOMI.get(id_[:2]) or id_

class Trade:
    def __init__(s, id_, sym, lato, px, quando):
        s.id, s.sym, s.lato, s.fpx, s.quando = id_, sym, lato, px, quando
        s.fstop = s.ftgt = None; s.inviato = False; s.cpx = None; s.lotti = 0.0

def prezzo_cfd(sym, lato):
    mt5.symbol_select(sym, True)
    for _ in range(20):
        tk = mt5.symbol_info_tick(sym)
        if tk and tk.bid > 0: return tk.ask if lato > 0 else tk.bid
        time.sleep(0.25)
    return None

def cfd(t, livello):                          # livello futures -> livello CFD (stessa distanza dall'entrata)
    info = mt5.symbol_info(t.sym); return round(t.cpx + (livello - t.fpx), info.digits if info else 2)

def invia_ingresso(t, R):
    r = rischio_di(R, t.id)
    if r <= 0: log(f"{t.id}: bot spento sul CFD (rischio 0), nessun avviso"); t.inviato = True; return
    t.cpx = prezzo_cfd(t.sym, t.lato)
    if t.cpx is None: manda(f"{nome(t.id)}: segnale ma MT5 non da' il prezzo di {t.sym}. Controlla MT5."); t.inviato = True; return
    info = mt5.symbol_info(t.sym); saldo = mt5.account_info().balance
    lato = "BUY" if t.lato > 0 else "SELL"
    stop = tp = "non ancora arrivato (aspetta il prossimo messaggio)"; risc = f"{r}% ({r / 100 * saldo:.0f} $)"
    if t.fstop is not None:
        dist = abs(t.fpx - t.fstop); per_unita = info.trade_tick_value / info.trade_tick_size
        lotti = r / 100 * saldo / (dist * per_unita) if dist > 0 else 0
        lotti = min(MAX_LOTTI, max(info.volume_min, int(lotti / info.volume_step) * info.volume_step)); t.lotti = round(lotti, 2)
        stop = f"{cfd(t, t.fstop)}"; risc = f"{t.lotti} lotti = {r}% ({r / 100 * saldo:.0f} $)"
    if t.ftgt is not None: tp = f"{cfd(t, t.ftgt)}"
    elif t.fstop is not None: tp = "nessuno (il bot chiude a tempo)"
    righe = [f"SIMBOLO: {t.sym} {lato}", f"RISCHIO: {risc}", f"ENTRATA: {t.cpx} (a mercato)", f"STOP: {stop}", f"TP: {tp}", f"SEGNALE DA: {nome(t.id)}"]
    manda("\n".join(righe)); t.inviato = True

def main():
    if not mt5.initialize(path=TERMINALE): print("MT5 non collegato:", mt5.last_error()); input("Invio per chiudere"); return
    a = mt5.account_info(); R = rischi()
    manda(f"AVVISI MANUALI attivi sul conto {a.login} ({a.server}), saldo {a.balance:.0f} $. Rischi: " + ", ".join(f"{nome(k)} {v}%" for k, v in R.items() if v > 0))
    pos = FILE.stat().st_size if FILE.exists() else 0          # i segnali vecchi non contano
    aperti = {}; resto = ""
    while True:
        try:
            if FILE.exists() and FILE.stat().st_size < pos: pos = 0
            if FILE.exists() and FILE.stat().st_size > pos:
                with open(FILE, "r", encoding="utf-8", errors="replace") as f:
                    f.seek(pos); dati = resto + f.read(); pos = f.tell()
                righe = dati.split("\n"); resto = righe.pop()
                for riga in righe:
                    c = riga.strip().split(";")
                    if len(c) < 8: continue
                    _, _, ev, id_, fsym, lato, px, q = c[:8]; px = float(px); q = int(float(q)); lato = int(lato)
                    sym = MAPPA.get(fsym)
                    if sym is None: log(f"strumento {fsym} non mappato: {riga}"); continue
                    if ev == "OPEN":
                        aperti[id_] = Trade(id_, sym, lato, px, time.time())
                    elif ev in ("STOP", "TGT") and id_ in aperti:
                        t = aperti[id_]; vecchio = t.fstop if ev == "STOP" else t.ftgt
                        if ev == "STOP" and t.inviato and t.lotti == 0 and t.cpx is not None and rischio_di(R, id_) > 0:
                            t.fstop = px; t.inviato = False; continue          # stop arrivato tardi: rimanda l'ingresso completo coi lotti
                        if ev == "STOP": t.fstop = px
                        else: t.ftgt = px
                        if t.inviato and t.cpx is not None and t.lotti > 0 and (vecchio is None or abs(vecchio - px) > 1e-9):
                            manda(f"{nome(id_)} {sym}: {'SPOSTA STOP' if ev == 'STOP' else 'METTI/SPOSTA TARGET'} a {cfd(t, px)}")
                    elif ev == "CLOSE" and id_ in aperti:
                        t = aperti[id_]
                        if t.inviato and t.lotti > 0:
                            manda(f"{nome(id_)} {sym}: CHIUDI TUTTO ora" if q == 0 else f"{nome(id_)} {sym}: CHIUDI META' della posizione ora")
                        if q == 0: aperti.pop(id_, None)
                    elif ev == "NET":
                        manda(f"NEWS NFP: il bot ora e' {'LONG' if lato > 0 else 'SHORT' if lato < 0 else 'FLAT'} su {sym} (0,10 lotti)")
            # invio ingresso appena c'e' lo stop (o dopo ATTESA_STOP secondi)
            for t in list(aperti.values()):
                if not t.inviato and (t.fstop is not None and (t.ftgt is not None or time.time() - t.quando > 1.5) or time.time() - t.quando > ATTESA_STOP):
                    invia_ingresso(t, R)
        except Exception as e:
            log(f"errore: {e}")
        time.sleep(0.2)

if __name__ == "__main__":
    main()
