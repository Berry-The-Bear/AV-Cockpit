"""Holt aktuelle Kurse und den Schlusskurs des Vortags von Yahoo. Aufruf: python3 kurse.py <ausgabe.json> [alte.json]"""
import json, sys, time, urllib.request
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
TICKER = 'SPPW.DE SPYI.DE VGLA.DE FB2A.DE APC.DE TEY.F SAP.DE NCH2.DE G40.F CYR.DE 24Y.F'.split()
US = {'FB2A.DE': 'META', 'APC.DE': 'AAPL', 'TEY.F': 'TER', 'G40.F': 'GDS'}   # Heimatbörse in New York, falls dort neuer gehandelt wurde
B = ZoneInfo('Europe/Berlin')
def hole(t, waehrung='EUR'):
    for host in ('query1', 'query2', 'query1'):
        try:
            u = f'https://{host}.finance.yahoo.com/v8/finance/chart/{t}?range=10d&interval=1d'
            j = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=20))['chart']['result'][0]
            m = j['meta']; zeit = datetime.fromtimestamp(m['regularMarketTime'], B); heute = zeit.date().isoformat()
            if m['currency'] != waehrung or not m['regularMarketPrice'] > 0: raise ValueError('Kurs unbrauchbar')
            alt = [(datetime.fromtimestamp(s, B).date().isoformat(), c) for s, c in zip(j['timestamp'], j['indicators']['quote'][0]['close']) if c]
            alt = [a for a in alt if a[0] < heute]
            return dict(kurs=m['regularMarketPrice'], zeit=zeit.isoformat(timespec='minutes'), vortag=alt[-1][1] if alt else None, vortag_datum=alt[-1][0] if alt else None)
        except Exception as e: fehler = e; time.sleep(2)
    print(t, 'fehlt:', fehler); return None
neu = {t: hole(t) for t in TICKER}
fx = hole('EURUSD=X', 'USD'); eurusd = fx['kurs'] if fx else None
for t, us in US.items():
    u = hole(us, 'USD') if eurusd else None
    if u and (not neu[t] or datetime.fromisoformat(u['zeit']) > datetime.fromisoformat(neu[t]['zeit'])):
        neu[t] = {**u, 'kurs': u['kurs'] / eurusd, 'vortag': u['vortag'] and u['vortag'] / eurusd, 'ort': 'New York, umgerechnet'}
if len(sys.argv) > 2:
    try: alt = json.load(open(sys.argv[2]))['kurse']
    except Exception: alt = {}
    neu = {t: v or alt.get(t) for t, v in neu.items()}
neu = {t: v for t, v in neu.items() if v}
print(len(neu), 'von', len(TICKER), 'Kursen')
if not neu: raise SystemExit('Kein einziger Kurs, Abbruch: die bisherige Seite bleibt stehen.')
json.dump(dict(geholt=datetime.now(timezone.utc).isoformat(timespec='seconds'), kurse=neu, eurusd=eurusd), open(sys.argv[1], 'w'))
