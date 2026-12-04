# The rating across the inputs that matter, instead of one number. Trinzic built from its parts with
# full cash tax, varying (rows) how much working capital takes each year as a share of EBITDA and
# (columns) how much of adjusted EBITDA never reaches cash. Post-spin KBR at 84 days of receivables,
# at the peer cost of equity (10.15%) and at KBR's own beta (7.95%). One KBR share = half a TZIC share +
# one post-spin KBR share + the dividend. HOLD band printed below, at the price in data/market_2026_12_03.csv.
import io, contextlib, csv, os
with contextlib.redirect_stdout(io.StringIO()):
    import trinzic_tax_and_bottom_up as bu, trinzic_cash_bridge as cb, dcf_receivables as dr, sotp, valuation_methods as vm, scenarios_by_half as sb
HERE = os.path.dirname(os.path.abspath(__file__))
drags = [("none", 0.0), ("2024-25, no factoring or Aspire", cb.drag_core), ("2024-25, no factoring", cb.drag_2425), ("2023-25 average", cb.drag_all)]
leaks = [("best year (2025)", 0.052), ("2023-25 average", cb.leak_avg), ("worst year (2024)", 0.160)]
rc_peer, rc_own = dr.res[1][5], dr.res[1][4]
rows = []
for rate_lab, rc in (("post-spin KBR at peer 10.15%", rc_peer), ("post-spin KBR at KBR's own 7.95%", rc_own)):
    print(f"\n{rate_lab} (${rc:.2f}); cells: TZIC value / one KBR share / rating")
    print(" " * 30 + "".join(f"{l[0]:>28s}" for l in leaks))
    for dl, d in drags:
        line = f"{dl+f' ({d:.1%})':30s}"
        for ll, lk in leaks:
            v = bu.bottom_up(lk, drag=d)[0]
            tot = v * sotp.RATIO + rc + sotp.DIV
            line += f"{'$%.2f / $%.2f %s' % (v, tot, vm.verdict(tot)):>28s}"
            rows.append([rate_lab, dl, round(d, 4), ll, round(lk, 4), round(v, 2), round(tot, 2), vm.verdict(tot)])
        print(line)
cen = bu.bottom_up(cb.leak_avg, drag=cb.drag_core)[0]
print(f"\ncentral case (average non-cash share, 2024-25 working capital without the factoring unwind and the Aspire repayment): TZIC ${cen:.2f}, one KBR share ${cen*sotp.RATIO+rc_peer+sotp.DIV:.2f}")
print(f"multiples: TZIC ${sb.tz_w:.2f}, one KBR share $37.30")
with open(os.path.join(HERE, '..', 'results', 'sensitivity_grid.csv'), 'w', newline='') as fo:
    w = csv.writer(fo); w.writerow(['post_spin_rate', 'wc_case', 'wc_drag', 'noncash_case', 'noncash_share', 'tzic_value', 'kbr_value', 'rating']); w.writerows(rows)
