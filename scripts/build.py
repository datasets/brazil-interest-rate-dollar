#!/usr/bin/env python3
"""Brazil's policy rate (Selic) and the price of a dollar in reais, daily, from Banco Central do Brasil.

python3 scripts/build.py            fetch, save in archive/, build data/
python3 scripts/build.py --offline  rebuild from archive/
"""
import csv, datetime, gzip, json, sys, time, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
URL = 'https://api.bcb.gov.br/dados/serie/bcdata.sgs.{s}/dados?formato=json&dataInicial=01/01/{a}&dataFinal=31/12/{b}'   # at most ten years at a time
SERIES = {'dollar': 1, 'selic': 432}
live = '--offline' not in sys.argv; today = datetime.date.today(); day = datetime.date.fromisoformat
def get(s, a, b):
    req = urllib.request.Request(URL.format(s=s, a=a, b=b), headers={'User-Agent': 'DataHub (+https://datahub.io)'})
    for i in range(5):
        try: j = json.loads(urllib.request.urlopen(req, timeout=120).read()); assert isinstance(j, list) and j, str(j)[:200]; return j
        except (OSError, ValueError, AssertionError):
            if i == 4: raise
            time.sleep(10 * (i + 1))
D = {}
for name, s in SERIES.items():
    f = ROOT / 'archive' / f'sgs-{s}.json.gz'
    if live:
        rows = [r for a in range(1994, today.year + (today.month > 1), 10) for r in get(s, a, min(a + 9, today.year))]
        f.write_bytes(gzip.compress(json.dumps(rows, separators=(',', ':')).encode(), 9, mtime=0))
    D[name] = {}
    for r in json.loads(gzip.decompress(f.read_bytes())):
        d = '-'.join(reversed(r['data'].split('/'))); assert d not in D[name], ('repeated day', d); D[name][d] = float(r['valor'])
usd = {d: v for d, v in D['dollar'].items() if d >= '1994-07-01'}   # the real began on 1 July 1994
ds = sorted(usd); newest = ds[-1]
assert len(ds) >= 8153 and ds[0] == '1994-07-01' and all((day(b) - day(a)).days <= 6 for a, b in zip(ds, ds[1:])), ('short file or hole', len(ds))
assert all(.5 < v < 20 for v in usd.values()) and all(.85 < usd[b] / usd[a] < 1.18 for a, b in zip(ds, ds[1:])), 'dollar: value or jump'
if live: assert (today - day(newest)).days <= 8, ('source has stopped', newest)
selic = D['selic']; sd = sorted(selic)   # every calendar day, and ahead to the next meeting
assert sd[0] == '1999-03-05' and sd[-1] >= newest and all((day(b) - day(a)).days == 1 for a, b in zip(sd, sd[1:])), 'policy rate: a day is missing'
assert all(0 <= v < 60 for v in selic.values()) and all(abs(selic[b] - selic[a]) <= 4 for a, b in zip(sd, sd[1:]) if a >= '2000'), 'policy rate: value or jump'
rows = [dict(date=d, dollar_brl=f'{usd[d]:.4f}', selic_pct=f'{selic[d]:.2f}' if d in selic else '') for d in ds]
steps, last = [], None
for d in sd:
    if d > newest: break
    if selic[d] != last: steps.append(dict(from_date=d, selic_pct=f'{selic[d]:.2f}', change=f'{selic[d] - last:.2f}' if last is not None else '')); last = selic[d]
assert len(steps) >= 162, len(steps)
f = ROOT / 'data' / 'daily.csv'
if f.exists(): assert all(r['selic_pct'] == '' or float(r['selic_pct']) == selic[r['date']] for r in csv.DictReader(open(f))), 'a published policy rate has changed'
def write(name, new, key, slack):
    f = ROOT / 'data' / name; old = {r[key]: r for r in csv.DictReader(open(f))} if f.exists() else {}; now = {r[key]: r for r in new}
    assert not set(old) - set(now) and sum(old[k] != now[k] for k in old) <= slack, ('published rows gone or rewritten', name)
    with open(f, 'w', newline='') as h: w = csv.DictWriter(h, list(new[0]), lineterminator='\n'); w.writeheader(); w.writerows(new)
write('daily.csv', rows, 'date', 2); write('selic-changes.csv', steps, 'from_date', 0)
print(len(rows), rows[-1], '| changes', len(steps), steps[-1])
