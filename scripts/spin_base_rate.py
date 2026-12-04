# Five US spin-offs where the parent kept a stake and sold or swapped it later. For each, the spun-off
# company's total return minus the parent's, over 6 and 12 months, measured two ways: from the first
# regular-way close, and from the first stake disposal. Daily closes adjusted for dividends.
# Small sample, picked because the dates are in the filings. Not a study, a sanity check.
import csv, os, datetime as dt, statistics
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, '..', 'data')
def px(sym):
    return {dt.date.fromisoformat(r['date']): float(r['adj_close']) for r in csv.DictReader(open(os.path.join(D, 'spin_cases', sym + '.csv')))}
def on_or_after(S, d):
    for _ in range(10):
        if d in S: return d
        d += dt.timedelta(1)
    raise KeyError(d)
def rel(spin, parent, start, months):
    a = on_or_after(spin, start); b = on_or_after(spin, start + dt.timedelta(days=int(30.44 * months)))
    return (spin[b] / spin[a] - 1) - (parent[b] / parent[a] - 1)
out = {k: [] for k in ('first6', 'first12', 'disp6', 'disp12')}
rows = []
for c in csv.DictReader(open(os.path.join(D, 'spin_cases.csv'))):
    s, p = px(c['spinco']), px(c['parent'])
    f = dt.date.fromisoformat(c['first_regular_way']); d = dt.date.fromisoformat(c['first_stake_disposal'])
    v = (rel(s, p, f, 6), rel(s, p, f, 12), rel(s, p, d, 6), rel(s, p, d, 12))
    for k, x in zip(out, v): out[k].append(x)
    rows.append((c['spinco'], c['parent'], *v))
    print(f"{c['spinco']:5s} vs {c['parent']:4s}: from first close {v[0]:+6.1%} (6m) {v[1]:+6.1%} (12m); from disposal {v[2]:+6.1%} (6m) {v[3]:+6.1%} (12m)")
for k, lab in (('first6', 'first close, 6m'), ('first12', 'first close, 12m'), ('disp6', 'disposal, 6m'), ('disp12', 'disposal, 12m')):
    xs = out[k]; print(f"median {lab:17s} {statistics.median(xs):+6.1%}; spin-off ahead in {sum(x > 0 for x in xs)} of {len(xs)}")
with open(os.path.join(HERE, '..', 'results', 'spin_base_rate.csv'), 'w', newline='') as fo:
    w = csv.writer(fo); w.writerow(['spinco', 'parent', 'first6', 'first12', 'disp6', 'disp12'])
    for r in rows: w.writerow([r[0], r[1]] + [f'{x:.4f}' for x in r[2:]])
# GE spun off GE Vernova in April 2024, inside the GE HealthCare disposal window, so GE's own re-rating
# swamps that case. Medians without it:
ex = [r for r in rows if r[0] != 'GEHC']
for i, lab in ((2, 'first close, 6m'), (3, 'first close, 12m'), (4, 'disposal, 6m'), (5, 'disposal, 12m')):
    xs = [r[i] for r in ex]; print(f"without GE: median {lab:17s} {statistics.median(xs):+6.1%}; spin-off ahead in {sum(x > 0 for x in xs)} of {len(xs)}")
