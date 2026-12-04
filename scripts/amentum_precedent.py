# The one clean precedent: Jacobs spun off Amentum in September 2024, kept a stake and swapped it
# for its own debt in March 2025. What happened to the spun-off half against the parent, measured
# from the first regular-way close and from the stake exchange. Daily closes adjusted for dividends.
# One case, and Amentum was also merging at the same time, so this is an example, not a base rate.
import csv, os, datetime as dt
HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, '..', 'data', 'amtm_j_daily.csv'))))
S = {dt.date.fromisoformat(r['date']): (float(r['amtm_adj']), float(r['j_adj']), float(r['amtm_close'])) for r in rows}
def on_or_after(d):
    while d not in S: d += dt.timedelta(1)
    return d
def leg(start, months):
    a = on_or_after(start); b = on_or_after(start + dt.timedelta(days=int(30.44 * months)))
    am = S[b][0] / S[a][0] - 1; j = S[b][1] / S[a][1] - 1
    return a, b, am, j
out = []
for lab, start in (('from first regular-way close', dt.date(2024, 9, 30)), ('from the stake exchange', dt.date(2025, 3, 10))):
    for m in (6, 12):
        a, b, am, j = leg(start, m)
        out.append((lab, m, a, b, am, j))
        print(f"{lab:30s} {m:2d} months ({a} to {b}): Amentum {am:+.1%}, Jacobs {j:+.1%}, Amentum minus Jacobs {am-j:+.1%}")
first = S[on_or_after(dt.date(2024, 9, 30))][2]; low = min(v[2] for d, v in S.items() if d <= dt.date(2025, 6, 30))
print(f"Amentum first regular-way close ${first:.2f}; low before July 2025 ${low:.2f} ({low/first-1:.0%})")
with open(os.path.join(HERE, '..', 'results', 'amentum_precedent.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['start', 'months', 'from', 'to', 'amentum', 'jacobs', 'spread'])
    for lab, m, a, b, am, j in out: w.writerow([lab, m, a, b, f'{am:.4f}', f'{j:.4f}', f'{am-j:.4f}'])
