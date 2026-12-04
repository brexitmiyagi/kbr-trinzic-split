# Two things a sceptic would push on. (1) The peer sets are mine and KBR's. So: what one KBR share is
# worth if you swap in other reasonable peer choices for each half. (2) Trinzic's DCF uses
# management's "more than $700m" operating cash flow target. So: the DCF at 80% and 60% of it.
import io, contextlib, csv, os
with contextlib.redirect_stdout(io.StringIO()):
    import split_valuation as sv, valuation_methods as vm, dcf_receivables as dr, sotp, model as md
HERE = os.path.dirname(os.path.abspath(__file__))
P = vm.PRICE
print("(1) peer choice, value of one KBR share (multiples)")
rc_cases = (("KBR's slide 60 midpoints (base)", {}), ("all of post-spin KBR at Fluor's 8.2x", dict(adv_mult=8.22, del_mult=8.22)),
            ("all of post-spin KBR at Jacobs' 13.0x", dict(adv_mult=13.04, del_mult=13.04)))
tz_cases = (("Trinzic 8.1x (Amentum)", 8.13), ("8.5x (base)", 8.5), ("9.4x (V2X)", 9.35), ("9.5x (Leidos)", 9.51), ("12.5x (gov services median)", 12.53))
rows = []
print(f"{'':40s}" + ''.join(f"{t[0][:22]:>24s}" for t in tz_cases))
for lab, kw in rc_cases:
    vals = [sv.value(tm=tm, **kw)[0] for _, tm in tz_cases]
    rows.append([lab] + vals)
    print(f"{lab:40s}" + ''.join(f"{v:>16.2f} {vm.verdict(v):>6s} " for v in vals))
print("\n(2) Trinzic DCF if it misses management's cash flow target (own discount rate)")
base = md.tz['fcf']
for share in (1.0, 0.8, 0.6):
    f = {y: v * share for y, v in dr.tzf.items()}
    tz = dr.value_12m(f, dr.coe_tz) / sotp.TSH
    tot = tz * sotp.RATIO + dr.res[1][5] + sotp.DIV
    imp28 = dr.implied_return(f, 28 * sotp.TSH)
    print(f"  {share:.0%} of target: FCF 2027E {base*share:.0f}m, Trinzic DCF ${tz:.2f} (multiples ${sv.tps:.2f}); total ${tot:.2f} {vm.verdict(tot)}; return at TZIC $28 {imp28:.1%} vs its {dr.coe_tz:.2%} cost")
with open(os.path.join(HERE, '..', 'results', 'peer_sensitivity.csv'), 'w', newline='') as fo:
    w = csv.writer(fo); w.writerow(['post_spin_kbr_case'] + [t[0] for t in tz_cases])
    for r in rows: w.writerow([r[0]] + [f'{x:.2f}' for x in r[1:]])
