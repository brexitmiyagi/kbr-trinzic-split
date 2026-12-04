# The base case needs non-LNG STS joint venture earnings. I get them as STS equity earnings less the CFO's
# "LNG contributions" ($115m for nine months). The CFO didn't say whether that $115m is all equity earnings
# from KZJV or partly KBR's own margin on services it sells to KZJV. If X a year of it is KBR's own margin,
# the LNG equity earnings are X lower, the non-LNG joint ventures earn X more, and KBR's own operations X less.
# This runs X from 0 to $60m a year.
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import valuation_methods as vm, consistent_basis as cb, sotp
P = vm.PRICE
def value_with(x, pe=12.0):
    non_lng = vm.sts_nonlng_eq + x
    rc_ops = cb.core27_c - non_lng
    rc_ev = 8.5 * rc_ops + pe * non_lng * (1 - vm.TAX) + sotp.rc['lng_2027e']
    tz_teq = 8.5 * (cb.tr27_c - vm.mts_eq) + pe * vm.mts_eq * (1 - vm.TAX) - sotp.TR_ND
    return vm.total(tz_teq, rc_ev)[0]
for x in (0, 20, 40, 60):
    v = value_with(x)
    print(f"X = ${x}m a year of KBR's own margin inside the $115m: value ${v:.2f} ({v/P-1:+.1%}) {vm.verdict(v)}")
print(f"even at 18x P/E and X = $60m: ${value_with(60, 18):.2f} {vm.verdict(value_with(60, 18))}")
