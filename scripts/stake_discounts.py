# What parents actually got when they sold or swapped their retained stake, against the spin-off's
# last close before pricing. My base case borrowed 17.5% from Jacobs and Amentum. Here is all five.
# Kyndryl: IBM's exchange is recorded at $13.95 a share (IBM 10-Q Q2 2022), not a priced offering,
# so it has no offering discount to measure. Prices are from each prospectus cover.
import io, contextlib, csv, os, statistics
HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, '..', 'data', 'stake_disposal_prices.csv'))))
d = []
for r in rows:
    if r['offer_price']:
        x = float(r['offer_price']) / float(r['prior_close']) - 1; d.append(x)
        print(f"{r['spinco']:5s} {r['date']}  offered ${float(r['offer_price']):.2f} vs ${float(r['prior_close']):.2f} close: {x:+.1%}  ({r['how']})")
    else:
        print(f"{r['spinco']:5s} {r['date']}  {r['how']}")
med = statistics.median(d)
print(f"median of the four priced disposals {med:+.1%}; only Amentum was more than 10% under")
with contextlib.redirect_stdout(io.StringIO()):
    import sotp, split_valuation as sv, valuation_methods as vm
sotp.EXD = 0.175
sotp.EXD = 0.175
base = sv.value()
sotp.EXD = -med  # back to the median
alt = sv.value()
print(f"value at the median discount (my base): KBR ${alt[0]:.2f}, post-spin KBR ${alt[2]:.2f}, {vm.verdict(alt[0])}; at Amentum's 17.5%: ${base[0]:.2f} and ${base[2]:.2f}")
