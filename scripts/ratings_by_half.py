# A rating for each half on its own, because the KBR rating stops meaning anything on January 4.
# Same rule as for KBR: HOLD if my 12-month value gives a return within 5 points of that half's own
# cost of equity, BUY above, SELL below. Two methods per half (multiples weighted across bull, base
# and bear; cash flow at its central case). If the two methods land on different ratings I publish
# the less extreme one. There are no TZIC prices yet, so each rating is a price band, and post-spin
# KBR's price is what KBR's price implies at a given TZIC price. Dividends of the two halves aren't
# set, so they're left out.
import io, contextlib, os, csv
with contextlib.redirect_stdout(io.StringIO()):
    import scenarios_by_half as sb, dcf_receivables as dr, trinzic_cash_from_filings as tf, sotp, valuation_methods as vm
HERE = os.path.dirname(os.path.abspath(__file__))
P, DIV, R = vm.PRICE, sotp.DIV, sotp.RATIO
conv25 = (tf.g('ocf_continuing_musd', 'fy2025') - 128) / tf.eb['fy2025']
with contextlib.redirect_stdout(io.StringIO()):
    import trinzic_tax_and_bottom_up as bu, trinzic_cash_bridge as cbr
# Trinzic built from the parts with full cash tax, the 2023-25 non-cash share and working capital at its
# 2024-25 pace without the factoring unwind and the 2025 Aspire repayment (trinzic_cash_bridge.py, sensitivity_grid.py)
tz_cf = bu.bottom_up(cbr.leak_avg, drag=cbr.drag_core)[0]
rc_cf = {lab: b for lab, days, f27, f28, a, b in dr.res}
halves = {
    'Trinzic': dict(coe=dr.coe_tz, mult=sb.tz_w, cf=tz_cf, cf_lab='cash flow built from the parts, full tax'),
    'post-spin KBR': dict(coe=dr.coe_rc, mult=sb.rc_w, cf=dr.res[1][5], cf_lab=f'cash flow, receivables settle at {dr.res[1][1]} days'),
}
def bands(v, coe):
    return v / (1 + coe + 0.05), v / (1 + coe - 0.05)   # BUY below first, SELL above second
def rate(p, v, coe):
    b, s = bands(v, coe)
    return 'BUY' if p < b else 'SELL' if p > s else 'HOLD'
def combine(a, b):
    if a == b: return a
    return 'HOLD'
rows = []
for name, h in halves.items():
    print(f"{name}: cost of equity {h['coe']:.2%}")
    for lab, v in (('multiples, weighted', h['mult']), (h['cf_lab'], h['cf'])):
        b, s = bands(v, h['coe'])
        print(f"  {lab:45s} value ${v:5.2f}: BUY below ${b:5.2f}, SELL above ${s:5.2f}")
        rows.append([name, lab, f'{v:.2f}', f'{b:.2f}', f'{s:.2f}'])
    bm, sm = bands(h['mult'], h['coe']); bc, sc = bands(h['cf'], h['coe'])
    print(f"  published: BUY below ${min(bm, bc):.2f} (both methods), SELL above ${max(sm, sc):.2f} (both methods), HOLD in between")
# extra case for post-spin KBR: receivables go back to 64 days
v64 = rc_cf['back to 64 days']
print(f"  if post-spin KBR's receivables go back to 64 days, cash flow value ${v64:.2f}, SELL line ${bands(v64, dr.coe_rc)[1]:.2f}")
print(f"  at that SELL line, post-spin KBR turns HOLD once TZIC trades above about ${(P - DIV - bands(v64, dr.coe_rc)[1]) / R:.2f}")
print("\nat KBR's close, the TZIC price sets post-spin KBR's implied price")
print("TZIC    Trinzic (mult / cf -> published)        implied post-spin KBR   post-spin KBR (mult / cf -> published)")
tz, rc = halves['Trinzic'], halves['post-spin KBR']
for p in (24, 26, 28, 30, 32, 34):
    ip = P - DIV - R * p
    t1, t2 = rate(p, tz['mult'], tz['coe']), rate(p, tz['cf'], tz['coe'])
    r1, r2 = rate(ip, rc['mult'], rc['coe']), rate(ip, rc['cf'], rc['coe'])
    print(f"${p:<5} {t1:4s} / {t2:4s} -> {combine(t1, t2):4s}                    ${ip:5.2f}               {r1:4s} / {r2:4s} -> {combine(r1, r2)}")
# TZIC price above which post-spin KBR stops being a SELL on both methods
sell_rc = min(bands(rc['mult'], rc['coe'])[1], bands(rc['cf'], rc['coe'])[1])
sell_rc_hi = max(bands(rc['mult'], rc['coe'])[1], bands(rc['cf'], rc['coe'])[1])
print(f"post-spin KBR is a SELL on both methods while its implied price is above ${sell_rc_hi:.2f}, i.e. TZIC under ${(P - DIV - sell_rc_hi)/R:.2f}")
print(f"it's a SELL on at least one method while the implied price is above ${sell_rc:.2f}, i.e. TZIC under ${(P - DIV - sell_rc)/R:.2f}")
with open(os.path.join(HERE, '..', 'results', 'ratings_by_half.csv'), 'w', newline='') as fo:
    w = csv.writer(fo); w.writerow(['half', 'method', 'value', 'buy_below', 'sell_above']); w.writerows(rows)
# Trinzic's band if it carries standalone costs its history doesn't show (standalone_costs.py bound)
for cost in (23.0, 45.0, 93.0):
    v = bu.bottom_up(cbr.leak_avg, cost, drag=cbr.drag_core)[0]
    b, s_ = bands(v, dr.coe_tz)
    print(f"Trinzic carrying ${cost:.0f}m a year of standalone cost: cash flow value ${v:.2f}; "
          f"published BUY below ${min(b, bands(sb.tz_w, dr.coe_tz)[0]):.2f}, SELL above ${max(s_, bands(sb.tz_w, dr.coe_tz)[1]):.2f}")
with contextlib.redirect_stdout(io.StringIO()):
    import split_valuation as sv
print(f"post-spin KBR on multiples if the advisory slice earns 20%: ${sv.value(adv_margin=0.20)[2]:.2f} (base ${sv.rps:.2f})")
