# The rating rule I use on every piece: SELL when the expected 12-month total return is at least
# 5 points under the cost of equity, BUY when at least 5 points over, HOLD in between.
from load import M
from sotp import value
PRICE = M['kbr_price_2026_12_04_1215et']
beta_adj = 0.67 * M['kbr_beta_24m'] + 0.33
erp = M['damodaran_implied_erp_2026_12_01'] / 100
rf = M['dgs10_2026_12_02'] / 100
for label, b in (('Blume-adjusted 24m beta', beta_adj), ('raw 24m beta', M['kbr_beta_24m'])):
    coe = rf + b * erp
    _, _, v, _ = value()
    tr = v / PRICE - 1
    verdict = 'SELL' if tr <= coe - 0.05 else ('BUY' if tr >= coe + 0.05 else 'HOLD')
    print(f"{label} {b:.2f}: cost of equity {coe:.2%}, value ${v:.2f}, return {tr:+.1%}, SELL line {coe-0.05:+.2%}, BUY line {coe+0.05:+.2%} -> {verdict}")
    print(f"   SELL above ${v/(1+coe-0.05):.2f}, BUY below ${v/(1+coe+0.05):.2f}")
