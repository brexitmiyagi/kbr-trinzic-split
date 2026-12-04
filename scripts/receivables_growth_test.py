# Is post-spin KBR's receivables build a bigger business or slower payment?
# Run-rate test: hold days of revenue at January's level and grow revenue to Q3 2026's pace.
# Whatever is left over is slower collection. Revenue is on KBR's 2026 segment basis: FY2025 STS
# from Investor Day ($2,525m) less the recast nine months ($1,858m) gives Q4 2025 at $667m.
import csv, os
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, '..', 'data')
q = {r['quarter']: r for r in csv.DictReader(open(os.path.join(D, 'sts_by_region_quarterly.csv')))}
rs = {r['item']: r for r in csv.DictReader(open(os.path.join(D, 'receivables_split.csv')))}
h = {r['year']: r for r in csv.DictReader(open(os.path.join(D, 'sts_history.csv')))}
nine25 = sum(float(q[k]['sts_revenue']) for k in ('Q1 2025', 'Q2 2025', 'Q3 2025'))
q4_25 = float(h['2025']['sts_revenue_musd']) - nine25
q3_26 = float(q['Q3 2026']['sts_revenue'])
ar_jan = float(rs['kbr_unbilled']['jan_2_2026']) + float(rs['kbr_trade_and_other']['jan_2_2026']) - float(rs['trinzic_unbilled']['jan_2_2026']) - float(rs['trinzic_trade_and_other']['jan_2_2026'])
ar_oct = float(rs['kbr_unbilled']['oct_2_2026']) + float(rs['kbr_trade_and_other']['oct_2_2026']) - float(rs['trinzic_unbilled']['oct_2_2026']) - float(rs['trinzic_trade_and_other']['oct_2_2026'])
billed_jan = float(rs['kbr_trade_and_other']['jan_2_2026']) - float(rs['trinzic_trade_and_other']['jan_2_2026'])
billed_oct = float(rs['kbr_trade_and_other']['oct_2_2026']) - float(rs['trinzic_trade_and_other']['oct_2_2026'])
d_jan = ar_jan / (q4_25 * 4) * 365; d_oct = ar_oct / (q3_26 * 4) * 365
growth_only = ar_jan * q3_26 / q4_25
print(f"STS revenue Q4 2025 {q4_25:.0f}m -> Q3 2026 {q3_26:.0f}m ({q3_26/q4_25-1:+.1%})")
print(f"post-spin KBR receivables {ar_jan:.0f}m -> {ar_oct:.0f}m ({ar_oct/ar_jan-1:+.1%}); billed {billed_jan:.0f}m -> {billed_oct:.0f}m ({billed_oct/billed_jan-1:+.1%})")
print(f"days on quarterly run-rate revenue: {d_jan:.0f} -> {d_oct:.0f}")
print(f"if days had stayed at {d_jan:.0f}, receivables would be {growth_only:.0f}m: growth explains {growth_only-ar_jan:.0f}m of the {ar_oct-ar_jan:.0f}m build, slower collection the other {ar_oct-growth_only:.0f}m")
me25, me26 = float(q['Q3 2025']['sts_middle_east']), float(q['Q3 2026']['sts_middle_east'])
print(f"Middle East STS revenue Q3 2025 {me25:.0f}m -> Q3 2026 {me26:.0f}m ({me26/me25-1:+.0%}); rest of STS {float(q['Q3 2025']['sts_revenue'])-me25:.0f}m -> {q3_26-me26:.0f}m")
# if all the slower collection sits in the Middle East, what does that do to Middle East days?
rest_ar = (q3_26 - me26) * 4 * d_jan / 365
me_ar = ar_oct - rest_ar
print(f"if the rest of STS stayed at {d_jan:.0f} days, Middle East receivables are about {me_ar:.0f}m, {me_ar/(me26*4)*365:.0f} days of Middle East revenue")

# A second basis that avoids Q4 seasonality and the mixed Q4 figure: January's receivables against the
# full-year 2025 run-rate (Investor Day $2,525m), grown to Q3 2026's pace.
fy25 = float(h['2025']['sts_revenue_musd'])
d_jan2 = ar_jan / fy25 * 365
growth2 = ar_jan * q3_26 * 4 / fy25
print(f"on full-year 2025 revenue: January {d_jan2:.0f} days; growth explains {growth2-ar_jan:.0f}m, slower collection {ar_oct-growth2:.0f}m")
