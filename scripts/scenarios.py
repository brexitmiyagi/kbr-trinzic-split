# Bull, base and bear, with what would have to happen for each, and the cost of equity sensitivity.
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import valuation_methods as vm, consistent_basis as cb, sotp
from load import M
P = vm.PRICE
bull = vm.method_A(9.5, 10.0)                       # market accepts KBR's definition, Trinzic re-rates toward Leidos, LNG income extended
base = vm.method_C()                                # JVs valued separately, 8.5x both halves
bear = vm.method_C(7.5, 7.5, lng=0.0, tr=cb.tr27_c * 0.95)   # recompete losses cost 5% of Trinzic EBITDA, no LNG in 2027, Gulf-style multiple
S = [('Bull', 0.25, bull, "Street keeps KBR's EBITDA definition; Trinzic trades like Leidos (9.5x); post-spin KBR at 10x; KZJV wins the Plaquemines expansion"),
     ('Base', 0.50, base, "JVs valued on their own; 8.5x both halves; LNG leftover $43m at 1x"),
     ('Bear', 0.25, bear, "Trinzic loses 5% of EBITDA on 2027-28 recompetes; no LNG income in 2027; 7.5x both halves")]
ev = sum(p * v for _, p, v, _ in S)
for n, p, v, why in S:
    print(f"{n:5s} {p:.0%}  ${v:6.2f}  {v/P-1:+6.1%}  {why}")
print(f"probability-weighted value ${ev:.2f} ({ev/P-1:+.1%})")
rf = M['dgs10_2026_12_02'] / 100; erp0 = M['damodaran_implied_erp_2026_12_01'] / 100
print("\ncost of equity sensitivity (rating on the probability-weighted value)")
for beta_lab, beta in (('raw 0.71', M['kbr_beta_24m']), ('Blume 0.81', 0.67 * M['kbr_beta_24m'] + 0.33), ('1.00', 1.0)):
    for d in (-0.005, 0.0, 0.005):
        coe = rf + beta * (erp0 + d); r = ev / P - 1
        rating = 'SELL' if r <= coe - 0.05 else ('BUY' if r >= coe + 0.05 else 'HOLD')
        print(f"  beta {beta_lab:10s} ERP {100*(erp0+d):.2f}%: CoE {coe:.2%}, SELL line {coe-0.05:+.2%} -> {rating}")
import csv, os
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'results', 'scenarios.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['case', 'probability', 'value', 'return', 'what_has_to_happen'])
    for n, p, v, why in S: w.writerow([n, p, f'{v:.2f}', f'{v/P-1:.4f}', why])
    w.writerow(['Probability-weighted', 1.0, f'{ev:.2f}', f'{ev/P-1:.4f}', ''])
