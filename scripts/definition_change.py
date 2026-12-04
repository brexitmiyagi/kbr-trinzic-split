# From Q1 2026 KBR started adding its share of JV interest, tax, D&A and acquisition costs back into adjusted EBITDA,
# without recasting 2025. The 2026 guidance was set on 26 Feb 2026, before the change, and never moved.
from load import rows, kv
G = kv('guidance_2026.csv')
R = rows('ebitda_definition_change.csv')
tot = {}
print(f"{'period':<8}{'seg':<5}{'reported':>9}{'add-back':>9}{'old basis':>10}{'last year':>10}{'reported':>10}{'like-for-like':>14}")
for r in R:
    rep, ab, py = float(r['reported_adj_ebitda']), float(r['jv_addback']), float(r['prior_year_adj_ebitda'])
    print(f"{r['period']:<8}{r['segment']:<5}{rep:>9.0f}{ab:>9.0f}{rep-ab:>10.0f}{py:>10.0f}{rep/py-1:>+10.1%}{(rep-ab)/py-1:>+14.1%}")
    t = tot.setdefault(r['segment'], [0, 0, 0]); t[0] += rep; t[1] += ab; t[2] += py
for s, (rep, ab, py) in tot.items():
    print(f"9M 2026 {s}: reported {rep:.0f} ({rep/py-1:+.1%}), add-back {ab:.0f}, old basis {rep-ab:.0f} ({(rep-ab)/py-1:+.1%}) vs {py:.0f}")
ab9 = tot['KBR'][1]
est25 = G['addback_2025_estimate_bp'] / 1e4 * G['fy2025_revenue']
print(f"\nKBR's own estimate of the 2025 effect: ~{G['addback_2025_estimate_bp']:.0f}bp x {G['fy2025_revenue']:.0f}m = ~{est25:.0f}m for a full year; 9M 2026 actual {ab9:.0f}m ({ab9/(5935)*1e4:.0f}bp of 9M revenue)")
mid = (G['adj_ebitda_guide_low'] + G['adj_ebitda_guide_high']) / 2
fy_ab = ab9 / 3 * 4
print(f"guidance midpoint {mid:.0f}m (+{mid/G['adj_ebitda_fy2025']-1:.1%} on 2025's {G['adj_ebitda_fy2025']:.0f}m as guided); less ~{fy_ab:.0f}m of add-backs = {mid-fy_ab:.0f}m on the February definition ({(mid-fy_ab)/G['adj_ebitda_fy2025']-1:+.1%})")
print(f"guidance low {G['adj_ebitda_guide_low']:.0f}m on the February definition = {G['adj_ebitda_guide_low']-fy_ab:.0f}m")
