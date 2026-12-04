# Is the receivables build a Gulf thing or a KBR thing. Six contractors, from their own filings.
# Days = balance / (period revenue annualised) x 365. Half-year periods use the half's revenue x 2.
# Comparing a December balance with a June one flatters the rise when the first half is the quieter
# half, so Tecnicas Reunidas also gets a June-on-June line.
import csv, os
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, '..', 'data')
mult = {'half': 2, 'quarter': 4}
rows = list(csv.DictReader(open(os.path.join(D, 'contractor_cross_section.csv'))))
out = []
for r in rows:
    s, e = float(r['start_value']), float(r['end_value'])
    if r['period_type'] in mult:
        m = mult[r['period_type']]
        d0 = s / (float(r['revenue_start']) * m) * 365; d1 = e / (float(r['revenue_end']) * m) * 365
        dd = f"{d0:5.0f} -> {d1:5.0f} days ({d1-d0:+.0f})"
    elif r['period_type'] == 'half-yoy-rev':
        dd = f"revenue {float(r['revenue_end'])/float(r['revenue_start'])-1:+.1%} y/y; balances {e/s-1:+.1%}"; d0 = d1 = None
    else:
        dd = "about 64 -> 94 days (+30), from the kbr-trinzic-split repo"; d0, d1 = 64, 94
    print(f"{r['company']:34s} {r['start_date']} {s:8.1f} -> {r['end_date']} {e:8.1f} ({e/s-1:+.0%}); {dd}; ME: {r['me_exposure']}")
    out.append([r['company'], s, e, e / s - 1, d0, d1])
for r in csv.DictReader(open(os.path.join(D, 'worley_dso.csv'))):
    print(f"{'Worley':34s} DSO {r['date']}: {r['dso_days']} days")
with open(os.path.join(HERE, '..', 'results', 'cross_section.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['company', 'start', 'end', 'change', 'days_start', 'days_end']); w.writerows(out)
