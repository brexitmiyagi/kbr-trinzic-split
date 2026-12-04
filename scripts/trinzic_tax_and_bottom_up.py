# Two checks on Trinzic's cash conversion, the number the TZIC rating rests on.
#
# 1. Tax. Trinzic's history is carve-out. It sat inside KBR's consolidated federal return, so KBR paid
#    most of its tax. The Form 10 shows current income tax of $59m, $55m and $71m for 2023-25 against
#    $14m, $13m and $13m paid in cash. Standalone, Trinzic pays the whole bill out of operating cash
#    flow, so historical conversion has to be restated with full current tax before it can be compared
#    with management's 2027-29 target, which is after tax.
# 2. A model built from the parts instead of scaling management's target: EBITDA, less the part of
#    adjusted EBITDA that has never turned into cash (measured from the history), capex, cash interest,
#    cash tax at the book rate, working capital on growth, and any standalone cost.
import io, contextlib, os, csv
with contextlib.redirect_stdout(io.StringIO()):
    import trinzic_cash_from_filings as tf, trinzic_cash_conversion as tc, dcf_receivables as dr
    import model as md, sotp, valuation_methods as vm, scenarios_by_half as sb
HERE = os.path.dirname(os.path.abspath(__file__))
g = tf.g; eb = tf.eb
Y = ('fy2023', 'fy2024', 'fy2025')
gap = {y: g('current_income_tax_musd', y) - g('cash_paid_income_taxes_musd', y) for y in Y}
print("current tax vs cash tax ($m):", ", ".join(f"{y[2:]} {g('current_income_tax_musd', y):.0f} vs {g('cash_paid_income_taxes_musd', y):.0f} (gap {gap[y]:.0f})" for y in Y))
ocf = {y: g('ocf_continuing_musd', y) for y in Y}
one = {'fy2023': 0, 'fy2024': -g('pension_funding', 'fy2024'), 'fy2025': -g('unapproved_change_order_resolved_musd', 'fy2025')}
print("\nconversion (operating cash flow / EBITDA), as reported and with full current tax")
rows = []
for y in Y:
    a = ocf[y] / eb[y]; b = (ocf[y] + one[y]) / eb[y]
    a_t = (ocf[y] - gap[y]) / eb[y]; b_t = (ocf[y] + one[y] - gap[y]) / eb[y]
    print(f"  {y[2:]}: reported {a:5.1%} -> {a_t:5.1%};  without one-offs {b:5.1%} -> {b_t:5.1%}")
    rows.append((y, a, a_t, b, b_t))
tot_gap = sum(gap.values())
avg = sum(ocf.values()) / sum(eb.values()); avg_t = (sum(ocf.values()) - tot_gap) / sum(eb.values())
avg = tc.conv; avg_t = (tc.conv * sum(eb.values()) - tot_gap) / sum(eb.values())
print(f"  2023-25 slide average {avg:.1%} -> {avg_t:.1%} with full tax (${tot_gap:.0f}m paid by KBR over three years)")
ltm = 0.849; ltm_t = ltm - gap['fy2025'] / eb['fy2025']
print(f"  LTM {ltm:.1%} -> about {ltm_t:.1%} if the 2025 tax gap ({gap['fy2025']/eb['fy2025']:.1%} of EBITDA) carried on (the nine-month cash tax isn't disclosed)")
print(f"  management's 2027-29 target needs {tc.need:.1%}, after tax")

# What happened to working capital in the clean year
wc = ['accounts_receivable_change', 'contract_assets_change', 'accounts_payable_change', 'contract_liabilities_change', 'accrued_salaries_change', 'other_assets_liabilities_change']
wc25 = sum(g(k, 'fy2025') for k in wc)
print(f"\n2025 working capital lines added {wc25:.0f}m, of which the $128m claim (other assets fell from {g('other_assets_noncurrent_end','fy2024'):.0f}m to {g('other_assets_noncurrent_end','fy2025'):.0f}m); "
      f"without it working capital took {wc25-128:.0f}m. So the clean year wasn't flattered by working capital, only by tax")

# The rating at each restated conversion
print("\nTrinzic cash flow value and one KBR share at restated conversions")
def show(lab, c):
    sh, tzv, tot = tf.rating_at(c)
    print(f"  {lab:38s} {c:5.1%}: TZIC ${tzv:5.2f}, one KBR share ${tot:5.2f} {vm.verdict(tot)}")
    return tzv, tot
v_avg_t = show("2023-25 average, full tax", avg_t)
v_25_t = show("2025 without one-offs, full tax", rows[2][4])
v_ltm_t = show("LTM, full tax (estimate)", ltm_t)

# Bottom-up
print("\nbuilt from the parts, 2027E ($m)")
leak = {}
for y in Y:
    pre = ocf[y] - sum(g(k, y) for k in wc) - g('pension_funding', y) + g('cash_paid_income_taxes_musd', y) + g('cash_paid_for_interest_all_years', y)
    if y == 'fy2023': pre += g('legacy_legal_settlement_musd', y)
    if y == 'fy2025': pre += 0   # the $128m sits in working capital lines, already removed
    leak[y] = (eb[y] - pre) / eb[y]
print("  share of adjusted EBITDA that didn't reach pre-tax, pre-interest, pre-working-capital cash:",
      ", ".join(f"{y[2:]} {leak[y]:.1%}" for y in Y), "(2023 without the $155m legal settlement)")
leak_old = sum(leak[y] * eb[y] for y in Y) / sum(eb.values())
print(f"  (that {leak_old:.1%} measure stripped all working capital lines, which also removed the tax add-back, so it held the tax gap; replaced below)")
with contextlib.redirect_stdout(io.StringIO()):
    import trinzic_cash_bridge as cbr
leak_avg = cbr.leak_avg
leak = {y: v for y, v in zip(Y, (-0.006, 0.160, 0.052))}
TAX = md.TAX; cur_share = sum(g('current_income_tax_musd', y) for y in Y) / sum(g('total_income_tax_provision_musd', y) for y in Y)
nwc_int = (591 + 82 - 379 - 111) / 5120.0     # Oct 2 2026 receivables + contract assets - payables - contract liabilities, over 2026E revenue
def fcfe(year_ebitda, rev, rev_prev, lk, standalone=0.0, drag=0.0):
    e = year_ebitda - standalone
    cash_pre = e * (1 - lk)
    interest = md.tz['int']
    tax = max(0.0, (e - md.tz['da'] * rev / md.tz['rev27'] - interest)) * TAX * cur_share
    capex = 0.008 * rev
    wcap = nwc_int * (rev - rev_prev) + drag * e
    return cash_pre - interest - tax - capex - wcap, dict(cash_pre=cash_pre, interest=interest, tax=tax, capex=capex, wc=wcap)
def bottom_up(lk, standalone=0.0, show_it=False, drag=0.0):
    revs = {2026: 5120.0, 2027: md.tz['rev27']}; ebs = {2027: tc.e[0]}
    revs[2028] = revs[2027] * 1.04; ebs[2028] = tc.e[1]
    revs[2029] = revs[2028] * 1.04; ebs[2029] = tc.e[2]
    for y in (2030, 2031): revs[y] = revs[y - 1] * 1.03; ebs[y] = ebs[y - 1] * 1.03
    f = {}
    for y in range(2027, 2032):
        f[y], parts = fcfe(ebs[y], revs[y], revs[y - 1], lk, standalone, drag)
        if show_it and y == 2027:
            print(f"  EBITDA {ebs[y]:.0f}, less the non-cash part ({lk:.1%}) -> {parts['cash_pre']:.0f}; interest {parts['interest']:.0f}; cash tax {parts['tax']:.0f} "
                  f"({TAX:.1%} book rate x {cur_share:.0%} current); capex {parts['capex']:.0f}; working capital {parts['wc']:.0f}; free cash flow to equity {f[y]:.0f}")
    return dr.value_12m(f, dr.coe_tz) / sotp.TSH, f
v_bu, f_bu = bottom_up(leak_avg, show_it=True)
print(f"  value a TZIC share at {dr.coe_tz:.2%} with working capital flat: ${v_bu:.2f}  (target-scaled at the 2025 rate: $37.23; multiples ${sb.tz_w:.2f})")
capex3 = 0.008 * md.tz['rev27'] * (1 + 1.04 + 1.04 ** 2)
print(f"  operating cash flow after interest 2027-29 about {sum(f_bu[y] for y in (2027, 2028, 2029)) + capex3:.0f}m against management's 'more than $700m'")
for lab, lk in (("non-cash part as 2025 (best year)", leak['fy2025']), ("non-cash part as 2024 (worst)", leak['fy2024'])):
    print(f"  {lab}: ${bottom_up(lk)[0]:.2f}")
for c in (23.0, 45.0):
    print(f"  with ${c:.0f}m of standalone cost: ${bottom_up(leak_avg, c)[0]:.2f}")
tot_bu = v_bu * sotp.RATIO + dr.res[1][5] + sotp.DIV
print(f"one KBR share with Trinzic built from the parts (working capital flat) and post-spin KBR at 84 days: ${tot_bu:.2f} {vm.verdict(tot_bu)} (HOLD needs ${vm.SELL_LINE:.2f})")
with open(os.path.join(HERE, '..', 'results', 'trinzic_tax_restated.csv'), 'w', newline='') as fo:
    w = csv.writer(fo); w.writerow(['year', 'reported', 'reported_full_tax', 'ex_one_offs', 'ex_one_offs_full_tax'])
    for r in rows: w.writerow([r[0]] + [f'{x:.4f}' for x in r[1:]])
