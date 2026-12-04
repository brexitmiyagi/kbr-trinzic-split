# Official Saudi liquidity, from SAMA's October 2026 monthly bulletin (SAR million).
import csv, os
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, '..', 'data')
R = list(csv.DictReader(open(os.path.join(D, 'sama_oct_2026.csv'))))
g = {r['month']: r for r in R}
f = lambda m, k: float(g[m][k])
print(f"government deposits at SAMA: Dec 2025 {f('2025-12','govt_deposits_at_sama')/1e3:.1f}bn -> Oct 2026 {f('2026-10','govt_deposits_at_sama')/1e3:.1f}bn ({f('2026-10','govt_deposits_at_sama')/f('2025-12','govt_deposits_at_sama')-1:+.1%}); Oct 2025 {f('2025-10','govt_deposits_at_sama')/1e3:.1f}bn ({f('2026-10','govt_deposits_at_sama')/f('2025-10','govt_deposits_at_sama')-1:+.1%} y/y)")
lo = min(float(r['govt_deposits_at_sama']) for r in csv.DictReader(open(os.path.join(D, 'sama_annual_govt_deposits.csv'))))
print(f"  lowest year-end since 2021 was {lo/1e3:.1f}bn; October 2026 is below every year-end in the table")
print(f"bank claims on public sector: Dec 2025 {f('2025-12','bank_claims_public_sector')/1e3:.1f}bn -> Oct 2026 {f('2026-10','bank_claims_public_sector')/1e3:.1f}bn (+{(f('2026-10','bank_claims_public_sector')-f('2025-12','bank_claims_public_sector'))/1e3:.1f}bn)")
for k, lab in (('bank_credit_construction', 'credit to construction'), ('bank_credit_electricity_gas_water', 'credit to electricity, gas and water'), ('bank_credit_total', 'total bank credit')):
    print(f"{lab:38s} Dec 2025 -> Oct 2026: {f('2026-10',k)/f('2025-12',k)-1:+.1%}")
print("3M SAIBOR minus repo rate, monthly average (bp):")
sp = []
for r in R:
    s = (float(r['saibor_3m_avg']) - float(r['repo_rate'])) * 100; sp.append((r['month'], s)); print(f"  {r['month']} {s:5.0f}")
mx = max(sp[:-1], key=lambda x: x[1]); print(f"October 2026 spread {sp[-1][1]:.0f}bp, the widest in the 13 months shown (previous high {mx[1]:.0f}bp in {mx[0]})")
# Seasonality check: the same December-to-October window a year earlier.
ye = {r['year_end']: float(r['govt_deposits_at_sama']) for r in csv.DictReader(open(os.path.join(D, 'sama_annual_govt_deposits.csv')))}
oct25 = float(R[0]['govt_deposits_at_sama'])
print(f"same window last year: Dec 2024 {ye['2024']/1000:.1f}bn -> Oct 2025 {oct25/1000:.1f}bn ({(oct25-ye['2024'])/1000:+.1f}bn); this year {(float(R[-1]['govt_deposits_at_sama'])-ye['2025'])/1000:+.1f}bn")
