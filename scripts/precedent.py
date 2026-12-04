# Jacobs and Amentum, the closest precedent: cash out before the spin, then a retained stake swapped for debt.
from load import kv, T, R
P = kv('precedent_jacobs_amentum.csv') if False else None
import csv, os
HERE = os.path.dirname(os.path.abspath(__file__))
d = {r['item']: r['value'] for r in csv.DictReader(open(os.path.join(HERE, '..', 'data', 'precedent_jacobs_amentum.csv')))}
px, ex = float(d['amtm_close_2025_03_07']), float(d['exchange_offering_price'])
print(f"Jacobs got about ${d['cash_payment_to_jacobs_musd']}m cash before the spin; Amentum began regular-way trading {d['amtm_regular_way_start']}")
print(f"Jacobs swapped {int(d['shares_exchanged'])/1e6:.2f}m Amentum shares for about ${d['debt_retired_musd']}m of its debt; offering ${ex:.2f} vs ${px:.2f} close on 7 Mar 2025 = {ex/px-1:.1%}")
print(f"per share retired: ${float(d['debt_retired_musd'])*1e6/int(d['shares_exchanged']):.2f}; Amentum closed ${d['amtm_close_2026_12_03']} on 3 Dec 2026")
stake = T['trinzic_shares_issued'] * T['max_retained_pct'] / 100
for disc in (0.0, 0.10, 0.175):
    print(f"  if KBR's stake goes at {disc:.1%} under a $30 market price: ${30*(1-disc):.2f}, {stake*30*(1-disc)/1e6:.0f}m of debt retired")
