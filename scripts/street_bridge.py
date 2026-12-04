# From the Street's 2027 EPS to mine, item by item, and a test of whether the Street has rebuilt its
# numbers for the spin. Everything is per KBR share today (126.1m shares), both companies together,
# before amortization, at KBR's 9M 2026 tax rate. Consensus is from Seeking Alpha, 9 analysts.
#
# The test: walk from the 2026 consensus to my 2027. The spin items (LNG income ending, the cost of
# running two public companies, interest on the new debt) take off a known amount. Whatever is left is
# operating growth. If the Street had those items in, its flat 2027 would need that much more growth.
import io, contextlib, os
with contextlib.redirect_stdout(io.StringIO()):
    import model as md, sotp, valuation_methods as vm, split_valuation as sv
from load import kv
HERE = os.path.dirname(os.path.abspath(__file__))
E = kv('equity_earnings_2026.csv')
TAX, SH = vm.TAX, sotp.SH
ps = lambda musd: musd * (1 - TAX) / SH
c26, c27 = E['consensus_eps_2026'], E['consensus_eps_2027']
mine = sv.eps_lfl
lng = ps(sotp.rc['lng_2026e'] - sotp.rc['lng_2027e'])
standalone = ps(93.0)                       # overhead.py: two halves earn about $93m a year less than one KBR
int_now = 144.0                             # debt_relocation.py: KBR's 9M 2026 run-rate
int_27 = md.tz['int'] + md.rc['int']        # model.py: Trinzic pro forma plus post-spin KBR
interest = ps(int_27 - int_now)
ops = mine - (c26 - lng - standalone - interest)
print(f"consensus 2026 EPS ${c26:.2f}, 2027 ${c27:.2f} (range ${E['consensus_eps_2027_low']:.2f} to ${E['consensus_eps_2027_high']:.2f}); mine 2027 ${mine:.2f}")
print(f"consensus 2027 revenue ${E['consensus_revenue_2027_musd']:,.0f}m (range {E['consensus_revenue_2027_low_musd']:,.0f} to {E['consensus_revenue_2027_high_musd']:,.0f}); "
      f"mine, both halves ${md.tz['rev27'] + md.rc['rev27']:,.0f}m")
print("\nwalk from the 2026 consensus to my 2027, per KBR share")
print(f"  2026 consensus                         ${c26:5.2f}")
print(f"  LNG joint venture income winds down    -${lng:4.2f}  ({sotp.rc['lng_2026e']:.0f}m to {sotp.rc['lng_2027e']:.0f}m)")
print(f"  cost of two public companies           -${standalone:4.2f}  (about 93m a year)")
print(f"  interest on the new structure          -${interest:4.2f}  ({int_now:.0f}m to {int_27:.0f}m)")
print(f"  operating growth and everything else   +${ops:4.2f}")
print(f"  my 2027                                ${mine:5.2f}")
spin = lng + standalone + interest
need = c27 - (c26 - spin)
print(f"\nspin items together: ${spin:.2f}. The Street goes from ${c26:.2f} to ${c27:.2f}, so with those items in it would need +${need:.2f} of operating growth "
      f"({need/c26:.0%} of 2026 EPS) on {E['consensus_revenue_2027_musd']/E['consensus_revenue_2026_musd']-1:.1%} revenue growth; mine is +${ops:.2f} ({ops/c26:.0%})")
print(f"even the lowest 2027 estimate, ${E['consensus_eps_2027_low']:.2f}, is ${E['consensus_eps_2027_low']-mine:.2f} above mine")
print("read: most of the gap looks like estimates not yet rebuilt for the spin, not a disagreement about the business. That's an inference from the totals; the page doesn't show what each analyst assumes")
