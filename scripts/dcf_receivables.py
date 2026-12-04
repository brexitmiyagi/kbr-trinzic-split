# A second method: discounted free cash flow to equity for both halves, run three ways for where
# post-spin KBR's receivables settle. Multiples hide this, because the gap between the cases is
# cash, not EBITDA. Two outputs:
#   1. value at my 8.79% cost of equity (12-month value, so the 2027 cash counts in full)
#   2. the return each half's cash flows imply at today's prices, for a range of TZIC prices
# Post-spin KBR: revenue and EBITDA from model.py for 2027E-2028E (+10% a year, KBR's target), then
#   +5% to 2031 at the 2028E margin (no LNG), 2.5% after. D&A and capex scale with revenue. Interest on
#   about $400m of debt after the stake swap. Receivables go from $709m at Oct 2 to 64, 84 or 94 days of
#   revenue by end-2027 and stay at that many days. 84 days is where model.py's working capital lands.
# Trinzic: its own target of more than $700m of operating cash flow over 2027-29, a third a year less
#   capex (model.py), +4% in 2028, +3% to 2031, 2.5% after.
# Discount rates: from pure-play peers (peer_betas.py), energy and projects for post-spin KBR,
#   government services for Trinzic. For comparison it also prints the rates you get by relevering
#   KBR's own blended beta, which flatters post-spin KBR.
import io, contextlib, csv, os
with contextlib.redirect_stdout(io.StringIO()):
    import model as md, valuation_methods as vm, split_valuation as sv, sotp, peer_betas as pb
from load import M, Q
HERE = os.path.dirname(os.path.abspath(__file__))
COE = vm.coe; TAX = vm.TAX; SH, TSH = sotp.SH, sotp.TSH; P = vm.PRICE
G_TERM = 0.025; REC_NOW = 709.0
rc = md.rc
rev = {2027: rc['rev27'], 2028: rc['rev28']}
for y in (2029, 2030, 2031): rev[y] = rev[y - 1] * 1.05
m28 = rc['ebitda28'] / rc['rev28']
ebitda = {2027: rc['ebitda27'], 2028: rc['ebitda28']}
for y in (2029, 2030, 2031): ebitda[y] = rev[y] * m28
def fcf_path(days):
    out = {}; rec_prev = REC_NOW
    for y in range(2027, 2032):
        da = rc['da'] * rev[y] / rev[2027]
        ni = (ebitda[y] - da - rc['int']) * (1 - TAX)
        rec = rev[y] * days / 365
        out[y] = ni + da - 0.01 * rev[y] - (rec - rec_prev); rec_prev = rec
    return out
tzf = {2027: md.tz['fcf']}; tzf[2028] = tzf[2027] * 1.04
for y in (2029, 2030, 2031): tzf[y] = tzf[y - 1] * 1.03
def value_12m(f, rate):                         # value at end-2027, 2027 cash in hand
    tv = f[2031] * (1 + G_TERM) / (rate - G_TERM)
    return f[2027] + sum(f[y] / (1 + rate) ** (y - 2027) for y in range(2028, 2032)) + tv / (1 + rate) ** 4
def pv_today(f, rate):
    tv = f[2031] * (1 + G_TERM) / (rate - G_TERM)
    return sum(f[y] / (1 + rate) ** (y - 2026) for y in range(2027, 2032)) + tv / (1 + rate) ** 5
def implied_return(f, price_total):
    lo, hi = 0.03, 0.40
    for _ in range(100):
        mid = (lo + hi) / 2
        if pv_today(f, mid) > price_total: lo = mid
        else: hi = mid
    return mid
# relevered discount rates
erp = M['damodaran_implied_erp_2026_12_01'] / 100; rf = M['dgs10_2026_12_02'] / 100
beta = 0.67 * M['kbr_beta_24m'] + 0.33
de_kbr = Q['net_debt_2026_10_02'] / (P * SH)
bu = beta / (1 + (1 - TAX) * de_kbr)
tz_eq = sv.tps * TSH; rc_eq = sv.rps * SH
coe_tz = rf + bu * (1 + (1 - TAX) * sotp.TR_ND / tz_eq) * erp
rc_nd = rc_eq and (sv.ev - rc_eq)
coe_rc = rf + bu * (1 + (1 - TAX) * rc_nd / rc_eq) * erp
print(f"KBR's own beta {beta:.2f} relevered: Trinzic {coe_tz:.2%}, post-spin KBR {coe_rc:.2%} (comparison only)")
coe_tz_kbr, coe_rc_kbr = coe_tz, coe_rc
coe_tz, coe_rc = pb.COE_TZ, pb.COE_RC
print(f"pure-play peers (used): Trinzic {coe_tz:.2%}, post-spin KBR {coe_rc:.2%}; whole company {COE:.2%}")
print("\npost-spin KBR, value a share at 12 months")
res = []
for lab, days in (('back to 64 days', 64), ('settles at 84 days', 84), ('stays at 94 days', 94)):
    f = fcf_path(days)
    a = value_12m(f, coe_rc_kbr) / SH; b = value_12m(f, coe_rc) / SH
    res.append((lab, days, f[2027], f[2028], a, b))
    print(f"  {lab:20s}: FCF 2027E {f[2027]:4.0f}m, 2028E {f[2028]:4.0f}m; DCF ${b:5.2f} at {coe_rc:.2%} (${a:5.2f} at KBR's {coe_rc_kbr:.2%}; multiples ${sv.rps:.2f})")
tz_a = value_12m(tzf, coe_tz_kbr) / TSH; tz_b = value_12m(tzf, coe_tz) / TSH
print(f"Trinzic: FCF 2027E {tzf[2027]:.0f}m; DCF ${tz_b:.2f} at {coe_tz:.2%} (${tz_a:.2f} at KBR's {coe_tz_kbr:.2%}; multiples ${sv.tps:.2f})")
tot = tz_b * sotp.RATIO + res[1][5] + sotp.DIV
for k, lab in ((0, '64 days'), (2, '94 days')):
    t2 = tz_b * sotp.RATIO + res[k][5] + sotp.DIV; print(f"DCF total, pure-play rates, {lab}: ${t2:.2f} {vm.verdict(t2)}")
print(f"DCF total for one KBR share, pure-play rates, 84 days: ${tot:.2f} ({tot/P-1:+.1%}) {vm.verdict(tot)}")
print(f"FCF yield at my multiple values: Trinzic {tzf[2027]/tz_eq:.1%}; post-spin KBR 2028E (no LNG, 84 days) {fcf_path(84)[2028]/rc_eq:.1%}")
print("\nreturn implied by today's prices (TZIC price, implied post-spin KBR price)")
grid = []
for t in (24, 26, 28, 30, 32):
    imp = P - sotp.DIV - t / 2
    it = implied_return(tzf, t * TSH)
    ir = [implied_return(fcf_path(dd), imp * SH) for dd in (64, 84, 94)]
    ex_t = it - coe_tz; ex_r = ir[1] - coe_rc
    grid.append((t, imp, it, *ir, ex_t, ex_r))
    print(f"  TZIC ${t}: implied KBR ${imp:.2f}; Trinzic {it:.1%} ({ex_t:+.1%} over its cost), post-spin KBR {ir[0]:.1%} / {ir[1]:.1%} / {ir[2]:.1%} at 64/84/94 days ({ex_r:+.1%} over its cost at 84)")
with open(os.path.join(HERE, '..', 'results', 'dcf_receivables.csv'), 'w', newline='') as fo:
    w = csv.writer(fo); w.writerow(['case', 'days', 'fcf_2027', 'fcf_2028', 'value_at_kbr_relevered_rate', 'value_at_pure_play_rate'])
    for x in res: w.writerow([x[0], x[1], f'{x[2]:.1f}', f'{x[3]:.1f}', f'{x[4]:.2f}', f'{x[5]:.2f}'])
    w.writerow(['trinzic', '', f'{tzf[2027]:.1f}', f'{tzf[2028]:.1f}', f'{tz_a:.2f}', f'{tz_b:.2f}'])
    w.writerow(['total_own_rates_84', '', '', '', '', f'{tot:.2f}'])
with open(os.path.join(HERE, '..', 'results', 'implied_returns.csv'), 'w', newline='') as fo:
    w = csv.writer(fo); w.writerow(['tzic', 'implied_kbr', 'tz_return', 'kbr_64', 'kbr_84', 'kbr_94', 'tz_excess', 'kbr_excess_84'])
    for g in grid: w.writerow([g[0]] + [f'{x:.4f}' for x in g[1:]])
