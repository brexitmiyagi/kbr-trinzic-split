# Who gets TZIC shares they may not want. Two sources:
#   13F filings (Nasdaq's institutional holdings table, as of Sep 30 2026 for most filers). Vanguard shows
#   up twice (an old 12/31/2025 filing plus its newer advisers), so filings dated before June 30 2026 are dropped.
#   ETF holdings (etfbeacon.com), grouped by what each fund is built to own.
# Every KBR share becomes half a TZIC share. The retained KBR stake is the benchmark.
import csv, os
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, '..', 'data')
STAKE = 78719717 - 63054493
rows = [r for r in csv.DictReader(open(os.path.join(D, 'kbr_13f_holders_2026_09_30.csv')))]
def recent(r):
    m, d, y = r['report_date'].split('/'); return (int(y), int(m)) >= (2026, 6)
rows = [r for r in rows if recent(r)]
passive = ('Blackrock', 'Vanguard', 'State Street', 'Geode', 'Northern Trust', 'Charles Schwab Investment', 'Dimensional', 'Norges', 'Van Eck', 'First Trust')
event = ('Gotham', 'Omega', 'Engine Capital', 'Citadel', 'Point72', 'Invenomic', 'Millennium', 'Balyasny', 'Two Sigma', 'Renaissance', 'D. E. Shaw', 'Jane Street', 'Squarepoint', 'Qube', 'Marshall Wace', 'Arrowstreet', 'Aqr')
tot = sum(int(r['shares']) for r in rows)
def bucket(name):
    n = name.lower()
    if any(p.lower() in n for p in passive): return 'index and systematic houses'
    if any(e.lower() in n for e in event): return 'hedge funds and quant'
    return 'everyone else (mostly active managers and banks)'
agg = {}
for r in rows: agg[bucket(r['ownerName'] if 'ownerName' in r else r['holder'])] = agg.get(bucket(r['holder']), 0) + int(r['shares'])
print(f"13F filers since mid-2026: {len(rows)}, {tot/1e6:.1f}m KBR shares (KBR has 126.1m; 13F double-counts some lent shares)")
for k, v in sorted(agg.items(), key=lambda x: -x[1]):
    print(f"  {k:48s} {v/1e6:5.1f}m KBR -> {v/2e6:4.1f}m TZIC")
top = sorted(rows, key=lambda r: -int(r['shares']))[0]
print(f"largest single holder: {top['holder']} {int(top['shares'])/1e6:.1f}m KBR ({int(top['shares'])/126.108987e6:.0%} of KBR)")
print(f"\nETFs by mandate (KBR shares -> TZIC shares they receive), against KBR's retained {STAKE/1e6:.2f}m TZIC")
for r in csv.DictReader(open(os.path.join(D, 'kbr_etf_holders_by_mandate.csv'))):
    k = int(r['kbr_shares']); print(f"  {r['mandate']:38s} {k/1e6:5.2f}m KBR -> {k/2e6:5.2f}m TZIC ({k/2/STAKE:5.1%} of the stake)")
