# Bull, base and bear for each half on its own, with rough odds, plus three checks a reader will ask for:
# (1) what cash conversion puts KBR back at HOLD, (2) what the price already pays for post-spin KBR's
# advisory and technology slice, (3) the Street's targets against mine.
# Odds are my judgement, not a model output. Trinzic 25/50/25. Post-spin KBR 20/50/30, tilted to the
# bear case because of the Gulf receivables and the LNG income ending in 2027.
import io, contextlib, os, csv
with contextlib.redirect_stdout(io.StringIO()):
    import split_valuation as sv, valuation_methods as vm, sotp, dcf_receivables as dr, trinzic_cash_conversion as tc
    import consistent_basis as cb
from load import M, T
HERE = os.path.dirname(os.path.abspath(__file__))
P, DIV, R = vm.PRICE, sotp.DIV, sotp.RATIO
tz = {'bull': sv.value(tm=9.5)[1], 'base': sv.tps, 'bear': sv.value(tm=7.5, tr=cb.tr27_c * 0.95)[1]}
rc = {'bull': sv.value(adv_mult=14.9, adv_margin=0.20)[2], 'base': sv.rps, 'bear': sv.value(adv_mult=9.2, del_mult=6.0, lng=0.0)[2]}
wt = {'bull': 0.25, 'base': 0.50, 'bear': 0.25}; wr = {'bull': 0.20, 'base': 0.50, 'bear': 0.30}
tz_w = sum(tz[k] * wt[k] for k in tz); rc_w = sum(rc[k] * wr[k] for k in rc)
print("Trinzic (per TZIC share)   bull 9.5x (Leidos) ${:.2f} @25%, base 8.5x ${:.2f} @50%, bear 7.5x and EBITDA -5% ${:.2f} @25% -> weighted ${:.2f}".format(tz['bull'], tz['base'], tz['bear'], tz_w))
print("post-spin KBR (per share)  bull advisory 14.9x at 20% margin ${:.2f} @20%, base ${:.2f} @50%, bear advisory 9.2x, rest 6.0x, no LNG ${:.2f} @30% -> weighted ${:.2f}".format(rc['bull'], rc['base'], rc['bear'], rc_w))
tot = tz_w * R + rc_w + DIV
print(f"probability-weighted value of one KBR share ${tot:.2f} ({tot/P-1:+.1%}) {vm.verdict(tot)}; HOLD needs ${vm.SELL_LINE:.2f}")
print(f"expected return at my base ${sv.v:.2f}: {sv.v/P-1:.1%} a year, against the 10-year at {M['dgs10_2026_12_02']:.2f}%")
# (1) conversion that gets back to HOLD
lo, hi = 0.5, 1.2
for _ in range(60):
    s = (lo + hi) / 2
    f = {y: v * s for y, v in dr.tzf.items()}
    t = dr.value_12m(f, dr.coe_tz) / sotp.TSH * R + dr.res[1][5] + DIV
    if t < vm.SELL_LINE: lo = s
    else: hi = s
conv_hold = (s * T['target_cum_ocf_2027_29_musd'] + tc.interest_after_tax) / sum(tc.e)
print(f"cash conversion that puts KBR at HOLD: {conv_hold:.1%} ({s:.0%} of the target); history {tc.conv:.1%}; target needs {tc.need:.1%}")
# (2) what the price pays for post-spin KBR's advisory slice
for tzp in (sv.tps, 28.0):
    implied = P - DIV - R * tzp
    lo, hi = 0.0, 40.0
    for _ in range(60):
        m = (lo + hi) / 2
        if sv.value(adv_mult=m)[2] < implied: lo = m
        else: hi = m
    print(f"at TZIC ${tzp:.2f} the price implies post-spin KBR ${implied:.2f}, which pays {m:.1f}x for the advisory and technology slice (KBR's slide range 9.2x to 14.9x, my base 12.05x)")
# (3) the Street
print(f"Street: {M['wallst_avg_target']:.2f} average target (low {M['wallst_low_target']:.2f}, high {M['wallst_high_target']:.2f}, 8 analysts); {M['wallst_avg_target']/P-1:+.0%} from ${P:.2f}; my value ${sv.v:.2f}")
with open(os.path.join(HERE, '..', 'results', 'scenarios_by_half.csv'), 'w', newline='') as fo:
    w = csv.writer(fo); w.writerow(['half', 'case', 'value', 'odds'])
    for k in tz: w.writerow(['Trinzic', k, f'{tz[k]:.2f}', wt[k]])
    for k in rc: w.writerow(['post-spin KBR', k, f'{rc[k]:.2f}', wr[k]])
