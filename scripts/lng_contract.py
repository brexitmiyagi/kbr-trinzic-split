# The Plaquemines contract read from Venture Global's side.
# VG's quarterly spend on the plant against KBR's STS equity earnings, where KZJV lands.
# STS equity earnings also include BRIS and the other STS joint ventures, so the KZJV share is smaller than the total.
import csv, os
HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, '..', 'data', 'plaquemines_capex_vs_sts_equity.csv'))))
out = []
print('quarter  VG capex  STS equity  equity per $ of VG capex')
for r in rows:
    c, e = float(r['vg_plaquemines_capex_musd']), float(r['kbr_sts_equity_earnings_musd'])
    out.append({'quarter': r['quarter'], 'vg_capex': c, 'sts_equity': e, 'ratio_pct': round(100 * e / c, 1)})
    print(f"{r['quarter']}  {c:8.0f}  {e:10.0f}  {100*e/c:6.1f}%")

def tot(qs, k):
    return sum(x[k] for x in out if x['quarter'] in qs)
q9_25 = ['2025Q1', '2025Q2', '2025Q3']; q9_26 = ['2026Q1', '2026Q2', '2026Q3']
c25, c26 = tot(q9_25, 'vg_capex'), tot(q9_26, 'vg_capex')
e25, e26 = tot(q9_25, 'sts_equity'), tot(q9_26, 'sts_equity')
assert c25 == 4783 and c26 == 814 and e25 == 140 and e26 == 130
print(f"\n9M VG Plaquemines capex: {c25:.0f} -> {c26:.0f} ({100*(c26/c25-1):.0f}%)")
print(f"9M KBR STS equity earnings: {e25:.0f} -> {e26:.0f} ({100*(e26/e25-1):.0f}%)")
print(f"STS equity earnings per $ of VG spend: {100*e25/c25:.1f}% -> {100*e26/c26:.1f}%")
lng = 115  # CFO on the Q3 2026 call, LNG contributions year to date
print(f"CFO's LNG contribution $115m as a share of 9M 2026 VG spend: {100*lng/c26:.1f}%")
print(f"Q4 2024 -> Q3 2025 STS equity earnings: {out[1]['sts_equity']:.0f} -> {out[4]['sts_equity']:.0f}")
lng27 = 43; shares = 126.1
print(f"If the $43m of 2027 LNG goes to zero at 1x: {lng27/shares:.2f} dollars a KBR share")
os.makedirs(os.path.join(HERE, '..', 'results'), exist_ok=True)
with open(os.path.join(HERE, '..', 'results', 'lng_contract.csv'), 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
