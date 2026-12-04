# The base case I publish. Post-spin KBR's own operations split into an advisory/technology slice and the rest, priced off KBR's own slide 60 ranges.
#  1. Post-spin KBR's own operations are split. KBR said at Investor Day that "around 30% of our revenue"
#     comes from advisory, technical consulting and technology development. I give that slice a high-teens
#     margin (KBR's slide 60 puts its advisory-led peers at "High teens") and the midpoint of KBR's own
#     advisory-led multiple range (9.2x-14.9x). The rest gets the midpoint of the range KBR shows for
#     Fluor and Worley (6.0x-6.6x). Joint ventures stay on a P/E, LNG at 1x.
#  2. Working capital follows the receivables evidence (scenarios below), and the FCF checks use it.
#  3. Consensus is compared like for like: both companies' 2027E earnings over today's KBR share count.
import io, contextlib, csv, os
with contextlib.redirect_stdout(io.StringIO()):
    import valuation_methods as vm, consistent_basis as cb, sotp, model as md
from load import M
HERE = os.path.dirname(os.path.abspath(__file__))
P = vm.PRICE; TAX = vm.TAX
ADV_SHARE, ADV_MARGIN = 0.30, 0.18
ADV_MULT = (9.2 + 14.9) / 2; DEL_MULT = (6.0 + 6.6) / 2
rev27 = md.rc['rev27']
rc_ops = cb.core27_c - vm.sts_nonlng_eq

def rc_ev(adv_share=ADV_SHARE, adv_margin=ADV_MARGIN, adv_mult=ADV_MULT, del_mult=DEL_MULT, pe=12.0, lng=43.0, x=0.0):
    adv = min(adv_share * rev27 * adv_margin, rc_ops - x)
    rest = rc_ops - x - adv
    return adv_mult * adv + del_mult * rest + pe * (vm.sts_nonlng_eq + x) * (1 - TAX) + lng, adv, rest

def value(tm=8.5, pe=12.0, tr=None, **kw):
    ev, adv, rest = rc_ev(pe=pe, **kw)
    tr = cb.tr27_c if tr is None else tr
    tz_teq = tm * (tr - vm.mts_eq) + pe * vm.mts_eq * (1 - TAX) - sotp.TR_ND
    v, tps, rps = vm.total(tz_teq, ev)
    return v, tps, rps, adv, rest, ev

v, tps, rps, adv, rest, ev = value()
print(f"post-spin KBR own operations 2027E {rc_ops:.0f}m: advisory/technology slice {adv:.0f}m (30% of ${rev27:,.0f}m revenue at 18%) at {ADV_MULT:.2f}x, the rest {rest:.0f}m at {DEL_MULT:.1f}x")
print(f"  blended multiple on own operations {(ADV_MULT*adv+DEL_MULT*rest)/rc_ops:.2f}x (one multiple of 8.5x on everything gives $34.30)")
print(f"base value ${v:.2f} ({v/P-1:+.1%}) {vm.verdict(v)}: Trinzic ${tps:.2f} a share (${tps/2:.2f} per KBR share), post-spin KBR ${rps:.2f}")
print("\nsensitivity to the advisory split (value per KBR share)")
for lab, kw in (("advisory 9.2x (KBR's low end)", dict(adv_mult=9.2)), ("advisory 14.9x (KBR's high end)", dict(adv_mult=14.9)),
                ("advisory margin 15%", dict(adv_margin=0.15)), ("advisory margin 21%", dict(adv_margin=0.21)),
                ("advisory share 25%", dict(adv_share=0.25)), ("advisory share 35%", dict(adv_share=0.35)),
                ("rest at 7.1x (broader lifecycle low end)", dict(del_mult=7.1)), ("everything at 8.5x", dict(adv_mult=8.5, del_mult=8.5))):
    vv = value(**kw)[0]; print(f"  {lab:42s} ${vv:6.2f} {vv/P-1:+6.1%} {vm.verdict(vv)}")
vh = value(adv_mult=14.9, adv_margin=0.21)[0]
print(f"  both high (14.9x and 21%)                    ${vh:6.2f} {vh/P-1:+6.1%} {vm.verdict(vh)}")

# working capital
base_days = 441 / (2525 / 365); now_days = 709 / (2065 / 273)
rec_now = 709.0
def rec_at(days): return rev27 * days / 365
fcf_core = md.rc['ni27'] + md.rc['da'] - 0.01 * rev27
print(f"\nreceivables days: ~{base_days:.0f} at Jan 2, ~{now_days:.0f} at Oct 2")
rows = []
for lab, days in (('back to ~64 days', base_days), ('stays at ~94 days', now_days)):
    wc = rec_now - rec_at(days); fcf = fcf_core + wc
    rows.append((lab, days, wc, fcf, fcf / (rps * sotp.SH)))
    print(f"  2027E receivables {lab:18s}: working capital {wc:+.0f}m, FCF {fcf:.0f}m, yield on my equity value {fcf/(rps*sotp.SH):.1%}")

# like-for-like consensus: both companies' 2027E earnings over today's KBR shares, stake and all
ni_all = md.tz['ni27'] + md.rc['ni27'] + (md.am_tz + md.am_rc) * (1 - TAX)
eps_lfl = ni_all / sotp.SH
cons = vm.E['consensus_eps_2027']; lng_eps = (sotp.rc['lng_2026e'] - sotp.rc['lng_2027e']) * (1 - TAX) / sotp.SH
print(f"\nlike for like: both companies' 2027E net income before amortization {ni_all:.0f}m over {sotp.SH:.1f}m KBR shares = ${eps_lfl:.2f} vs consensus ${cons:.2f} ({eps_lfl/cons-1:+.0%}); LNG step-down ${lng_eps:.2f} of the ${cons-eps_lfl:.2f} gap")

# scenarios on the new base
bull = vm.method_A(9.5, 10.0)
bear = value(tm=7.5, adv_mult=9.2, del_mult=6.0, lng=0.0, tr=cb.tr27_c * 0.95)[0]
ev_w = 0.25 * bull + 0.5 * v + 0.25 * bear
print(f"\nscenarios: bull ${bull:.2f}, base ${v:.2f}, bear ${bear:.2f}; weighted ${ev_w:.2f} ({ev_w/P-1:+.1%}) {vm.verdict(ev_w)}")

# relative: where the value sits per half
print(f"\nper half: Trinzic ${tps:.2f} a share at 8.5x; at the government services median 12.5x it would be ${value(tm=12.53)[1]:.2f}")
print(f"post-spin KBR ${rps:.2f}; with receivables stuck at 94 days and no LNG in 2027 it would be about ${value(lng=0.0)[2] - (rec_at(now_days)-rec_at(base_days))/sotp.SH:.2f}")
with open(os.path.join(HERE, '..', 'results', 'split_valuation.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['item', 'value'])
    for k, val in (('base_value', v), ('trinzic_per_share', tps), ('remainco_per_share', rps), ('advisory_ebitda', adv), ('rest_ebitda', rest),
                   ('bull', bull), ('bear', bear), ('weighted', ev_w), ('eps_2027_like_for_like', eps_lfl)):
        w.writerow([k, f'{val:.4f}'])
