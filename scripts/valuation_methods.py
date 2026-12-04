# Four ways to put a value on one KBR share, so the rating doesn't rest on one choice.
#  A. KBR's own EBITDA definition (with the JV add-back), 8.5x both halves.
#  B. Add-back stripped from both halves, 8.5x.                             
#  C. Joint ventures valued on their own: KBR's operations on EV/EBITDA (8.5x), equity-method
#     earnings taxed at KBR's rate and put on a P/E (12x), LNG leftover at 1x.  [the base case]
#  D. Proportionate: KBR's definition, less KBR's share of joint venture debt, which isn't
#     disclosed. I bound it with the add-back: if 25% / 50% / 75% of it is interest at the
#     8.73% BRIS pays on its term loan, KBR's share of JV debt is about $175m / $350m / $525m.
import os, csv
from load import M, Q, T, R, kv
import sotp, consistent_basis as cb
HERE = os.path.dirname(os.path.abspath(__file__))
E = kv('equity_earnings_2026.csv')
PRICE = M['kbr_price_2026_12_04_1215et']; SH = sotp.SH; TSH = sotp.TSH; DIV = sotp.DIV
TAX = E['effective_tax_rate_9m_2026_pct'] / 100
coe = M['dgs10_2026_12_02'] / 100 + (0.67 * M['kbr_beta_24m'] + 0.33) * M['damodaran_implied_erp_2026_12_01'] / 100
SELL_LINE = PRICE * (1 + coe - 0.05); BUY_LINE = PRICE * (1 + coe + 0.05)

# equity-method earnings, 2026E with Q4 at the Q3 rate, LNG per the CFO
sts_eq26 = E['sts_equity_earnings_9m_2026_musd'] + E['sts_equity_earnings_q3_2026_musd']
lng26 = E['lng_contribution_9m_2026_musd'] + E['lng_contribution_q4_2026_mid_musd']
sts_nonlng_eq = (E['sts_equity_earnings_9m_2026_musd'] - E['lng_contribution_9m_2026_musd']) / 3 * 4
mts_eq = E['mts_equity_earnings_9m_2026_musd'] + E['mts_equity_earnings_q3_2026_musd']
print(f"STS equity earnings 2026E ~{sts_eq26:.0f}m; LNG ~{lng26:.0f}m per the CFO; non-LNG STS JVs ~{sts_nonlng_eq:.0f}m a year (9M {E['sts_equity_earnings_9m_2026_musd']-E['lng_contribution_9m_2026_musd']:.0f}m)")
print(f"MTS (Trinzic) equity earnings ~{mts_eq:.0f}m a year (Aspire Defence and others)")

def tz_equity(tm, tr_ebitda, jv=0.0):
    teq = tm * tr_ebitda + jv - sotp.TR_ND
    return teq

def total(tz_teq, rc_ev, extra_debt_rc=0.0, extra_debt_tz=0.0):
    tz_teq = tz_teq - extra_debt_tz
    stake = tz_teq * T['max_retained_pct'] / 100 * (1 - sotp.EXD)
    nd = Q['net_debt_2026_10_02'] + sotp.TR_CASH - T['internal_cash_distribution_musd'] - stake + extra_debt_rc
    tps = tz_teq / TSH; rps = (rc_ev - nd) / SH
    return tps * sotp.RATIO + rps + DIV, tps, rps

def method_A(tm=8.5, rm=8.5):
    return sotp.value(tm, rm)[2]
def method_B(tm=8.5, rm=8.5):
    return cb.value(tm, rm)[2]
def method_C(tm=8.5, rm=8.5, pe=12.0, core=None, tr=None, lng=None):
    core = cb.core27_c if core is None else core
    tr = cb.tr27_c if tr is None else tr
    lng = sotp.rc['lng_2027e'] if lng is None else lng
    rc_ops = core - sts_nonlng_eq; tz_ops = tr - mts_eq
    rc_ev = rm * rc_ops + pe * sts_nonlng_eq * (1 - TAX) + lng
    tz_teq = tm * tz_ops + pe * mts_eq * (1 - TAX) - sotp.TR_ND
    return total(tz_teq, rc_ev)[0]
def method_D(share_interest, tm=8.5, rm=8.5):
    addback = cb.sts26 + cb.mts26
    jv_debt = share_interest * addback / (E['bris_term_loan_rate_pct'] / 100)
    rc_debt = jv_debt * cb.sts26 / addback; tz_debt = jv_debt * cb.mts26 / addback
    rc_ev = rm * sotp.rc['core_2027e_mine'] + sotp.rc['lng_2027e']
    tz_teq = tm * sotp.TR27 - sotp.TR_ND
    return total(tz_teq, rc_ev, rc_debt, tz_debt)[0], jv_debt

def verdict(v):
    return 'SELL' if v <= SELL_LINE else ('BUY' if v >= BUY_LINE else 'HOLD')

print(f"\ncost of equity {coe:.2%}; at ${PRICE:.2f} a value under ${SELL_LINE:.2f} is a SELL, over ${BUY_LINE:.2f} a BUY")
rows = []
for name, v in (('A KBR definition, 8.5x', method_A()), ('B add-back stripped, 8.5x', method_B()), ('C JVs valued separately (base)', method_C())):
    rows.append((name, v)); print(f"{name:34s} ${v:6.2f}  {v/PRICE-1:+6.1%}  {verdict(v)}")
for s in (0.25, 0.5, 0.75):
    v, d = method_D(s); rows.append((f'D proportionate, JV debt ~${d:.0f}m', v))
    print(f"D proportionate, {int(s*100)}% interest (JV debt ~{d:.0f}m) ${v:6.2f}  {v/PRICE-1:+6.1%}  {verdict(v)}")
print("\nmethod C at other P/Es on JV earnings:", ', '.join(f"{pe:.0f}x ${method_C(pe=pe):.2f}" for pe in (9, 12, 15, 18)))
print("\nmultiple grid, method C (rows post-spin KBR, cols Trinzic)")
tms = [7.5, 8.0, 8.5, 9.0, 9.5]; rms = [7.5, 8.0, 8.5, 9.0, 9.5, 10.0]
print('       ' + ''.join(f'{t:>8.1f}x' for t in tms))
grid = []
for rm in rms:
    vals = [method_C(t, rm) for t in tms]; grid.append([rm] + vals)
    print(f'{rm:>6.1f}x' + ''.join(f'{v:>9.2f}' for v in vals))
print("\nmultiple grid, method D at 50% (rows post-spin KBR, cols Trinzic)")
for rm in rms:
    print(f'{rm:>6.1f}x' + ''.join(f'{method_D(0.5, t, rm)[0]:>9.2f}' for t in tms))
cells = [v for r in grid for v in r[1:]]
print(f"\nmethod C grid: {sum(v <= SELL_LINE for v in cells)} of {len(cells)} cells are SELL, {sum(SELL_LINE < v < BUY_LINE for v in cells)} HOLD")
needed = next(rm/10 for rm in range(60, 160) if method_C(8.5, rm/10) >= PRICE)
print(f"method C: the price needs post-spin KBR at about {needed:.1f}x with Trinzic at 8.5x")
base = method_C()
with open(os.path.join(HERE, '..', 'results', 'valuation_methods.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['method', 'value_per_kbr_share', 'return_vs_price', 'rating'])
    for n, v in rows: w.writerow([n, f'{v:.2f}', f'{v/PRICE-1:.4f}', verdict(v)])
with open(os.path.join(HERE, '..', 'results', 'method_c_grid.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['remainco_multiple'] + [f'trinzic_{t}x' for t in tms])
    for r in grid: w.writerow([r[0]] + [f'{v:.2f}' for v in r[1:]])

# how much JV debt flips method A (KBR's definition) to a SELL
lo, hi = 0.0, 1.0
for _ in range(60):
    mid = (lo + hi) / 2
    if method_D(mid)[0] <= SELL_LINE: hi = mid
    else: lo = mid
print(f"method A becomes a SELL once KBR's share of JV debt passes about ${method_D(hi)[1]:.0f}m")
