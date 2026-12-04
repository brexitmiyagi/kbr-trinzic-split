# Claim: the spin doesn't pay down debt at separation, it moves it to Trinzic at a higher rate.
import os
from load import M, Q, T, R, RT, rows
HERE = os.path.dirname(os.path.abspath(__file__))

new_trinzic = T['notes_musd'] + T['tla_musd'] + T['tlb_musd']
print(f"Trinzic new debt: notes {T['notes_musd']:.0f} + TLA {T['tla_musd']:.0f} + TLB {T['tlb_musd']:.0f} = {new_trinzic:.0f}m")
print(f"cash sent to KBR (internal cash distribution): {T['internal_cash_distribution_musd']:.0f}m")
print(f"KBR gross debt Oct 2 2026: {Q['gross_debt_before_costs']:.0f}m")
remain_sep = R['gross_debt_at_separation_bn'] * 1000
print(f"KBR's slide: about {R['gross_debt_today_bn']}bn today, about {R['gross_debt_at_separation_bn']}bn at separation, about {R['gross_debt_post_monetization_bn']}bn after the stake is sold")
group_sep = new_trinzic + remain_sep
print(f"two companies together at separation: {new_trinzic:.0f} + {remain_sep:.0f} = {group_sep:.0f}m vs {Q['gross_debt_before_costs']:.0f}m today")
print(f"after the retained stake is swapped for KBR debt: {new_trinzic + R['gross_debt_post_monetization_bn']*1000:.0f}m")

# price of each piece of debt (Term SOFR proxied by overnight SOFR on Dec 2)
sofr = M['sofr_2026_12_02']
ladder = []
for r in rows('kbr_swaps_2026_10_02.csv'):
    ladder.append((f"KBR swap {r['swap']} (ends {r['ends']})", float(r['pay_fixed_pct'])))
ladder += [
    ('KBR 4.750% notes due 2028 (coupon)', 4.75),
    ('KBR weighted average rate, 9M 2026, after swaps', RT['kbr_weighted_avg_rate_9m_2026_pct']),
    ('Trinzic term loan A at SOFR + 1.50%', sofr + T['tla_initial_margin_pct']),
    ('Trinzic term loan B at SOFR + 2.00%', sofr + T['tlb_margin_pct']),
    ('ICE BofA BBB corporate index yield', M['bbb_index_yield_2026_12_02']),
    ('ICE BofA BB high yield index yield', M['bb_index_yield_2026_12_02']),
    ('Trinzic pro forma effective rate (Form 10, FY2025 basis)', T['pro_forma_effective_rate_fy2025_pct']),
    ('Trinzic 7.250% notes due 2035 (coupon)', T['notes_coupon_pct']),
]
print('\nwhat each piece of money costs (%):')
for name, r in sorted(ladder, key=lambda x: x[1]):
    print(f"  {r:5.2f}  {name}")
with open(os.path.join(HERE, '..', 'results', 'cost_ladder.csv'), 'w') as f:
    f.write('item,rate_pct\n')
    for name, r in sorted(ladder, key=lambda x: x[1]):
        f.write(f'"{name}",{r:.2f}\n')

sw = rows('kbr_swaps_2026_10_02.csv')
jan = [r for r in sw if r['ends'] == 'January 2027']
n = sum(float(r['notional_musd']) for r in jan)
avg = sum(float(r['notional_musd']) * float(r['pay_fixed_pct']) for r in jan) / n
print(f"\nswaps ending January 2027: {n:.0f}m at an average fixed {avg:.2f}%, vs SOFR {sofr:.2f}% today")
print(f"  rolling those to today's SOFR adds about {n*(sofr-avg)/100:.0f}m a year of interest, spin or no spin")

# interest bill before and after
kbr_now = Q['interest_expense_9m_2026'] / 3 * 4
tr = T['pro_forma_interest_fy2025_musd']
print(f"\nKBR interest, 9M 2026 run-rate: {kbr_now:.0f}m a year")
print(f"Trinzic pro forma interest (Form 10): {tr:.0f}m a year, effective about {T['pro_forma_effective_rate_fy2025_pct']}%")
# remaining KBR debt: my estimate at SOFR + 1.50% with the 2024-25 swaps still on part of it
remain_rate = 5.0
for label, debt in (('at separation', remain_sep), ('after the stake swap', R['gross_debt_post_monetization_bn']*1000)):
    print(f"  KBR {label}: {debt:.0f}m at about {remain_rate:.1f}% (my estimate) = {debt*remain_rate/100:.0f}m; two companies together {tr + debt*remain_rate/100:.0f}m")
