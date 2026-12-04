# Trinzic's cash conversion from its own Form 10 cash flow statements, year by year, instead of the
# round "$700 million" on the Investor Day slide. Three views: as reported; without the two one-offs
# (2024's $62m UK pension payment, 2025's $128m settled change order); and before working capital.
# Then whether selling receivables helped (it didn't: less was sold each year), and what each view
# does to Trinzic's cash flow value and the KBR rating.
import io, contextlib, csv, os
with contextlib.redirect_stdout(io.StringIO()):
    import trinzic_cash_conversion as tc, dcf_receivables as dr, sotp, valuation_methods as vm
from load import T, kv
HERE = os.path.dirname(os.path.abspath(__file__))
C = {r['item']: r for r in csv.DictReader(open(os.path.join(HERE, '..', 'data', 'trinzic_cash_flow_form10.csv')))}
I = kv('trinzic_investor_day.csv')
g = lambda item, col: float(C[item][col]) if C[item][col] else 0.0
eb = {'fy2023': I['ebitda_2023_musd'], 'fy2024': I['ebitda_2024_musd'], 'fy2025': I['ebitda_2025_musd']}
wc = ['accounts_receivable_change', 'contract_assets_change', 'accounts_payable_change', 'contract_liabilities_change', 'accrued_salaries_change', 'other_assets_liabilities_change']
print("year    EBITDA   OCF  reported  ex one-offs  before working capital")
for y in ('fy2023', 'fy2024', 'fy2025'):
    ocf = g('ocf_continuing_musd', y); one = -g('pension_funding', y) if y == 'fy2024' else 0.0
    one -= g('unapproved_change_order_resolved_musd', y)
    pre_wc = ocf - sum(g(k, y) for k in wc)
    print(f"{y[2:]}  {eb[y]:7.0f} {ocf:5.0f}   {ocf/eb[y]:6.1%}     {(ocf+one)/eb[y]:6.1%}       {pre_wc/eb[y]:6.1%}")
ltm_ocf = g('ocf_continuing_musd', 'fy2025') - g('ocf_continuing_musd', '9m2025') + g('ocf_continuing_musd', '9m2026')
ltm_eb = T['ltm_adj_ebitda_q3_2026_musd']
ltm_pre = ltm_ocf - sum(g(k, 'fy2025') - g(k, '9m2025') + g(k, '9m2026') for k in wc)
print(f"LTM Q3 2026 EBITDA {ltm_eb:.0f}, OCF {ltm_ocf:.0f}: reported {ltm_ocf/ltm_eb:.1%}, before working capital {ltm_pre/ltm_eb:.1%} (the $128m one-off sits in both FY2025 and 9M 2025, so it drops out)")
three = sum(g('ocf_continuing_musd', y) for y in ('fy2023', 'fy2024', 'fy2025'))
print(f"2023-25 total OCF {three:.0f}m, which is the slide's 'about $700 million'; {three/sum(eb.values()):.1%} of EBITDA")
s = [g('receivables_sold_outstanding_end', y) for y in ('fy2023', 'fy2024', 'fy2025', '9m2026')]
print(f"receivables sold and outstanding: {s[0]:.0f} -> {s[1]:.0f} -> {s[2]:.0f} -> {s[3]:.0f}m. Less selling cut OCF by {s[0]-s[1]:.0f}m in 2024 and {s[1]-s[2]:.0f}m in 2025, so it didn't flatter the history")
def rating_at(conv):
    share = (conv * sum(tc.e) - tc.interest_after_tax) / T['target_cum_ocf_2027_29_musd']
    f = {y: v * share for y, v in dr.tzf.items()}
    tzv = dr.value_12m(f, dr.coe_tz) / sotp.TSH
    tot = tzv * sotp.RATIO + dr.res[1][5] + sotp.DIV
    return share, tzv, tot
print("\nconversion      share of target  Trinzic DCF  one KBR share")
for lab, c in (("2023-25 slide average", tc.conv), ("2025 without the $128m", (g('ocf_continuing_musd','fy2025')-128)/eb['fy2025']),
               ("2025 before working capital", (g('ocf_continuing_musd','fy2025') - sum(g(k,'fy2025') for k in wc))/eb['fy2025']),
               ("LTM Q3 2026 reported", ltm_ocf/ltm_eb)):
    sh, tzv, tot = rating_at(c)
    print(f"{lab:30s} {c:6.1%}  {sh:6.0%}   ${tzv:6.2f}   ${tot:6.2f} {vm.verdict(tot)}")
