# Trinzic's history is carve-out: KBR allocated it a share of corporate costs and it paid almost no
# interest ($7m in 2025). Interest is already handled in trinzic_cash_conversion.py. This adds the other
# piece, the recurring cost of running as its own public company, which the Form 10 doesn't estimate
# (its pro forma only adds one-off items: $2m of retention bonuses and $3m of branding).
# My bound: overhead.py finds the two halves earn about $93m a year less EBITDA than KBR does as one.
# I try Trinzic carrying none, a quarter, half and all of that, after tax, against its 2025 base year.
import io, contextlib, os, csv
with contextlib.redirect_stdout(io.StringIO()):
    import trinzic_cash_from_filings as tf, trinzic_cash_conversion as tc, valuation_methods as vm, model as md
HERE = os.path.dirname(os.path.abspath(__file__))
base = (tf.g('ocf_continuing_musd', 'fy2025') - 128) / tf.eb['fy2025']
gap = 93.0
print(f"2025 base-year conversion {base:.1%}; HOLD needs 60.8%; tax rate {md.TAX:.1%}")
for share in (0.0, 0.25, 0.5, 1.0):
    c = gap * share
    conv = base - c * (1 - md.TAX) / tf.eb['fy2025']
    sh, tzv, tot = tf.rating_at(conv)
    print(f"Trinzic carries {share:4.0%} of the ${gap:.0f}m (${c:3.0f}m a year): conversion {conv:.1%}, one KBR share ${tot:.2f} {vm.verdict(tot)}")
lo, hi = 0.0, gap * 2
for _ in range(60):
    m = (lo + hi) / 2
    if tf.rating_at(base - m * (1 - md.TAX) / tf.eb['fy2025'])[2] > vm.SELL_LINE: lo = m
    else: hi = m
print(f"the base year stays a HOLD while Trinzic's extra standalone cost is under about ${m:.0f}m a year before tax")

# My forecast already runs Trinzic below its recent margin, which leaves some room for these costs.
from load import kv
I = kv('trinzic_investor_day.csv')
from load import T
m27 = md.tz['ebitda27'] / md.tz['rev27']
ltm_rev = I['ebitda_ltm_q3_2026_musd'] / (I['margin_ltm_pct'] / 100)
ltm_ex = (I['ebitda_ltm_q3_2026_musd'] - T['jv_addback_9m_2026_musd'] / 3 * 4) / ltm_rev
room = (ltm_ex - m27) * md.tz['rev27']
print(f"my 2027E Trinzic margin {m27:.1%} against {ltm_ex:.1%} over the last 12 months, both without the JV add-back (management targets 9%+): about ${room:.0f}m of room already in the forecast")
print(f"so the HOLD holds while total standalone cost stays under about ${room+m:.0f}m a year, against the ${gap:.0f}m the two halves lose together")
