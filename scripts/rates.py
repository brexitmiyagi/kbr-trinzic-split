# The curve and Trinzic's floating debt.
from load import rows, T
c = {r['series']: float(r['value']) for r in rows('curve_2026_12_02.csv')}
fl = T['tla_musd'] + T['tlb_musd']; tot = fl + T['notes_musd']
print(f"curve Dec 2: 3m {c['DGS3MO']}%, 2y {c['DGS2']}%, 10y {c['DGS10']}%, 30y {c['DGS30']}%, SOFR {c['SOFR']}%")
print(f"Trinzic floating debt {fl:.0f}m of {tot:.0f}m = {fl/tot:.0%}")
print(f"each 1 point on SOFR = {fl/100:.1f}m a year of interest")
gap = c['DGS2'] - c['SOFR']
print(f"2-year minus SOFR = {gap:.2f} points; if SOFR moved to the 2-year, +{fl*gap/100:.1f}m a year")
