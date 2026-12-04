# Is Trinzic's "more than $700m" of operating cash flow over 2027-29 a stretch on its own history?
# Investor Day slide 45 says the business made about $700m of operating cash flow over 2023-25,
# before any interest, because as part of KBR it carried no debt of its own. Slide 44 has its
# EBITDA for those years. That gives a historical conversion of EBITDA into operating cash flow.
# I apply that conversion to my 2027-29 EBITDA and take off after-tax interest on the new debt.
import io, contextlib, os
with contextlib.redirect_stdout(io.StringIO()):
    import model as md, dcf_receivables as dr, sotp, valuation_methods as vm, split_valuation as sv
from load import T, kv
I = kv('trinzic_investor_day.csv')
ebitda_hist = I['ebitda_2023_musd'] + I['ebitda_2024_musd'] + I['ebitda_2025_musd']
ocf_hist = T['ocf_2023_2025_before_interest_musd']
conv = ocf_hist / ebitda_hist
print(f"2023-25: EBITDA {ebitda_hist:.0f}m, operating cash flow before interest {ocf_hist:.0f}m, conversion {conv:.1%}")
e27 = md.tz['ebitda27']; e = [e27, e27 * 1.04, e27 * 1.04 ** 2]
interest_after_tax = md.tz['int'] * (1 - md.TAX) * 3
ocf_at_hist = conv * sum(e) - interest_after_tax
need = (T['target_cum_ocf_2027_29_musd'] + interest_after_tax) / sum(e)
share = ocf_at_hist / T['target_cum_ocf_2027_29_musd']
print(f"2027-29 EBITDA {sum(e):.0f}m (2027E {e27:.0f}m, +4% a year); after-tax interest {interest_after_tax:.0f}m over three years")
print(f"at the historical conversion: operating cash flow {ocf_at_hist:.0f}m, {share:.0%} of the $700m target")
print(f"conversion the target needs: {need:.1%} against {conv:.1%} delivered")
f = {y: v * share for y, v in dr.tzf.items()}
tz = dr.value_12m(f, dr.coe_tz) / sotp.TSH
tot = tz * sotp.RATIO + dr.res[1][5] + sotp.DIV
print(f"Trinzic DCF at that cash flow: ${tz:.2f} (multiples ${sv.tps:.2f}); whole KBR share ${tot:.2f}, {vm.verdict(tot)} (HOLD line ${vm.sell_line:.2f})" if hasattr(vm,'sell_line') else f"Trinzic DCF at that cash flow: ${tz:.2f} (multiples ${sv.tps:.2f}); whole KBR share ${tot:.2f}, {vm.verdict(tot)}")
for p in (26, 28, 30):
    print(f"  return on Trinzic's cash flows at TZIC ${p}: {dr.implied_return(f, p * sotp.TSH):.1%} vs its {dr.coe_tz:.2%} cost")
