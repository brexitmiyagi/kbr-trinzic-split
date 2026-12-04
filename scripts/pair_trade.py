# The relative call, priced. KBR's price today pays for one post-spin KBR share plus half a Trinzic
# share (and the December dividend), so any price for Trinzic implies a price for the rest:
#     implied post-spin KBR = KBR price - dividend - 0.5 x TZIC price
# My post-spin KBR value moves with TZIC too, because KBR's 19.9% stake gets swapped for debt at
# the market price (less the 17.5% discount Jacobs took on Amentum). So both sides are recomputed
# at each TZIC price. The pair (long TZIC, short post-spin KBR) is on when the gap between the two
# expected returns, less a year of borrow on the short leg, is at least 10 points, the same width as
# the band in my rating rule.
import io, contextlib, csv, os
with contextlib.redirect_stdout(io.StringIO()):
    import split_valuation as sv, valuation_methods as vm, sotp
from load import Q, T
HERE = os.path.dirname(os.path.abspath(__file__))
P, DIV, SH, TSH = vm.PRICE, sotp.DIV, sotp.SH, sotp.TSH
TZ_VALUE = sv.tps                      # my Trinzic value a share
RETAINED = TSH * T['max_retained_pct'] / 100
BORROW = 0.0041                        # IBKR fee to borrow KBR, Dec 3 2026 (data/kbr_borrow_fee.csv)
def rc_value_at(tzic):
    stake = tzic * RETAINED * (1 - sotp.EXD)
    nd = Q['net_debt_2026_10_02'] + sotp.TR_CASH - T['internal_cash_distribution_musd'] - stake
    return (sv.ev - nd) / SH
def row(tzic):
    implied = P - DIV - 0.5 * tzic
    rcv = rc_value_at(tzic)
    up_t = TZ_VALUE / tzic - 1; up_r = rcv / implied - 1
    return implied, rcv, up_t, up_r, up_t - up_r - BORROW
def solve(target):
    lo, hi = 10.0, 60.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if row(mid)[4] > target: lo = mid
        else: hi = mid
    return mid
on, flat = solve(0.10), solve(0.0)
print(f"KBR ${P:.2f}, my Trinzic value ${TZ_VALUE:.2f}; retained stake {RETAINED:.2f}m shares")
print(f"{'TZIC':>6} {'implied KBR':>12} {'my KBR':>7} {'TZIC up':>8} {'KBR up':>7} {'gap':>7}")
rows = []
for t in (22, 24, 26, 28, 30, 32, 34):
    implied, rcv, ut, ur, gap = row(t); rows.append((t, implied, rcv, ut, ur, gap))
    print(f"{t:6.2f} {implied:12.2f} {rcv:7.2f} {ut:+8.1%} {ur:+7.1%} {gap:+7.1%}")
print(f"pair is on (gap >= 10 points) while TZIC is under ${on:.2f}; the gap is zero at ${flat:.2f}")
print(f"at TZIC ${on:.2f}: implied post-spin KBR ${row(on)[0]:.2f}, my value ${row(on)[1]:.2f}")
with open(os.path.join(HERE, '..', 'results', 'pair_trade.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['tzic', 'implied_post_spin_kbr', 'my_post_spin_kbr', 'tzic_upside', 'kbr_upside', 'gap'])
    for r in rows: w.writerow([r[0]] + [f'{x:.4f}' for x in r[1:]])
    w.writerow(['on_below', f'{on:.4f}', '', '', '', '']); w.writerow(['flat_at', f'{flat:.4f}', '', '', '', ''])
