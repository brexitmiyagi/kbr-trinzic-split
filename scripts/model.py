# A simple three-statement model for the two companies after the spin, 2027E-2028E.
# Income statement to EPS, cash flow to free cash flow, and a balance sheet cut down to what the
# valuation needs (cash, debt, net debt, equity value). EBITDA here excludes the JV add-back.
# The same model, with live formulas, is in model/kbr_trinzic_model.xlsx.
import os, csv
from load import M, T, kv
import consistent_basis as cb, sotp, valuation_methods as vm
HERE = os.path.dirname(os.path.abspath(__file__))
E = kv('equity_earnings_2026.csv')
TAX = E['effective_tax_rate_9m_2026_pct'] / 100
amort = E['amortization_2027e_musd']
da_mts = E['d_and_a_mts_9m_2026_musd'] / 3 * 4; da_sts = E['d_and_a_sts_9m_2026_musd'] / 3 * 4; da_corp = E['d_and_a_corp_9m_2026_musd'] / 3 * 4
am_tz = amort * da_mts / (da_mts + da_sts); am_rc = amort - am_tz
out = {}
# Trinzic
tz = dict(rev27=sotp.tz['revenue_2027e'], ebitda27=cb.tr27_c)
tz['rev28'] = tz['rev27'] * 1.04; tz['ebitda28'] = tz['rev28'] * tz['ebitda27'] / tz['rev27']
tz['da'] = da_mts + da_corp / 2
tz['int'] = T['pro_forma_interest_9m_2026_musd'] / 3 * 4
for y in ('27', '28'):
    ebit = tz['ebitda' + y] - tz['da']; pbt = ebit - tz['int']; ni = pbt * (1 - TAX)
    tz['ni' + y] = ni; tz['eps' + y] = ni / sotp.TSH; tz['ceps' + y] = (ni + am_tz * (1 - TAX)) / sotp.TSH
tz['fcf'] = T['target_cum_ocf_2027_29_musd'] / 3 - 0.008 * tz['rev27']
# post-spin KBR
rc = dict(rev27=cb.R['sts_revenue_2026e_musd'] * 1.10, ebitda27=cb.core27_c + sotp.rc['lng_2027e'])
rc['rev28'] = rc['rev27'] * 1.10; rc['ebitda28'] = cb.core27_c + cb.inc_c * (rc['rev28'] - rc['rev27'])
rc['da'] = da_sts + da_corp / 2; rc['int'] = 400 * 0.0625
for y in ('27', '28'):
    pbt = rc['ebitda' + y] - rc['da'] - rc['int']; ni = pbt * (1 - TAX)
    rc['ni' + y] = ni; rc['eps' + y] = ni / sotp.SH; rc['ceps' + y] = (ni + am_rc * (1 - TAX)) / sotp.SH
capex_rc = 0.01 * rc['rev27']; wc_rc = 0.10 * (rc['rev27'] - cb.R['sts_revenue_2026e_musd'])
rc['fcf'] = rc['ni27'] + rc['da'] - capex_rc - wc_rc
for k, d in (('Trinzic', tz), ('post-spin KBR', rc)):
    print(f"{k}: revenue 2027E {d['rev27']:.0f}m, EBITDA {d['ebitda27']:.0f}m, D&A {d['da']:.0f}m, interest {d['int']:.0f}m, NI {d['ni27']:.0f}m; EPS ${d['eps27']:.2f} (${d['ceps27']:.2f} before amortization); 2028E EPS ${d['eps28']:.2f}; FCF 2027E ~{d['fcf']:.0f}m")
pf27 = rc['ceps27'] + sotp.RATIO * tz['ceps27']; pf28 = rc['ceps28'] + sotp.RATIO * tz['ceps28']
print(f"\nper KBR share today, before amortization: 2027E ${pf27:.2f} vs consensus ${E['consensus_eps_2027']:.2f} ({pf27/E['consensus_eps_2027']-1:+.0%}); 2028E ${pf28:.2f}")
lng_eps = (sotp.rc['lng_2026e'] - sotp.rc['lng_2027e']) * (1 - TAX) / sotp.SH
print(f"the LNG step-down alone is about ${lng_eps:.2f} a share after tax; consensus 2027 EPS is {E['consensus_eps_2027']/E['consensus_eps_2026']-1:+.1%} on 2026")
# cross-checks at my values
tps = vm.method_C.__defaults__ and None
a, b = None, None
v_c = vm.method_C()
print(f"\nP/E at my values: Trinzic ${cb.value()[3]['tps']:.2f} / {tz['ceps27']:.2f} = {cb.value()[3]['tps']/tz['ceps27']:.1f}x; post-spin KBR ${cb.value()[1]:.2f} / {rc['ceps27']:.2f} = {cb.value()[1]/rc['ceps27']:.1f}x")
print(f"FCF yield at my values: Trinzic {tz['fcf']/cb.value()[3]['teq']:.1%}; post-spin KBR {rc['fcf']/(cb.value()[1]*sotp.SH):.1%}")
print(f"KBR today on consensus: P/E {E['kbr_pe_fwd']:.1f}x 2026E, implied 2026 EBITDA ~{E['kbr_ev_sa_musd']/E['kbr_ev_ebitda_fwd']:.0f}m (SA EV / forward multiple)")
with open(os.path.join(HERE, '..', 'results', 'model_2027.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['company', 'item', 'value'])
    for k, d in (('trinzic', tz), ('post_spin_kbr', rc)):
        for kk, vv in d.items(): w.writerow([k, kk, f'{vv:.4f}'])
    w.writerow(['per_kbr_share', 'eps_2027e_pre_amort', f'{pf27:.4f}']); w.writerow(['per_kbr_share', 'eps_2028e_pre_amort', f'{pf28:.4f}'])
