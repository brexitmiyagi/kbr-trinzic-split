# Which half the receivables build sits in. KBR's 10-Q gives the total, Trinzic's Form 10 gives its own,
# so post-spin KBR's is the difference. I also check the receivables sale programme didn't change, since
# selling fewer receivables would push the balance up on its own. It didn't: $65m sold and outstanding at both dates.
import os, csv
HERE = os.path.dirname(os.path.abspath(__file__))
r = {x['item']: x for x in csv.DictReader(open(os.path.join(HERE, '..', 'data', 'receivables_split.csv')))}
def v(k, c): return float(r[k][c])
for c, lab in (('jan_2_2026', 'Jan 2 2026'), ('oct_2_2026', 'Oct 2 2026')):
    kb = v('kbr_unbilled', c) + v('kbr_trade_and_other', c); tz = v('trinzic_unbilled', c) + v('trinzic_trade_and_other', c)
    print(f"{lab}: KBR {kb:.0f}m, Trinzic {tz:.0f}m, post-spin KBR {kb-tz:.0f}m (trade {v('kbr_trade_and_other', c)-v('trinzic_trade_and_other', c):.0f}m, unbilled {v('kbr_unbilled', c)-v('trinzic_unbilled', c):.0f}m)")
a = v('kbr_unbilled', 'jan_2_2026') + v('kbr_trade_and_other', 'jan_2_2026') - v('trinzic_unbilled', 'jan_2_2026') - v('trinzic_trade_and_other', 'jan_2_2026')
b = v('kbr_unbilled', 'oct_2_2026') + v('kbr_trade_and_other', 'oct_2_2026') - v('trinzic_unbilled', 'oct_2_2026') - v('trinzic_trade_and_other', 'oct_2_2026')
print(f"post-spin KBR receivables +{b-a:.0f}m ({b/a-1:+.0%}) in nine months; Trinzic's fell {(v('trinzic_unbilled','oct_2_2026')+v('trinzic_trade_and_other','oct_2_2026'))-(v('trinzic_unbilled','jan_2_2026')+v('trinzic_trade_and_other','jan_2_2026')):.0f}m")
d0 = a / (float(r['sts_revenue_fy2025']['oct_2_2026']) / 365); d1 = b / (float(r['sts_revenue_9m_2026']['oct_2_2026']) / 273)
print(f"days of STS revenue in receivables: ~{d0:.0f} at the start of 2026, ~{d1:.0f} at Oct 2 (includes post-spin corporate items, so approximate)")
print(f"receivables sold and outstanding: ${v('kbr_receivables_sold_outstanding','jan_2_2026'):.0f}m -> ${v('kbr_receivables_sold_outstanding','oct_2_2026'):.0f}m, so the programme didn't drive it")
