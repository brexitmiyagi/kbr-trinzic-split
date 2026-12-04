# Eleven spin-offs: how much of its current tax each one paid in cash in its last carve-out year (inside
# the parent's tax group) and in its first full standalone year, from each company's own 10-K data
# (SEC XBRL). Where operating income and D&A are tagged, the carve-out tax gap is also shown as points of
# EBITDA (operating income + D&A): how much the carve-out cash flow flattered conversion.
# Standalone year is the first full fiscal year after the spin (Vontier: 2022, as 2021 cash tax isn't tagged;
# Kyndryl: the year to March 2023, current tax = foreign 236 + state 2, federal current isn't tagged that year).
# Carve-out years are the last full year before the spin where cash tax is disclosed; for Vontier,
# Kyndryl, Embecta and Organon that year is mostly but not entirely pre-spin.
# I don't compare operating cash flow conversion before and after directly: impairments, divestiture
# gains and restructurings move operating income too much in these years for a clean read. The tax line
# is the mechanical piece.
import csv, os, statistics as st
HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, '..', 'data', 'spinco_tax_study.csv'))))
f = lambda r, k: float(r[k]) if r[k] not in ('', None) else None
pre, post, pts = [], [], []
print(f"{'spin-off':14s} {'carve-out yr':12s} cash/current   gap, pts of EBITDA   {'standalone yr':13s} cash/current")
for r in rows:
    a, b = f(r, 'carveout_cash_tax_musd') / f(r, 'carveout_current_tax_musd'), f(r, 'standalone_cash_tax_musd') / f(r, 'standalone_current_tax_musd')
    e = f(r, 'carveout_oi_plus_da_musd')
    gap = (f(r, 'carveout_current_tax_musd') - f(r, 'carveout_cash_tax_musd')) / e if e else None
    pre.append(a); post.append(b)
    if gap is not None and gap > 0: pts.append(gap)
    print(f"{r['company']:14s} {r['carveout_year_end']:12s} {a:8.0%}       {('%.1f' % (gap*100)) if gap is not None else 'n/a':>8s}            {r['standalone_year_end']:13s} {b:8.0%}")
print(f"\nmedian cash tax as a share of current tax: {st.median(pre):.0%} in the carve-out year, {st.median(post):.0%} in the first full standalone year")
low = [r['company'] for r, a in zip(rows, pre) if a < 0.6]
print(f"carve-outs that paid under 60% of current tax in cash: {len(low)} of {len(rows)} ({', '.join(low)})")
print(f"carve-out tax gap as points of EBITDA, {len(pts)} companies with the data: median {st.median(pts)*100:.1f}, range {min(pts)*100:.1f} to {max(pts)*100:.1f}")
tz = (71 - 13) / 480
print(f"Trinzic 2025: {13/71:.0%} of current tax paid in cash; gap {tz*100:.1f} points of operating income + D&A ($480m)")
