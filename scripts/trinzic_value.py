# Claim: KBR's own debt chart puts a value on Trinzic, and it is below where the peers trade.
from load import T, R, M, rows
stake_sh = T['trinzic_shares_issued'] * T['max_retained_pct'] / 100
cut = (R['gross_debt_at_separation_bn'] - R['gross_debt_post_monetization_bn']) * 1000
per = cut * 1e6 / stake_sh
eq = per * T['trinzic_shares_issued'] / 1e6
nd = T['net_leverage_at_separation_x'] * T['ltm_adj_ebitda_q3_2026_musd']
ev = eq + nd
print(f"retained stake: {stake_sh/1e6:.2f}m Trinzic shares; KBR's chart has it cutting debt by about {cut:.0f}m")
print(f"that is about ${per:.2f} a Trinzic share, ${per*T['distribution_ratio_trinzic_per_kbr']:.2f} per KBR share, equity {eq:.0f}m")
print(f"Trinzic net debt at separation {T['net_leverage_at_separation_x']}x x {T['ltm_adj_ebitda_q3_2026_musd']:.0f} = {nd:.0f}m; EV {ev:.0f}m = {ev/T['ltm_adj_ebitda_q3_2026_musd']:.1f}x LTM EBITDA")
for lo, hi in ((0.3, 0.3), (0.5, 0.5)):
    p = lo * 1e9 / stake_sh
    print(f"  if the cut is {lo:.1f}bn instead: ${p:.2f} a share, {(p*T['trinzic_shares_issued']+nd*1e6)/1e6/T['ltm_adj_ebitda_q3_2026_musd']:.1f}x")
gs = [r for r in rows('peers_2026_12_03.csv') if r['group'] == 'government services']
print('peers EV/EBITDA (TTM / forward):', ', '.join(f"{r['ticker']} {r['ev_ebitda_ttm']}/{r['ev_ebitda_fwd']}" for r in gs))
