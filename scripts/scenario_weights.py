# Do the scenario weights matter. Bull, base and bear from split_valuation.py, weighted from 10/80/10
# to 40/20/40, and how much more weight the bull case needs than the bear case to reach HOLD.
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import split_valuation as sv, valuation_methods as vm
bull, base, bear = sv.bull, sv.v, sv.bear
for w in (0.10, 0.25, 0.40):
    print(f"{w:.0%}/{1-2*w:.0%}/{w:.0%}: ${w*bull + (1-2*w)*base + w*bear:.2f}")
need = (vm.SELL_LINE - base + 0.25 * (base - bear)) / (bull - base)
print(f"with 25% on the bear case, the bull case needs {need:.0%} to reach ${vm.SELL_LINE:.2f}")
