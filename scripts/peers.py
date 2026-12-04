# Peer multiples, and the EBITDA margin each one implies (EV/Sales divided by EV/EBITDA, both forward).
from load import rows
P = rows('peers_2026_12_03.csv')
print(f"{'ticker':<6}{'group':<22}{'EV/EBITDA fwd':>14}{'EV/Sales fwd':>13}{'implied margin':>16}")
for r in P:
    m = float(r['ev_sales_fwd']) / float(r['ev_ebitda_fwd'])
    print(f"{r['ticker']:<6}{r['group']:<22}{float(r['ev_ebitda_fwd']):>14.2f}{float(r['ev_sales_fwd']):>13.2f}{m:>16.1%}")
gs = sorted(float(r['ev_ebitda_fwd']) for r in P if r['group'] == 'government services')
print(f"government services forward median {gs[len(gs)//2]:.2f}x, range {gs[0]:.2f}x-{gs[-1]:.2f}x")
two = [float(r['ev_ebitda_fwd']) for r in P if r['ticker'] in ('AMTM', 'VVX')]
print(f"the two levered, services-heavy names (AMTM, VVX) average {sum(two)/2:.2f}x")
