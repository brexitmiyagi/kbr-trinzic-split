# The one time KBR reported its technology business on its own: the Technology Solutions segment,
# 2018-2020 (licensing, proprietary equipment and catalysts, basic engineering). Segment EBITDA is
# gross profit less segment SG&A plus segment D&A, then less a share of unallocated corporate SG&A
# in proportion to revenue. Then: what that history says about my 18% margin on the 30% slice.
import csv, os, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import split_valuation as sv, valuation_methods as vm
HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, '..', 'data', 'technology_segment_2018_2020.csv'))))
ms = []; revs = []
for r in rows:
    rev = float(r['ts_revenue']); seg = float(r['ts_gross_profit']) - float(r['ts_sga']) + float(r['ts_da'])
    corp = float(r['other_sga']) * rev / float(r['total_revenue'])
    m1 = seg / rev; m2 = (seg - corp) / rev; ms.append(m2); revs.append(rev)
    print(f"{r['year']}: revenue {rev:.0f}m, segment EBITDA {seg:.0f}m ({m1:.1%}), after a revenue share of corporate SG&A {m2:.1%}")
tm = sum(ms) / len(ms); trev = sum(revs) / len(revs)
print(f"average 2018-2020: revenue {trev:.0f}m, EBITDA margin after corporate {tm:.1%}")
slice_rev = sv.ADV_SHARE * sv.rev27; slice_e = sv.adv
adv_rev = slice_rev - trev
implied_adv = (slice_e - tm * trev) / adv_rev
print(f"\nmy slice: {slice_rev:.0f}m of revenue at 18% = {slice_e:.0f}m. If technology is still about {trev:.0f}m at {tm:.1%},")
print(f"  my 18% implies {implied_adv:.1%} on the other {adv_rev:.0f}m of advisory and consulting (KBR's advisory peers: high teens)")
for adv_m in (0.14, 0.17, 0.19):
    m = (tm * trev + adv_m * adv_rev) / slice_rev
    v = sv.value(adv_margin=m)[0]
    print(f"  advisory at {adv_m:.0%}: slice margin {m:.1%}, value ${v:.2f} {vm.verdict(v)}")
lo, hi = 0.10, 0.30
for _ in range(60):
    mid = (lo + hi) / 2
    if sv.value(adv_margin=mid)[0] < vm.SELL_LINE: lo = mid
    else: hi = mid
print(f"slice margin at which the multiples value reaches the HOLD line (${vm.SELL_LINE:.2f}): {mid:.1%}")
