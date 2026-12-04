# One-page estimates for both halves, 2026E-2028E, on the same EBITDA basis I value them on (KBR's
# adjusted EBITDA without the 2026 joint venture add-back), plus 12-month price targets. A target is the
# midpoint of the multiples and cash flow values; the rating uses the more cautious of the two.
import io, contextlib, csv, os
with contextlib.redirect_stdout(io.StringIO()):
    import model as md, dcf_receivables as dr, trinzic_tax_and_bottom_up as bu, trinzic_cash_bridge as cb
    import scenarios_by_half as sb, consistent_basis as cbs, sotp
HERE = os.path.dirname(os.path.abspath(__file__))
v_tz, f_tz = bu.bottom_up(cb.leak_avg, drag=cb.drag_core)
f_rc = dr.fcf_path(84)
tz26_ebitda = 375 + 112 - 12        # trinzic_2027.py: 9M 375 + Q4 at the Q3 rate, less about 12m of add-back
rc26_ebitda = 233 + 143             # model.py: post-spin core without the add-back + LNG
T = [("Trinzic", "Revenue", 5120.0, md.tz['rev27'], md.tz['rev28']),
     ("Trinzic", "Adjusted EBITDA (no JV add-back)", tz26_ebitda, md.tz['ebitda27'], md.tz['ebitda28']),
     ("Trinzic", "EPS before amortization ($)", None, md.tz['ceps27'] * 1, md.tz['ceps28']),
     ("Trinzic", "Free cash flow to equity", None, f_tz[2027], f_tz[2028]),
     ("Post-spin KBR", "Revenue", cbs.R['sts_revenue_2026e_musd'], md.rc['rev27'], md.rc['rev28']),
     ("Post-spin KBR", "Adjusted EBITDA (no JV add-back)", rc26_ebitda, md.rc['ebitda27'], md.rc['ebitda28']),
     ("Post-spin KBR", "EPS before amortization ($)", None, md.rc['ceps27'], md.rc['ceps28']),
     ("Post-spin KBR", "Free cash flow to equity (84 days)", None, f_rc[2027], f_rc[2028])]
rows = []
for h, item, a, b, c in T:
    fmt = (lambda x: f"{x:.2f}") if 'EPS' in item else (lambda x: f"{x:,.0f}")
    cells = [fmt(x) if x is not None else '' for x in (a, b, c)]
    rows.append([h, item] + cells)
    print(f"{h:14s} {item:36s} " + "  ".join(f"{x:>8s}" for x in cells))
tz_t = (sb.tz_w + v_tz) / 2; rc_t = (sb.rc_w + dr.res[1][5]) / 2
print(f"\n12-month targets: TZIC ${tz_t:.2f} (multiples ${sb.tz_w:.2f}, cash flow ${v_tz:.2f}); post-spin KBR ${rc_t:.2f} (multiples ${sb.rc_w:.2f}, cash flow ${dr.res[1][5]:.2f})")
print(f"together, one KBR share (one post-spin KBR share plus half a TZIC share): ${rc_t + 0.5 * tz_t:.2f}")
print("Trinzic EPS per TZIC share; post-spin KBR EPS per KBR share; $m otherwise. 2026E EPS and FCF left blank: the halves report as one company until Jan 4")
with open(os.path.join(HERE, '..', 'results', 'estimates_table.csv'), 'w', newline='') as fo:
    w = csv.writer(fo); w.writerow(['half', 'item', '2026E', '2027E', '2028E']); w.writerows(rows)
