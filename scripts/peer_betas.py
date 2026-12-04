# Discount rates from companies that only do what each half does, instead of KBR's blended beta.
#   Betas: 104 weekly returns to early December 2026 against each company's home index
#   (S&P 500, ASX 200, CAC 40, FTSE MIB), Blume-adjusted (0.67 x raw + 0.33).
#   Check: the same method gives KBR 0.73 raw, against Seeking Alpha's 0.71.
#   Unlevered at net debt / market cap, net cash floored at zero (I don't let cash make a beta bigger),
#   then the median relevered at each half's net debt / equity at my values.
import csv, os, statistics, io, contextlib, datetime as dt
with contextlib.redirect_stdout(io.StringIO()):
    import split_valuation as sv, valuation_methods as vm, sotp
from load import M
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, '..', 'data')
TAX = vm.TAX; RF = M['dgs10_2026_12_02'] / 100; ERP = M['damodaran_implied_erp_2026_12_01'] / 100
def series(sym):
    f = os.path.join(D, 'weekly_prices', sym.replace('^', 'idx_') + '.csv')
    rows = list(csv.DictReader(open(f)))
    return {dt.date.fromisoformat(r['week_of']).isocalendar()[:2]: float(r['adj_close']) for r in rows}
def beta(sym, idx, weeks=104):
    a, i = series(sym), series(idx)
    keys = sorted(set(a) & set(i))[-(weeks + 1):]
    ra = [a[keys[k]] / a[keys[k - 1]] - 1 for k in range(1, len(keys))]
    ri = [i[keys[k]] / i[keys[k - 1]] - 1 for k in range(1, len(keys))]
    return statistics.covariance(ra, ri) / statistics.variance(ri)
lev = {r['ticker']: r for r in csv.DictReader(open(os.path.join(D, 'peer_leverage_2026_12_04.csv')))}
def unlever(sym, idx):
    b = 0.67 * beta(sym, idx) + 0.33
    r = lev[sym]; nd = max(0.0, float(r['total_debt']) - float(r['total_cash'])) / float(r['market_cap'])
    return b, nd, b / (1 + (1 - TAX) * nd)
groups = {
    'energy and projects (for post-spin KBR)': [('FLR', '^GSPC'), ('WOR.AX', '^AXJO'), ('TE.PA', '^FCHI'), ('MAIRE.MI', 'FTSEMIB.MI')],
    'government services (for Trinzic)': [('LDOS', '^GSPC'), ('SAIC', '^GSPC'), ('CACI', '^GSPC'), ('BAH', '^GSPC'), ('VVX', '^GSPC'), ('AMTM', '^GSPC')],
}
med = {}
print(f"KBR check: raw 2-year weekly beta {beta('KBR', '^GSPC'):.2f} (Seeking Alpha 24-month: 0.71)")
for g, members in groups.items():
    print(f"\n{g}")
    us = []
    for s, i in members:
        b, nd, bu = unlever(s, i); us.append(bu)
        print(f"  {s:9s} Blume beta {b:4.2f}, net debt/market cap {nd:4.2f}, unlevered {bu:4.2f}")
    med[g] = statistics.median(us); print(f"  median unlevered {med[g]:.2f}")
rc_de = (sv.ev - sv.rps * sotp.SH) / (sv.rps * sotp.SH)
tz_de = sotp.TR_ND / (sv.tps * sotp.TSH)
b_rc = med['energy and projects (for post-spin KBR)'] * (1 + (1 - TAX) * rc_de)
b_tz = med['government services (for Trinzic)'] * (1 + (1 - TAX) * tz_de)
COE_RC = RF + b_rc * ERP; COE_TZ = RF + b_tz * ERP
print(f"\npost-spin KBR: relevered beta {b_rc:.2f} at net debt/equity {rc_de:.2f}, cost of equity {COE_RC:.2%}")
print(f"Trinzic: relevered beta {b_tz:.2f} at net debt/equity {tz_de:.2f}, cost of equity {COE_TZ:.2%}")
with open(os.path.join(HERE, '..', 'results', 'peer_betas.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['half', 'beta', 'cost_of_equity'])
    w.writerow(['post_spin_kbr', f'{b_rc:.4f}', f'{COE_RC:.4f}']); w.writerow(['trinzic', f'{b_tz:.4f}', f'{COE_TZ:.4f}'])
