# Where post-spin KBR's growth comes from, using the recast quarterly tables in the 2026 10-Qs.
from load import rows, kv
Q = rows('sts_by_region_quarterly.csv')
d = {r['quarter']: {k: float(v) for k, v in r.items() if k not in ('quarter', 'source')} for r in Q}
print(f"{'quarter':<9}{'STS':>6}{'Mid East':>9}{'share':>7}{'ex-ME':>7}{'US':>5}{'fixed price':>12}")
for q in Q:
    x = d[q['quarter']]
    print(f"{q['quarter']:<9}{x['sts_revenue']:>6.0f}{x['sts_middle_east']:>9.0f}{x['sts_middle_east']/x['sts_revenue']:>7.1%}{x['sts_revenue']-x['sts_middle_east']:>7.0f}{x['sts_united_states']:>5.0f}{x['sts_fixed_price']:>12.0f}")
def s(keys, f): return sum(d[k][f] for k in keys)
a, b = ['Q1 2026', 'Q2 2026', 'Q3 2026'], ['Q1 2025', 'Q2 2025', 'Q3 2025']
for lab, cur, pri in (('Q3', ['Q3 2026'], ['Q3 2025']), ('9M', a, b)):
    g = s(cur, 'sts_revenue') - s(pri, 'sts_revenue'); me = s(cur, 'sts_middle_east') - s(pri, 'sts_middle_east')
    ex_c = s(cur, 'sts_revenue') - s(cur, 'sts_middle_east'); ex_p = s(pri, 'sts_revenue') - s(pri, 'sts_middle_east')
    print(f"{lab}: STS revenue {g:+.0f}m, of which Middle East {me:+.0f}m ({me/g:.0%}); ex-Middle East {ex_p:.0f} -> {ex_c:.0f} ({ex_c/ex_p-1:+.1%}); US {s(pri,'sts_united_states'):.0f} -> {s(cur,'sts_united_states'):.0f} ({s(cur,'sts_united_states')/s(pri,'sts_united_states')-1:+.0%}); fixed price {s(pri,'sts_fixed_price'):.0f} -> {s(cur,'sts_fixed_price'):.0f} ({s(cur,'sts_fixed_price')/s(pri,'sts_fixed_price')-1:+.0%})")
R = rows('kbr_receivables.csv')
for r in R:
    print(f"{r['date']}: trade {r['trade_and_other']}, unbilled {r['unbilled']}, contract assets {r['contract_assets']}")
t0, t3 = float(R[0]['trade_and_other']), float(R[-1]['trade_and_other'])
tq2 = float(R[2]['trade_and_other'])
print(f"trade receivables {t0:.0f} -> {t3:.0f} (+{t3-t0:.0f}m, {t3/t0-1:+.0%}) in nine months; +{t3-tq2:.0f}m in Q3 alone, when KBR revenue rose {2028-1984:.0f}m on Q2")
c = kv('kbr_cash_flow_9m.csv', '9m_2026')
print(f"9M operating cash flow {c['operating_cash_flow']:.0f}m vs 506m; receivables used {-c['change_in_accounts_receivable']:.0f}m vs 40m")
