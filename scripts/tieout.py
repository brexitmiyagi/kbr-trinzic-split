# Checks the filing numbers the post leans on. Fails loudly if any of them stop adding up.
from load import Q, T, R, rows
def check(name, got, want, tol=0.5):
    assert abs(got - want) <= tol, f'{name}: got {got}, want {want}'
    print(f'ok  {name}: {got:g}')
check('KBR gross debt = TLA + TLB + notes + revolver', Q['term_loan_a'] + Q['term_loan_b'] + Q['senior_notes_4_75_2028'] + Q['revolver'], Q['gross_debt_before_costs'])
check('KBR segments 9M: MTS + STS + corporate = consolidated EBITDA', Q['mts_adj_ebitda_9m_2026'] + Q['sts_adj_ebitda_9m_2026'] + Q['corporate_9m_2026'], Q['adj_ebitda_9m_2026'])
check('KBR revenue 9M = MTS + STS', Q['mts_revenue_9m_2026'] + Q['sts_revenue_9m_2026'], Q['revenue_9m_2026'])
check('Trinzic LTM EBITDA = FY2025 + 9M26 - 9M25', T['adj_ebitda_fy2025_musd'] + T['adj_ebitda_9m_2026_musd'] - T['adj_ebitda_9m_2025_musd'], T['ltm_adj_ebitda_q3_2026_musd'])
check('Trinzic new debt = notes + TLA + TLB', T['notes_musd'] + T['tla_musd'] + T['tlb_musd'], 1720)
check('post-spin baseline = STS 550 - 107 - 18', R['sts_adj_ebitda_2026e_musd'] - R['corporate_and_mts_shared_costs_2026e_musd'] - R['pension_benefit_removed_2026e_musd'], R['post_spin_baseline_2026e_musd'])
check('KBR slide: 2.5bn - 0.8bn about equals Trinzic new debt (bn)', (R['gross_debt_today_bn'] - R['gross_debt_at_separation_bn']) * 1000, 1720, tol=30)
check('distribution ratio: half a share each = 80.1% of Trinzic', 126.108987 * T['distribution_ratio_trinzic_per_kbr'] / (T['trinzic_shares_issued'] / 1e6) * 100, 80.1, tol=0.05)
h = {r['year']: r for r in rows('sts_history.csv')}
q = {r['quarter']: float(r['sts_equity_earnings_musd']) for r in rows('sts_equity_earnings_quarterly.csv')}
check('2025 STS equity earnings = sum of quarters', sum(v for k, v in q.items() if k.endswith('2025')), float(h['2025']['sts_equity_earnings_musd']))
check('Trinzic Q3 2026 EBITDA growth, Form 10 says 13% (126 vs 112)', (126 / 112 - 1) * 100, 13, tol=0.6)
print('tie-out passed')
