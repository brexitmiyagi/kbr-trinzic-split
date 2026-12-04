# Put the valuation on one basis.
# From Q1 2026 KBR's adjusted EBITDA adds back its share of joint venture interest, tax, D&A and acquisition costs.
# Net debt doesn't include any joint venture debt, and the peers I use don't add these items back
# (Amentum's and V2X's Q3 2026 reconciliations have no such line). So I take the add-back out of both halves
# and apply the same peer multiples. The add-back started the same week BRIS closed its SWAT acquisition (Jan 6, 2026).
import os, csv
from load import R, rows, M, Q, T
import sotp
HERE = os.path.dirname(os.path.abspath(__file__))
d = rows('ebitda_definition_change.csv')
ab = {(r['period'], r['segment']): float(r['jv_addback']) for r in d}
sts9 = sum(ab[(p, 'STS')] for p in ('Q1 2026', 'Q2 2026', 'Q3 2026'))
mts9 = sum(ab[(p, 'MTS')] for p in ('Q1 2026', 'Q2 2026', 'Q3 2026'))
sts26 = sts9 + ab[('Q3 2026', 'STS')]   # Q4 at the Q3 rate
mts26 = mts9 + ab[('Q3 2026', 'MTS')]
print(f"add-back 9M: STS {sts9:.0f}m, MTS {mts9:.0f}m; 2026E with Q4 at the Q3 rate: STS {sts26:.0f}m, MTS {mts26:.0f}m")
fy25 = 0.0020 * 7790
print(f"KBR's footnote: about 20bp of 2025 margin = about {fy25:.0f}m for all of 2025 (before the SWAT deal)")

rc = sotp.rc
core26 = rc['core_2026e']; core26_c = core26 - sts26
ex26 = R['sts_adj_ebitda_ex_lng_2026e_musd'] - sts26
rev26 = R['sts_revenue_2026e_musd']; rev21 = R['sts_revenue_2021_musd']; e21 = R['sts_adj_ebitda_2021_musd']
inc_c = (ex26 - e21) / (rev26 - rev21)
drev = rev26 * R['target_revenue_cagr_pct'] / 100
core27_c = core26_c + inc_c * drev + rc['savings']
print(f"post-spin core 2026E: {core26:.0f}m as KBR defines it, {core26_c:.0f}m without the add-back")
print(f"STS ex-LNG margin without the add-back: 2021 {e21/rev21:.1%}, 2026E {ex26/rev26:.1%}; incremental {inc_c:.1%}")
print(f"2027E core without the add-back: {core26_c:.0f} + {inc_c*drev:.0f} growth + {rc['savings']:.0f} savings = {core27_c:.0f}m (vs {rc['core_2027e_mine']:.0f}m on KBR's definition)")
tr27_c = sotp.TR27 - mts26
print(f"Trinzic 2027E: {sotp.TR27:.0f}m less about {mts26:.0f}m of add-back = {tr27_c:.0f}m")

def value(tm=8.5, rm=8.5, tr=tr27_c, core=core27_c):
    teq = tm * tr - sotp.TR_ND; tps = teq / sotp.TSH
    stake = teq * T['max_retained_pct'] / 100 * (1 - sotp.EXD)
    ev = rm * core + rc['lng_2027e']
    nd = Q['net_debt_2026_10_02'] + sotp.TR_CASH - T['internal_cash_distribution_musd'] - stake
    rps = (ev - nd) / sotp.SH
    return tps * sotp.RATIO, rps, tps * sotp.RATIO + rps + sotp.DIV, dict(tps=tps, ev=ev, nd=nd, stake=stake, teq=teq)

PRICE = M['kbr_price_2026_12_04_1215et']
a, b, tot, x = value()
print(f"\nconsistent basis, 8.5x both: Trinzic ${x['tps']:.2f} a share (${a:.2f} per KBR share); post-spin KBR EV {x['ev']:.0f}m, net debt {x['nd']:.0f}m, ${b:.2f}")
print(f"value per KBR share {a:.2f} + {b:.2f} + {sotp.DIV:.3f} = ${tot:.2f} vs ${PRICE:.2f} ({tot/PRICE-1:+.1%})")
a0, b0, tot0, _ = sotp.value()
print(f"on KBR's definition: ${tot0:.2f} ({tot0/PRICE-1:+.1%})")
z = value(core=core27_c, rm=8.5)[2] - rc['lng_2027e'] / sotp.SH
print(f"if the 2027 LNG is zero as well: ${z:.2f}")
implied_rm = None
for rm10 in range(60, 140):
    if value(rm=rm10 / 10)[2] >= PRICE: implied_rm = rm10 / 10; break
print(f"post-spin KBR multiple the price needs, Trinzic at 8.5x on the same basis: about {implied_rm:.1f}x")
tms = [7.5, 8.0, 8.5, 9.0, 9.5]; rms = [7.5, 8.0, 8.5, 9.0, 9.5, 10.0]
with open(os.path.join(HERE, '..', 'results', 'consistent_grid.csv'), 'w') as f:
    f.write('remainco_multiple,' + ','.join(f'trinzic_{t}x' for t in tms) + '\n')
    print('\nconsistent-basis value per KBR share, post-spin KBR multiple (rows) x Trinzic multiple (cols)')
    print('       ' + ''.join(f'{t:>8.1f}x' for t in tms))
    for rm in rms:
        v = [value(t, rm)[2] for t in tms]
        f.write(f'{rm},' + ','.join(f'{y:.2f}' for y in v) + '\n')
        print(f'{rm:>6.1f}x' + ''.join(f'{y:>9.2f}' for y in v))
with open(os.path.join(HERE, '..', 'results', 'consistent_basis.csv'), 'w') as f:
    f.write('item,value\n')
    for k, v in (('sts_addback_2026e', sts26), ('mts_addback_2026e', mts26), ('core_2026e_clean', core26_c), ('inc_margin_clean', inc_c), ('core_2027e_clean', core27_c), ('trinzic_2027e_clean', tr27_c), ('trinzic_per_share', x['tps']), ('trinzic_per_kbr', a), ('remainco_per_share', b), ('value_per_kbr', tot), ('stake_after_discount', x['stake']), ('remainco_net_debt', x['nd']), ('remainco_ev', x['ev'])):
        f.write(f'{k},{v:.4f}\n')

# rating on this basis, same rule as rating.py
coe = M['dgs10_2026_12_02'] / 100 + (0.67 * M['kbr_beta_24m'] + 0.33) * M['damodaran_implied_erp_2026_12_01'] / 100
ret = tot / PRICE - 1
rating = 'SELL' if ret <= coe - 0.05 else ('BUY' if ret >= coe + 0.05 else 'HOLD')
print(f"\nexpected return {ret:+.1%} vs cost of equity {coe:.2%}: {rating}")
print(f"SELL above ${tot/(1+coe-0.05):.2f}, BUY below ${tot/(1+coe+0.05):.2f}")
print(f"cost of the stake discount: {x['teq']*0.199 - x['stake']:.0f}m; half-turn on post-spin KBR {value(rm=9.0)[2]-tot:.2f}, on Trinzic {value(tm=9.0)[2]-tot:.2f}")
