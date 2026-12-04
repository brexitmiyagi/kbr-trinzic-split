# My 12-month value for one KBR share today = half a Trinzic share + one post-spin KBR share (+ the December dividend).
# Multiples: Trinzic 8.5x, between Amentum (8.1x) and V2X (9.4x), the two levered services peers.
# Post-spin KBR core 8.5x: a touch above Fluor (8.2x). The growth is Middle East fixed-price work, which KBR's own
# slide 60 puts at 6.0x-6.6x (Fluor, Worley); Jacobs is 13.0x. The leftover LNG JV earnings get 1x because they stop.
import os, csv
from load import M, Q, T, R
HERE = os.path.dirname(os.path.abspath(__file__))
def res(name):
    return {r['item']: float(r['musd']) for r in csv.DictReader(open(os.path.join(HERE, '..', 'results', name)))}
rc = res('remainco_2027.csv'); tz = res('trinzic_2027.csv')
PRICE = M['kbr_price_2026_12_04_1215et']; SH = M['kbr_shares_2026_10_21'] / 1e6
TSH = T['trinzic_shares_issued'] / 1e6; RATIO = T['distribution_ratio_trinzic_per_kbr']
DIV = M['kbr_quarterly_dividend']
TR27 = tz['ebitda_2027e']
TR_ND = T['net_leverage_at_separation_x'] * T['ltm_adj_ebitda_q3_2026_musd']
TR_CASH = T['notes_musd'] + T['tla_musd'] + T['tlb_musd'] - TR_ND
TM, RM = 8.5, 8.5
EXD = 0.0225  # exchange discount on the retained stake: median of four priced parent disposals (stake_discounts.py); Amentum alone was 17.5%

def value(tm=TM, rm=RM, core=None):
    teq = tm * TR27 - TR_ND; tps = teq / TSH
    stake = teq * T['max_retained_pct'] / 100 * (1 - EXD)
    core = rc['core_2027e_mine'] if core is None else core
    ev = rm * core + rc['lng_2027e']
    nd = Q['net_debt_2026_10_02'] + TR_CASH - T['internal_cash_distribution_musd'] - stake
    req = ev - nd; rps = req / SH
    return tps * RATIO, rps, tps * RATIO + rps + DIV, dict(teq=teq, tps=tps, stake=stake, ev=ev, nd=nd, req=req, tev=tm*TR27)

if __name__ == '__main__':
    a, b, tot, d = value()
    print(f"Trinzic: {TM}x x {TR27:.0f}m = EV {d['tev']:.0f}m, less net debt {TR_ND:.0f}m = equity {d['teq']:.0f}m, ${d['tps']:.2f} a share, ${a:.2f} per KBR share")
    print(f"KBR's 19.9% stake: {d['teq']*0.199:.0f}m at my value, {d['stake']:.0f}m after a {EXD:.1%} exchange discount (cost {d['teq']*0.199-d['stake']:.0f}m, ${(d['teq']*0.199-d['stake'])/SH:.2f} a KBR share)")
    print(f"post-spin KBR: {RM}x x core {rc['core_2027e_mine']:.0f}m + LNG {rc['lng_2027e']:.0f}m = EV {d['ev']:.0f}m; net debt {Q['net_debt_2026_10_02']:.0f} + {TR_CASH:.0f} - {T['internal_cash_distribution_musd']:.0f} - {d['stake']:.0f} = {d['nd']:.0f}m; equity {d['req']:.0f}m, ${b:.2f} a share")
    print(f"value per KBR share: {a:.2f} + {b:.2f} + {DIV:.3f} = ${tot:.2f} vs ${PRICE:.2f} ({tot/PRICE-1:+.1%})")
    # free cash flow cross-checks
    tr_ocf = T['target_cum_ocf_2027_29_musd'] / 3; tr_capex = 0.008 * tz['revenue_2027e']
    tr_fcf = tr_ocf - tr_capex
    print(f"\nTrinzic FCF check: >{T['target_cum_ocf_2027_29_musd']:.0f}m OCF over 3 years = {tr_ocf:.0f}m a year, capex under 1% of revenue (~{tr_capex:.0f}m) -> FCF ~{tr_fcf:.0f}m = {tr_fcf/d['teq']:.1%} yield on my equity value")
    adj_ni = (R['target_2027e_ebitda_musd'] - 39 - 20) * (1 - 0.27)
    rc_fcf = 0.85 * adj_ni
    print(f"post-spin KBR FCF check: (425 EBITDA - 39 D&A - ~20 interest) x 0.73 = adj NI {adj_ni:.0f}m, x 85% conversion target = {rc_fcf:.0f}m = {rc_fcf/d['req']:.1%} yield on my equity value (includes ~{rc['lng_2027e']:.0f}m of LNG that stops)")
    a2, b2, tot2, _ = value(core=R['target_2027e_ebitda_musd'] - rc['lng_2027e'])
    print(f"on KBR's own 2027 number (core {R['target_2027e_ebitda_musd']-rc['lng_2027e']:.0f}m): ${tot2:.2f} ({tot2/PRICE-1:+.1%})")
    implied_eq = (PRICE - DIV - a) * SH; implied_ev = implied_eq + d['nd']
    print(f"\nprice-implied post-spin KBR (Trinzic at {TM}x): equity {implied_eq:.0f}m, EV {implied_ev:.0f}m")
    print(f"  = {(implied_ev-rc['lng_2027e'])/rc['core_2027e_mine']:.1f}x my core, {implied_ev/R['target_2027e_ebitda_musd']:.1f}x KBR's >425m, {(implied_ev-rc['lng_2027e'])/(R['post_spin_baseline_2026e_musd']-143):.1f}x the 282m 2026 core")
    tms = [7.5, 8.0, 8.5, 9.0, 9.5, 10.0]; rms = [7.5, 8.0, 8.5, 9.0, 9.5, 10.0, 10.5]
    with open(os.path.join(HERE, '..', 'results', 'sotp_grid.csv'), 'w') as f:
        f.write('remainco_multiple,' + ','.join(f'trinzic_{t}x' for t in tms) + '\n')
        print('\nvalue per KBR share, post-spin KBR multiple (rows) x Trinzic multiple (cols)')
        print('       ' + ''.join(f'{t:>8.1f}x' for t in tms))
        for rm in rms:
            vals = [value(t, rm)[2] for t in tms]
            f.write(f'{rm},' + ','.join(f'{v:.2f}' for v in vals) + '\n')
            print(f'{rm:>6.1f}x' + ''.join(f'{v:>9.2f}' for v in vals))
