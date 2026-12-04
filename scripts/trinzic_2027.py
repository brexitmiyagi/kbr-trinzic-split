# My Trinzic 2026 and 2027 adjusted EBITDA.
# Q3 2026 margins had favorable closeouts in them and the CFO said Q4 margins go back to "normative levels",
# so Q4 2026 gets flat-to-down revenue (KBR's own outlook for MTS) at a 9.0% margin, the bottom of Trinzic's 9%+ target.
import os
from load import T, kv
HERE = os.path.dirname(os.path.abspath(__file__))
TD = kv('trinzic_investor_day.csv')
q3_rev = 1266.0
q4_rev = 1250.0                       # flat to slightly down on Q3
q4_ebitda = q4_rev * 0.090
e26 = T['adj_ebitda_9m_2026_musd'] + q4_ebitda
rev26 = T['revenue_9m_2026_musd'] + q4_rev
rev27 = (rev26 - T['nasa_2027_revenue_headwind_musd']) * 1.045   # midpoint of the 3%-6% ex-NASA CAGR
m27 = 0.092                           # between the 9%+ target and the 9.5% trailing (which has closeouts in it)
e27 = rev27 * m27
print(f"2026E: revenue {rev26:.0f}m, EBITDA {T['adj_ebitda_9m_2026_musd']:.0f} + Q4 {q4_ebitda:.0f} = {e26:.0f}m ({e26/rev26:.1%})")
print(f"2027E: revenue ({rev26:.0f} - {T['nasa_2027_revenue_headwind_musd']:.0f} NASA) x 1.045 = {rev27:.0f}m, at {m27:.1%} = {e27:.0f}m")
print(f"margin history: {TD['margin_2023_pct']}% {TD['margin_2024_pct']}% {TD['margin_2025_pct']}% LTM {TD['margin_ltm_pct']}%, target 9%+")
newbiz = rev27 * TD['rev_2027_new_business_pct'] / 100
print(f"2027 revenue not under contract today: {TD['rev_2027_new_business_pct']:.0f}% new business = about {newbiz:.0f}m (2026: {TD['rev_2026_new_business_pct']:.0f}%) plus {TD['rev_2027_recompete_pct']:.0f}% recompetes")
print(f"Antarctic contract ceiling ${TD['asesc_ceiling_bn']:.0f}bn over 20 years = about {TD['asesc_ceiling_bn']*1000/20:.0f}m a year at the full ceiling")
with open(os.path.join(HERE, '..', 'results', 'trinzic_2027.csv'), 'w') as f:
    f.write(f'item,musd\nebitda_2026e,{e26:.1f}\nrevenue_2026e,{rev26:.1f}\nrevenue_2027e,{rev27:.1f}\nebitda_2027e,{e27:.1f}\n')
