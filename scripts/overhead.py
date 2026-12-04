# Claim: on the same definition, the two standalone companies earn about $90m a year less than KBR does as one.
from load import Q, T, R
cons_9m = Q['adj_ebitda_9m_2026']
pension = Q['pension_benefit_9m_2026']
jv = T['jv_addback_9m_2026_musd']
like = cons_9m - pension + jv
tr = T['adj_ebitda_9m_2026_musd']
# RemainCo 9M on KBR's post-spin definition: STS segment less 3/4 of the 2026E corporate+shared and pension items
rc = Q['sts_adj_ebitda_9m_2026'] - 0.75 * (R['corporate_and_mts_shared_costs_2026e_musd'] + R['pension_benefit_removed_2026e_musd'])
gap = like - (tr + rc)
print(f"KBR 9M 2026 adj EBITDA {cons_9m:.0f}, less pension {pension:.0f}, plus JV add-back {jv:.0f} = {like:.0f} on the post-spin definition")
print(f"Trinzic 9M {tr:.0f} + KBR post-spin 9M about {rc:.0f} = {tr+rc:.0f}")
print(f"gap {gap:.0f}m in nine months, about {gap/3*4:.0f}m a year")
corp_now = -(Q['corporate_9m_2026'] + Q['corporate_q3_2026'])
print(f"KBR corporate cost today about {corp_now:.0f}m a year (9M {-Q['corporate_9m_2026']:.0f} plus a Q4 like Q3)")
print(f"after: KBR's corporate and MTS shared {R['corporate_and_mts_shared_costs_2026e_musd']:.0f}m plus Trinzic's own allocation")
print(f"standalone savings KBR drew for 2027: about {R['savings_step_chart_read_musd']:.0f}m (chart read)")
