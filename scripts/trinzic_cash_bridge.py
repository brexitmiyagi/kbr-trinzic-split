# Rebuilds the bridge from Trinzic's adjusted EBITDA to its operating cash flow, line by line, so each
# piece is named and nothing is counted twice.
#
# What the Form 10/A says about tax: Trinzic was in KBR's consolidated return; taxes are computed on a
# separate return basis; and "the impact of transactions with the Parent is reflected in net parent
# investment ... and as transfers from (to) parent within financing activities." So operating cash flow
# carries only the tax Trinzic paid in cash ($14m, $13m, $13m). Net income deducts current tax ($59m,
# $55m, $71m), so the difference is added back inside operating cash flow's working capital lines.
#
# Correction to my earlier parts model: it measured "EBITDA that never reaches cash" after stripping
# all working capital lines, which also stripped that tax add-back, so the 22.6% figure had the tax gap
# inside it and the model then charged tax again. Measured from operating income instead, the non-cash
# part of adjusted EBITDA is much smaller.
import io, contextlib, os
with contextlib.redirect_stdout(io.StringIO()):
    import trinzic_cash_from_filings as tf
g, eb = tf.g, tf.eb
Y = ('fy2023', 'fy2024', 'fy2025')
wc = ['accounts_receivable_change', 'contract_assets_change', 'accounts_payable_change', 'contract_liabilities_change', 'accrued_salaries_change', 'other_assets_liabilities_change']
tot = dict(adj=0, gaap=0, jv=0, lease=0, other=0, cash=0)
print("year   adj EBITDA  OI+D&A  JV cash-earn  leases  other  = pre-tax cash   non-cash share")
for y in Y:
    gaap = g('operating_income_musd', y) + g('depreciation_amortization_cf', y) + (g('legacy_legal_settlement_musd', y) if y == 'fy2023' else 0)
    jv = g('equity_earnings_cf', y) + g('distributions_from_affiliates', y) + g('payments_from_affiliates_cf', y)
    lease, oth = g('operating_lease_payments_cf', y), g('other_noncash_cf', y)
    cash = gaap + jv + lease + oth
    leak = (eb[y] - cash) / eb[y]
    print(f"{y[2:]}   {eb[y]:9.0f}  {gaap:6.0f}  {jv:11.0f}  {lease:6.0f}  {oth:5.0f}  = {cash:6.0f}         {leak:6.1%}")
    for k, v in (('adj', eb[y]), ('gaap', gaap), ('jv', jv), ('lease', lease), ('other', oth), ('cash', cash)): tot[k] += v
leak_avg = (tot['adj'] - tot['cash']) / tot['adj']
print(f"2023-25: adjusted EBITDA {tot['adj']:.0f}m, pre-tax pre-interest cash before working capital {tot['cash']:.0f}m, non-cash share {leak_avg:.1%}")
print(f"  named: adjusted EBITDA sits {tot['gaap']-tot['adj']:.0f}m below operating income plus D&A; joint ventures paid out {tot['jv']:+.0f}m more than they earned; "
      f"lease payments {tot['lease']:.0f}m; other non-cash items {tot['other']:.0f}m")
# 2025 operating cash flow, piece by piece
y = 'fy2025'
cash = g('operating_income_musd', y) + g('depreciation_amortization_cf', y) + g('equity_earnings_cf', y) + g('distributions_from_affiliates', y) + g('payments_from_affiliates_cf', y) + g('operating_lease_payments_cf', y) + g('other_noncash_cf', y)
cur, paid, intr, onop = g('current_income_tax_musd', y), g('cash_paid_income_taxes_musd', y), g('interest_expense_book', y), g('other_nonoperating_book', y)
wcs = sum(g(k, y) for k in wc); pen = g('pension_funding', y)
ocf_calc = cash - intr + onop - cur + wcs + pen
print(f"\n2025 operating cash flow rebuilt: pre-tax cash {cash:.0f} - interest {intr:.0f} {onop:+.0f} other - current tax {cur:.0f} + working capital lines {wcs:+.0f} {pen:+.0f} pension = {ocf_calc:.0f} (reported {g('ocf_continuing_musd', y):.0f})")
gap = cur - paid
print(f"  the working capital lines hold the {gap:.0f}m of tax not paid in cash and the $128m claim; without both they took {wcs - gap - 128:.0f}m")
print(f"  2025 with full tax, without the claim: {(g('ocf_continuing_musd', y) - 128 - gap)/eb[y]:.1%} of EBITDA; with full tax, without the claim, and working capital flat: {(cash - intr + onop - cur + pen)/eb[y]:.1%}")
eq = g('transfers_parent_equity', y); cf = g('transfers_parent_cash', y)
print(f"  transfers to parent 2025: {eq:.0f}m in equity, {cf:.0f}m in cash (non-cash difference {eq-cf:.0f}m)")

# Working capital, year by year, without the tax add-back and the one-offs, and without the fall in
# receivables sold to the bank (which took cash out of 2024 and 2025 and has since stopped falling)
print("\nworking capital, without the tax add-back and one-offs ($m)")
sold = {'fy2024': g('receivables_sold_outstanding_end', 'fy2024') - g('receivables_sold_outstanding_end', 'fy2023'),
        'fy2025': g('receivables_sold_outstanding_end', 'fy2025') - g('receivables_sold_outstanding_end', 'fy2024')}
drag = {}; drag_xf = {}
for y in Y:
    w = sum(g(k, y) for k in wc) - (g('current_income_tax_musd', y) - g('cash_paid_income_taxes_musd', y)) - (128 if y == 'fy2025' else 0)
    drag[y] = w
    xf = w - sold.get(y, 0.0) if y in sold else None
    drag_xf[y] = xf
    print(f"  {y[2:]}: {w:5.0f}m ({w/eb[y]:6.1%} of EBITDA)" + (f"; without the fall in receivables sold {xf:5.0f}m ({xf/eb[y]:6.1%})" if xf is not None else "; receivables sold change not disclosed for 2023"))
drag_all = -sum(drag.values()) / sum(eb.values())
drag_2425 = -(drag_xf['fy2024'] + drag_xf['fy2025']) / (eb['fy2024'] + eb['fy2025'])
print(f"  2023-25 average drag {drag_all:.1%} of EBITDA; 2024-25 without the factoring unwind {drag_2425:.1%}")

# Leases: is the lease cost already out of adjusted EBITDA? D&A in both the cash flow statement and
# the adjusted EBITDA reconciliation is PP&E depreciation + intangibles amortization + operating ROU
# amortization, so adjusted EBITDA adds back the ROU part of lease cost and lease payments belong in the
# bridge. Check that the three pieces add up to the reported D&A each year.
for y in Y:
    parts = g('depreciation_ppe', y) + g('intangibles_amortization', y) + g('operating_rou_amortization', y)
    print(f"  {y[2:]} D&A {g('depreciation_amortization_cf', y):.0f} = PP&E {g('depreciation_ppe', y):.0f} + intangibles {g('intangibles_amortization', y):.0f} + operating ROU {g('operating_rou_amortization', y):.0f} ({parts:.0f})")
# What separates adjusted EBITDA from operating income + D&A
for y in Y:
    print(f"  {y[2:]} adjusted EBITDA removes pension income {g('pension_benefit_in_adj_ebitda', y):.0f}, adds back acquisition and restructuring {g('acq_integration_restructuring', y):.0f}" + (f" and legacy legal {g('legacy_legal_in_adj_ebitda', y):.0f}" if y == 'fy2024' else ""))
pen3 = sum(g('pension_benefit_in_adj_ebitda', y) for y in Y)
print(f"  pension income removed over 2023-25: {pen3:.0f}m")

# The 2025 working capital drain, piece by piece. The Aspire repayment isn't disclosed; the fall in the
# Aspire subcontracting entities' total liabilities is the best available proxy, and it's an estimate.
aspire = g('aspire_vie_liabilities_end', 'fy2024') - g('aspire_vie_liabilities_end', 'fy2025')
print(f"\n2025 drain {drag['fy2025']:.0f}m: receivables sold fell {sold['fy2025']:.0f}m; Aspire subcontracting liabilities fell {aspire:.0f}m (proxy for the one-off repayment inside payables); "
      f"the rest {drag['fy2025'] - sold['fy2025'] + aspire:.0f}m, which includes accrued salaries of {g('accrued_salaries_change','fy2025'):.0f}m")
print(f"2024 drain {drag['fy2024']:.0f}m: receivables sold fell {sold['fy2024']:.0f}m; accrued salaries {g('accrued_salaries_change','fy2024'):.0f}m (MD&A names it); other assets and liabilities {g('other_assets_liabilities_change','fy2024'):.0f}m")
rec25 = drag['fy2025'] - sold['fy2025'] + aspire
drag_core = -(drag_xf['fy2024'] + rec25) / (eb['fy2024'] + eb['fy2025'])
print(f"recurring drain, 2024-25, without the factoring unwind and the Aspire repayment: {drag_core:.1%} of EBITDA (estimate)")
