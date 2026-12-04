# Trinzic's first bond: what it paid over Treasuries on pricing day. The notes mature in 2035, about
# nine years out, so I interpolate between the 7- and 10-year yields. The release doesn't give the issue
# price, so this assumes par. No secondary trades had printed when I wrote this (they settled Dec 4).
import csv, os
HERE = os.path.dirname(os.path.abspath(__file__))
v = {r['item']: r['value'] for r in csv.DictReader(open(os.path.join(HERE, '..', 'data', 'trinzic_notes.csv')))}
u7, u10 = float(v['ust7_2026_11_19_pct']), float(v['ust10_2026_11_19_pct'])
ust9 = u7 + (u10 - u7) * 2 / 3
print(f"9-year Treasury on Nov 19 2026 about {ust9:.2f}%; coupon {v['coupon_pct']}%; spread at par about {float(v['coupon_pct']) - ust9:.2f} points")
