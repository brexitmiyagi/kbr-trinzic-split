# Builds model/kbr_trinzic_ratings.xlsx: a workbook a reader can change. Blue cells are inputs.
# Change Trinzic's cash conversion, its standalone costs, post-spin KBR's receivables days or the TZIC
# price, and each half's value and rating update. Inputs come from the scripts in this folder.
import io, contextlib, os
with contextlib.redirect_stdout(io.StringIO()):
    import model as md, dcf_receivables as dr, trinzic_cash_conversion as tc, sotp, valuation_methods as vm
    import scenarios_by_half as sb, trinzic_cash_from_filings as tf, peer_betas as pb, trinzic_tax_and_bottom_up as bu, trinzic_cash_bridge as cbr
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.comments import Comment
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'model', 'kbr_trinzic_ratings.xlsx')
F = 'Arial'
blue, black, bold = Font(name=F, color='0000FF'), Font(name=F), Font(name=F, bold=True)
green = Font(name=F, color='008000')
yellow = PatternFill('solid', start_color='FFFF00')
wb = Workbook()
ws = wb.active; ws.title = 'Inputs'
ws.column_dimensions['A'].width = 58; ws.column_dimensions['B'].width = 14; ws.column_dimensions['C'].width = 70
conv25 = (tf.g('ocf_continuing_musd', 'fy2025') - 128) / tf.eb['fy2025']
rows = [
    ('Market', None, None, None),
    ('KBR share price ($)', vm.PRICE, 'Seeking Alpha, 12:15 PM ET Dec 4, 2026 (intraday)', '0.00'),
    ('KBR dividend still attached ($, set 0 after the Dec 15 ex-date)', sotp.DIV, 'Quarterly dividend, ex Dec 15 2026', '0.000'),
    ('TZIC shares per KBR share', sotp.RATIO, 'Form 10 distribution ratio', '0.00'),
    ('TZIC price to test ($)', 28.0, 'No TZIC price yet: try your own', '0.00'),
    ('Rating band around cost of equity (points)', 0.05, 'HOLD if 12-month return is within this of the cost of equity', '0.0%'),
    ('Tax rate', vm.TAX, 'KBR 9M 2026 effective rate', '0.0%'),
    ('Trinzic', None, None, None),
    ('Trinzic: share of adjusted EBITDA that becomes pre-tax cash', 1 - cbr.leak_avg, '2023-25 average 92.9%; 2025 94.8%, 2024 84.0% (trinzic_cash_bridge.py)', '0.0%'),
    ('Trinzic: working capital each year (% of EBITDA)', cbr.drag_core, '2024-25 without the factoring unwind and Aspire repayment 6.5% (estimate); without factoring only 12.2%; 2023-25 average 17.6%', '0.0%'),
    ('Trinzic standalone cost beyond the forecast ($m a year, pre-tax)', 0.0, 'Two halves together lose about $93m a year vs one KBR; my forecast already leaves about $17m', '#,##0'),
    ('Trinzic EBITDA 2027E ($m)', tc.e[0], 'trinzic_2027.py less the JV add-back', '#,##0.0'),
    ('Trinzic EBITDA growth 2028-29', 0.04, 'trinzic_cash_conversion.py', '0.0%'),
    ('Trinzic growth 2030-31', 0.03, 'dcf_receivables.py', '0.0%'),
    ('Trinzic revenue 2026E ($m)', 5120.0, 'trinzic_2027.py', '#,##0.0'),
    ('Trinzic revenue 2027E ($m)', md.tz['rev27'], 'trinzic_2027.py', '#,##0.0'),
    ('Trinzic D&A 2027E ($m)', md.tz['da'], 'model.py, scales with revenue', '#,##0.0'),
    ('Trinzic cash interest ($m a year)', md.tz['int'], 'Form 10 pro forma, nine months x 4/3', '#,##0.0'),
    ('Trinzic share of tax paid in cash now (current / total)', bu.cur_share, 'Form 10 tax note, 2023-25. As a standalone it pays all of it', '0%'),
    ('Trinzic working capital (% of extra revenue)', bu.nwc_int, 'Receivables + contract assets - payables - contract liabilities, Oct 2 2026', '0.0%'),
    ('Trinzic capex (% of revenue)', 0.008, 'model.py (history about 0.5%)', '0.0%'),
    ('Trinzic cost of equity', pb.COE_TZ, 'Government services peers, relevered (peer_betas.py)', '0.00%'),
    ('TZIC shares (m)', sotp.TSH, 'Form 10', '#,##0.0'),
    ('Post-spin KBR', None, None, None),
    ('Post-spin KBR receivables, days of revenue by end-2027', 84, '64 = January pace, 94 = October. Middle East collections drive it', '0'),
    ('Post-spin KBR receivables now ($m)', dr.REC_NOW, 'KBR less Trinzic, Oct 2 2026', '#,##0'),
    ('Post-spin KBR revenue 2027E ($m)', md.rc['rev27'], 'model.py', '#,##0.0'),
    ('Post-spin KBR revenue 2028E ($m)', md.rc['rev28'], 'model.py (+10%)', '#,##0.0'),
    ('Post-spin KBR revenue growth 2029-31', 0.05, 'dcf_receivables.py', '0.0%'),
    ('Post-spin KBR EBITDA 2027E ($m)', md.rc['ebitda27'], 'model.py (incl. $43m of LNG)', '#,##0.0'),
    ('Post-spin KBR EBITDA 2028E ($m)', md.rc['ebitda28'], 'model.py (no LNG)', '#,##0.0'),
    ('Post-spin KBR D&A 2027E ($m)', md.rc['da'], 'model.py, scales with revenue', '#,##0.0'),
    ('Post-spin KBR interest ($m a year)', md.rc['int'], 'About $400m of debt after the stake sale', '#,##0.0'),
    ('Post-spin KBR capex (% of revenue)', 0.01, 'model.py', '0.0%'),
    ('Post-spin KBR cost of equity', pb.COE_RC, 'Fluor, Worley, Technip Energies, MAIRE, relevered', '0.00%'),
    ('KBR shares (m)', sotp.SH, '10-Q cover', '#,##0.0'),
    ('Terminal growth', dr.G_TERM, 'dcf_receivables.py', '0.0%'),
    ('Multiples values (from scenarios_by_half.py)', None, None, None),
    ('Trinzic bull ($ a share)', sb.tz['bull'], '9.5x (Leidos)', '0.00'),
    ('Trinzic base ($ a share)', sb.tz['base'], '8.5x', '0.00'),
    ('Trinzic bear ($ a share)', sb.tz['bear'], '7.5x and EBITDA -5%', '0.00'),
    ('Trinzic odds bull / base / bear', None, None, None),
    ('  bull', 0.25, 'my judgement', '0%'), ('  base', 0.50, '', '0%'), ('  bear', 0.25, '', '0%'),
    ('Post-spin KBR bull ($ a share)', sb.rc['bull'], 'advisory 14.9x at 20% margin', '0.00'),
    ('Post-spin KBR base ($ a share)', sb.rc['base'], 'advisory 12.05x at 18%, rest 6.3x', '0.00'),
    ('Post-spin KBR bear ($ a share)', sb.rc['bear'], 'advisory 9.2x, rest 6.0x, no LNG', '0.00'),
    ('Post-spin KBR odds', None, None, None),
    ('  bull', 0.20, 'my judgement', '0%'), ('  base', 0.50, '', '0%'), ('  bear', 0.30, '', '0%'),
]
ref = {}
ws['A1'] = 'KBR / Trinzic: a rating for each half'; ws['A1'].font = Font(name=F, bold=True, size=13)
ws['A2'] = 'Blue cells are inputs; yellow are the ones that decide the ratings. Everything else is a formula. Sameer Shahzad, Dec 2026. Not investment advice.'
ws['A2'].font = black
r = 4
key = {'Trinzic: share of adjusted EBITDA that becomes pre-tax cash', 'Trinzic: working capital each year (% of EBITDA)', 'Trinzic standalone cost beyond the forecast ($m a year, pre-tax)',
       'Post-spin KBR receivables, days of revenue by end-2027', 'TZIC price to test ($)'}
for lab, val, src, fmt in rows:
    ws.cell(r, 1, lab)
    if val is None:
        ws.cell(r, 1).font = bold
    else:
        c = ws.cell(r, 2, val); c.font = blue; c.number_format = fmt
        if lab in key: c.fill = yellow
        ws.cell(r, 3, src).font = black; ws.cell(r, 1).font = black
        name = lab if not lab.startswith('  ') else None
        ref[lab if name else f'{rows[[x[0] for x in rows].index(lab)][0]}@{r}'] = f'Inputs!$B${r}'
    r += 1
# odds rows: find by position
def find(label, after):
    for i in range(4, r):
        if ws.cell(i, 1).value == label and i > after: return f'Inputs!$B${i}'
tz_odds_row = [i for i in range(4, r) if ws.cell(i, 1).value == 'Trinzic odds bull / base / bear'][0]
rc_odds_row = [i for i in range(4, r) if ws.cell(i, 1).value == 'Post-spin KBR odds'][0]
odds = {'tz': [find('  bull', tz_odds_row), find('  base', tz_odds_row), find('  bear', tz_odds_row)],
        'rc': [find('  bull', rc_odds_row), find('  base', rc_odds_row), find('  bear', rc_odds_row)]}
I = lambda lab: ref[lab]

# Model sheet
m = wb.create_sheet('Model')
m.column_dimensions['A'].width = 52
for col in 'BCDEFG': m.column_dimensions[col].width = 12
m['A1'] = 'Cash flow build ($m)'; m['A1'].font = Font(name=F, bold=True, size=13)
years = [2027, 2028, 2029, 2030, 2031]; cols = ['B', 'C', 'D', 'E', 'F']
m['A3'] = 'Trinzic (built from the parts, full cash tax)'; m['A3'].font = bold
for c, y in zip(cols, years): m[f'{c}3'] = str(y); m[f'{c}3'].font = bold
gr1, gr2 = I('Trinzic EBITDA growth 2028-29'), I('Trinzic growth 2030-31')
m['A4'] = 'Revenue'
m['B4'] = f"={I('Trinzic revenue 2027E ($m)')}"; m['C4'] = f"=B4*(1+{gr1})"; m['D4'] = f"=C4*(1+{gr1})"; m['E4'] = f"=D4*(1+{gr2})"; m['F4'] = f"=E4*(1+{gr2})"
m['A5'] = 'EBITDA less standalone cost'
sc = I('Trinzic standalone cost beyond the forecast ($m a year, pre-tax)')
m['B5'] = f"={I('Trinzic EBITDA 2027E ($m)')}-{sc}"
m['C5'] = f"={I('Trinzic EBITDA 2027E ($m)')}*(1+{gr1})-{sc}"; m['D5'] = f"={I('Trinzic EBITDA 2027E ($m)')}*(1+{gr1})^2-{sc}"
m['E5'] = f"=(D5+{sc})*(1+{gr2})-{sc}"; m['F5'] = f"=(E5+{sc})*(1+{gr2})-{sc}"
m['A6'] = 'Pre-tax, pre-interest cash'
for c in 'BCDEF': m[f'{c}6'] = f"={c}5*{I('Trinzic: share of adjusted EBITDA that becomes pre-tax cash')}"
m['A7'] = 'Cash interest'
for c in 'BCDEF': m[f'{c}7'] = f"={I('Trinzic cash interest ($m a year)')}"
m['A8'] = 'Cash tax'
for c in 'BCDEF': m[f'{c}8'] = f"=MAX(0,{c}5-{I('Trinzic D&A 2027E ($m)')}*{c}4/$B$4-{c}7)*{I('Tax rate')}*{I('Trinzic share of tax paid in cash now (current / total)')}"
m['A9'] = 'Capex'
for c in 'BCDEF': m[f'{c}9'] = f"={I('Trinzic capex (% of revenue)')}*{c}4"
m['A10'] = 'Working capital on growth'
m['B10'] = f"={I('Trinzic working capital (% of extra revenue)')}*(B4-{I('Trinzic revenue 2026E ($m)')})+{I('Trinzic: working capital each year (% of EBITDA)')}*B5"
for p_, c in zip('BCDE', 'CDEF'): m[f'{c}10'] = f"={I('Trinzic working capital (% of extra revenue)')}*({c}4-{p_}4)+{I('Trinzic: working capital each year (% of EBITDA)')}*{c}5"
m['A11'] = 'Free cash flow to equity'
for c in 'BCDEF': m[f'{c}11'] = f"={c}6-{c}7-{c}8-{c}9-{c}10"
r_tz, g = I('Trinzic cost of equity'), I('Terminal growth')
m['A12'] = 'Value at end-2027, $ a TZIC share (2027 cash in hand)'
m['B12'] = (f"=(B11+C11/(1+{r_tz})+D11/(1+{r_tz})^2+E11/(1+{r_tz})^3+F11/(1+{r_tz})^4"
           f"+F11*(1+{g})/({r_tz}-{g})/(1+{r_tz})^4)/{I('TZIC shares (m)')}")
m['B12'].number_format = '$0.00'; m['A12'].font = bold
m['A14'] = 'Post-spin KBR'; m['A14'].font = bold
for c, y in zip(cols, years): m[f'{c}14'] = str(y); m[f'{c}14'].font = bold
m['A15'] = 'Revenue'
m['B15'] = f"={I('Post-spin KBR revenue 2027E ($m)')}"; m['C15'] = f"={I('Post-spin KBR revenue 2028E ($m)')}"
for p_, c in zip('CDE', 'DEF'): m[f'{c}15'] = f"={p_}15*(1+{I('Post-spin KBR revenue growth 2029-31')})"
m['A16'] = 'EBITDA (2029 on at the 2028 margin)'
m['B16'] = f"={I('Post-spin KBR EBITDA 2027E ($m)')}"; m['C16'] = f"={I('Post-spin KBR EBITDA 2028E ($m)')}"
for c in 'DEF': m[f'{c}16'] = f"={c}15*$C$16/$C$15"
m['A17'] = 'D&A'
for c in 'BCDEF': m[f'{c}17'] = f"={I('Post-spin KBR D&A 2027E ($m)')}*{c}15/$B$15"
m['A18'] = 'Net income'
for c in 'BCDEF': m[f'{c}18'] = f"=({c}16-{c}17-{I('Post-spin KBR interest ($m a year)')})*(1-{I('Tax rate')})"
m['A19'] = 'Receivables at year-end'
for c in 'BCDEF': m[f'{c}19'] = f"={c}15*{I('Post-spin KBR receivables, days of revenue by end-2027')}/365"
m['A20'] = 'Change in receivables'
m['B20'] = f"=B19-{I('Post-spin KBR receivables now ($m)')}"
for p_, c in zip('BCDE', 'CDEF'): m[f'{c}20'] = f"={c}19-{p_}19"
m['A21'] = 'Free cash flow to equity'
for c in 'BCDEF': m[f'{c}21'] = f"={c}18+{c}17-{I('Post-spin KBR capex (% of revenue)')}*{c}15-{c}20"
r_rc = I('Post-spin KBR cost of equity')
m['A22'] = 'Value at end-2027, $ a share (2027 cash in hand)'
m['B22'] = (f"=(B21+C21/(1+{r_rc})+D21/(1+{r_rc})^2+E21/(1+{r_rc})^3+F21/(1+{r_rc})^4"
            f"+F21*(1+{g})/({r_rc}-{g})/(1+{r_rc})^4)/{I('KBR shares (m)')}")
m['B22'].number_format = '$0.00'; m['A22'].font = bold
for rr in (4, 5, 6, 7, 8, 9, 10, 11, 15, 16, 17, 18, 19, 20, 21):
    for c in 'BCDEF':
        m[f'{c}{rr}'].number_format = '#,##0;(#,##0);-'

# Ratings sheet
v = wb.create_sheet('Ratings', 0)
v.column_dimensions['A'].width = 46
for col in 'BCD': v.column_dimensions[col].width = 16
v['A1'] = 'Rating for each half'; v['A1'].font = Font(name=F, bold=True, size=13)
v['A2'] = 'Rule: HOLD if the 12-month return to my value is within the band of that half\'s cost of equity. If the two methods disagree, the less extreme rating is published.'
hdr = ['', 'Trinzic (TZIC)', 'Post-spin KBR']
for i, h in enumerate(hdr): v.cell(4, i + 1, h).font = bold
band = I('Rating band around cost of equity (points)')
v['A5'] = 'Price ($)'
v['B5'] = f"={I('TZIC price to test ($)')}"
v['C5'] = f"={I('KBR share price ($)')}-{I('KBR dividend still attached ($, set 0 after the Dec 15 ex-date)')}-{I('TZIC shares per KBR share')}*B5"
v['D5'] = 'post-spin KBR price is what KBR\'s price implies at that TZIC price'
v['A6'] = 'Cost of equity'
v['B6'] = f"={I('Trinzic cost of equity')}"; v['C6'] = f"={I('Post-spin KBR cost of equity')}"
tzo, rco = odds['tz'], odds['rc']
v['A7'] = 'Value on multiples, odds-weighted ($)'
v['B7'] = f"={I('Trinzic bull ($ a share)')}*{tzo[0]}+{I('Trinzic base ($ a share)')}*{tzo[1]}+{I('Trinzic bear ($ a share)')}*{tzo[2]}"
v['C7'] = f"={I('Post-spin KBR bull ($ a share)')}*{rco[0]}+{I('Post-spin KBR base ($ a share)')}*{rco[1]}+{I('Post-spin KBR bear ($ a share)')}*{rco[2]}"
v['A8'] = 'Value on cash flow ($)'
v['B8'] = '=Model!B12'; v['C8'] = '=Model!B22'
v['A9'] = 'Return on multiples'; v['B9'] = '=B7/B5-1'; v['C9'] = '=C7/C5-1'
v['A10'] = 'Return on cash flow'; v['B10'] = '=B8/B5-1'; v['C10'] = '=C8/C5-1'
for rr, src in ((11, 9), (12, 10)):
    v[f'A{rr}'] = 'Rating on ' + ('multiples' if rr == 11 else 'cash flow')
    for c in 'BC':
        v[f'{c}{rr}'] = f'=IF({c}{src}>{c}$6+{band},"BUY",IF({c}{src}<{c}$6-{band},"SELL","HOLD"))'
v['A13'] = 'Published rating'; v['A13'].font = bold
for c in 'BC':
    v[f'{c}13'] = f'=IF({c}11={c}12,{c}11,"HOLD")'; v[f'{c}13'].font = bold
v['A15'] = 'BUY below ($, both methods)'
v['A16'] = 'SELL above ($, both methods)'
for c in 'BC':
    v[f'{c}15'] = f'=MIN({c}7,{c}8)/(1+{c}6+{band})'
    v[f'{c}16'] = f'=MAX({c}7,{c}8)/(1+{c}6-{band})'
v['A18'] = 'TZIC price below which post-spin KBR is a SELL on both methods'
v['B18'] = f"=({I('KBR share price ($)')}-{I('KBR dividend still attached ($, set 0 after the Dec 15 ex-date)')}-MAX(C7,C8)/(1+C6-{band}))/{I('TZIC shares per KBR share')}"
for rr in (5, 7, 8, 15, 16): 
    for c in 'BC': v[f'{c}{rr}'].number_format = '$0.00'
v['B18'].number_format = '$0.00'
for rr in (6, 9, 10):
    for c in 'BC': v[f'{c}{rr}'].number_format = '0.0%'
v['A20'] = 'Check against the scripts (should match when inputs are at their defaults)'
v['A21'] = 'ratings_by_half.py: Trinzic cash flow $39.96 (built from the parts, 6.5% working capital drain), post-spin KBR cash flow $21.31 at 84 days, multiples $30.43 and $21.92'
for ws_ in wb.worksheets:
    for row in ws_.iter_rows():
        for c in row:
            if c.font is None or c.font.name != F:
                c.font = Font(name=F, bold=c.font.bold if c.font else False, color=c.font.color if c.font else None, size=c.font.size if c.font else 11)
wb.save(OUT)
print('saved', os.path.relpath(OUT, os.path.join(HERE, '..')))
