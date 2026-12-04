# Claim: a third of KBR's post-spin baseline is one LNG construction JV (KZJV, Plaquemines) that is winding down.
import os
from load import R, rows
HERE = os.path.dirname(os.path.abspath(__file__))

lng26 = R['sts_adj_ebitda_2026e_musd'] - R['sts_adj_ebitda_ex_lng_2026e_musd']
base = R['post_spin_baseline_2026e_musd']
core26 = base - lng26
rev26 = R['sts_revenue_2026e_musd']
print(f"2026E STS EBITDA {R['sts_adj_ebitda_2026e_musd']:.0f} less ex-LNG {R['sts_adj_ebitda_ex_lng_2026e_musd']:.0f} = LNG JV {lng26:.0f}m")
print(f"post-spin baseline {base:.0f}m, of which LNG {lng26:.0f}m = {lng26/base:.1%}")
print(f"core baseline {core26:.0f}m = {core26/rev26:.1%} of {rev26:.0f}m revenue (KBR's slide says about 10%)")

m21 = R['sts_adj_ebitda_2021_musd'] / R['sts_revenue_2021_musd']
m26 = R['sts_adj_ebitda_ex_lng_2026e_musd'] / rev26
inc = (R['sts_adj_ebitda_ex_lng_2026e_musd'] - R['sts_adj_ebitda_2021_musd']) / (rev26 - R['sts_revenue_2021_musd'])
print(f"STS margin ex-LNG: 2021 {m21:.1%}, 2026E {m26:.1%}, change {(m26-m21)*1e4:.0f}bp over five years")
print(f"incremental margin ex-LNG 2021-2026E: {inc:.1%}")
m26_reported = R['sts_adj_ebitda_2026e_musd'] / rev26
print(f"reported 2026E STS margin {m26_reported:.1%}; with LNG the five-year change looks like {(m26_reported-m21)*1e4:.0f}bp")

# 2025: equity earnings vs segment EBITDA
h = {r['year']: r for r in rows('sts_history.csv')}
de = float(h['2025']['sts_equity_earnings_musd']) - float(h['2024']['sts_equity_earnings_musd'])
dseg = float(h['2025']['sts_adj_ebitda_musd']) - float(h['2024']['sts_adj_ebitda_musd'])
print(f"2025: STS equity earnings +{de:.0f}m, STS adj EBITDA +{dseg:.0f}m, so everything else in STS {dseg-de:+.0f}m")

# 2027 bridge
lng27 = lng26 - R['lng_2027_headwind_musd']
need_core27 = R['target_2027e_ebitda_musd'] - lng27
rev27 = rev26 * (1 + R['target_revenue_cagr_pct'] / 100)
growth_mine = inc * (rev27 - rev26)
savings = R['savings_step_chart_read_musd']
core27_mine = core26 + growth_mine + savings
print(f"\n2027: LNG left about {lng27:.0f}m; target >{R['target_2027e_ebitda_musd']:.0f}m needs core >{need_core27:.0f}m, up {need_core27/core26-1:.0%} on {core26:.0f}m")
print(f"revenue at +10%: {rev27:.0f}m (+{rev27-rev26:.0f}m)")
print(f"growth at the five-year incremental margin {inc:.1%}: +{growth_mine:.0f}m (KBR's bar reads about +{R['growth_step_chart_read_musd']:.0f}m, implied incremental {R['growth_step_chart_read_musd']/(rev27-rev26):.0%})")
print(f"savings as KBR drew them: about +{savings:.0f}m")
print(f"my 2027E core {core27_mine:.0f}m ({core27_mine/rev27:.1%}), plus LNG {lng27:.0f}m = {core27_mine+lng27:.0f}m vs KBR >{R['target_2027e_ebitda_musd']:.0f}m")
with open(os.path.join(HERE, '..', 'results', 'remainco_2027.csv'), 'w') as f:
    f.write('item,musd\n')
    for k, v in (('core_2026e', core26), ('lng_2026e', lng26), ('lng_2027e', lng27), ('growth_mine', growth_mine), ('savings', savings), ('core_2027e_mine', core27_mine), ('total_2027e_mine', core27_mine + lng27), ('core_2027e_needed', need_core27)):
        f.write(f'{k},{v:.1f}\n')
