# The table a spin-off note should open with: each half on its own, 2026E to 2028E.
# EBITDA here leaves out KBR's share of joint venture interest, tax and D&A (the add-back), so both
# halves sit on the same basis as their peers. 2026E is pro forma, as if each half had stood alone
# all year with its post-spin debt. EPS is before acquisition amortization, over post-spin shares.
# Net debt is at separation (post-spin KBR after the stake swap) and then rolls forward with free
# cash flow, with no dividends: post-spin KBR has paused its dividend and Trinzic hasn't set one.
# Trinzic's free cash flow here uses its own 2023-25 cash conversion (trinzic_cash_conversion.py),
# not management's target. 12-month values are the multiples values from split_valuation.py.
import io, contextlib, csv, os
with contextlib.redirect_stdout(io.StringIO()):
    import model as md, sotp, consistent_basis as cb, split_valuation as sv, trinzic_cash_conversion as tc
HERE = os.path.dirname(os.path.abspath(__file__))
TAX = md.TAX; tz, rc = md.tz, md.rc
def eps(ebitda, da, intr, am, sh): return ((ebitda - da - intr) * (1 - TAX) + am * (1 - TAX)) / sh
T = {'rev': [sotp.tz['revenue_2026e'], tz['rev27'], tz['rev28']],
     'ebitda': [cb.tr27_c / sotp.tz['ebitda_2027e'] * sotp.tz['ebitda_2026e'], tz['ebitda27'], tz['ebitda28']]}
T['eps'] = [eps(e, tz['da'], tz['int'], md.am_tz, sotp.TSH) for e in T['ebitda']]
fcf_t = [tz['fcf'] * tc.share, tz['fcf'] * tc.share * 1.04]
T['nd'] = [sotp.TR_ND, sotp.TR_ND - fcf_t[0], sotp.TR_ND - fcf_t[0] - fcf_t[1]]
R = {'rev': [cb.R['sts_revenue_2026e_musd'], rc['rev27'], rc['rev28']],
     'ebitda': [cb.core26_c + sotp.rc['lng_2026e'], rc['ebitda27'], rc['ebitda28']]}
R['eps'] = [eps(e, rc['da'], rc['int'], md.am_rc, sotp.SH) for e in R['ebitda']]
nd0 = cb.value()[3]['nd']
fcf_r28 = rc['fcf'] * rc['ni28'] / rc['ni27']
R['nd'] = [nd0, nd0 - rc['fcf'], nd0 - rc['fcf'] - fcf_r28]
rows = []
for name, d, val, sh in (('Trinzic (TZIC)', T, sv.tps, sotp.TSH), ('Post-spin KBR', R, sv.rps, sotp.SH)):
    print(f"{name}: 12-month value ${val:.2f} a share")
    for k, lab, fmt in (('rev', 'Revenue ($m)', '{:,.0f}'), ('ebitda', 'EBITDA ex add-back ($m)', '{:,.0f}'), ('eps', 'EPS before amortization ($)', '{:.2f}'), ('nd', 'Net debt ($m), separation then year-end', '{:,.0f}')):
        vals = [fmt.format(x) for x in d[k]]
        print(f"  {lab:30s} " + '  '.join(f'{v:>8s}' for v in vals)); rows.append([name, lab] + vals)
    rows.append([name, '12-month value ($ a share)', f'{val:.2f}', '', ''])
with open(os.path.join(HERE, '..', 'results', 'financials_table.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['company', 'item', '2026E', '2027E', '2028E']); w.writerows(rows)
