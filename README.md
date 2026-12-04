# kbr-trinzic-split

This is the data and code behind my Seeking Alpha piece on KBR (December 2026), "KBR: The Split Is Fairly Priced, The Half Keeping The Name Isn't" and a companion macro piece, "Gulf Contractors Show Which Oil States Can Actually Pay".

KBR spins off its government business as Trinzic (TZIC) on January 4, 2027. My trade is long TZIC, short post-spin KBR, put on only after KBR sells or swaps its retained 19.9% TZIC stake, and only when TZIC's upside beats post-spin KBR's by 10 points after the borrow cost (about TZIC $31.23 against my $35.20 TZIC target, at KBR's $37.54 at 12:15 PM ET on December 4, 2026; $29.05 on multiples alone, $33.45 on cash flow alone, pair_bases.py). In four of five past spin-offs with a retained stake, the spun-off company trailed its parent from the first close.

On KBR as a whole I'm at HOLD until the spin: multiples $37.30, cash flow $41.46 in my central case, and $31.89 to $45.47 across the grid in sensitivity_grid.py (6 SELL, 4 HOLD, 2 BUY at $37.54, where the HOLD band is $38.96 to $42.72). After it, TZIC is a HOLD between $26.60 and $38.27 and a BUY below, and post-spin KBR is a SELL while TZIC trades under about $33.06 (ratings_by_half.py). The workbook in model/kbr_trinzic_ratings.xlsx reruns it: change the share of Trinzic's EBITDA that becomes cash, its working capital drain, its standalone costs, post-spin KBR's receivables days or the TZIC price.

## How to run it

Python 3, no extra packages. From anywhere:

    python scripts/tieout.py
    python scripts/debt_relocation.py
    python scripts/rates.py
    python scripts/lng_split.py
    python scripts/trinzic_2027.py
    python scripts/overhead.py
    python scripts/trinzic_value.py
    python scripts/peers.py
    python scripts/precedent.py
    python scripts/insiders.py
    python scripts/definition_change.py
    python scripts/middle_east.py
    python scripts/lng_contract.py
    python scripts/sotp.py
    python scripts/consistent_basis.py
    python scripts/valuation_methods.py
    python scripts/model.py
    python scripts/scenarios.py
    python scripts/trinzic_contracts.py
    python scripts/recompete_history.py
    python scripts/receivables_split.py
    python scripts/aspire_check.py
    python scripts/lng_split_sensitivity.py
    python scripts/rating.py
    python scripts/credit_and_proxy.py
    python scripts/split_valuation.py
    python scripts/tech_margin_history.py
    python scripts/dcf_receivables.py
    python scripts/pair_trade.py
    python scripts/amentum_precedent.py
    python scripts/scenario_weights.py
    python scripts/peer_betas.py
    python scripts/spin_base_rate.py
    python scripts/who_sells_tzic.py
    python scripts/notes_spread.py
    python scripts/peer_and_fcf_sensitivity.py
    python scripts/cross_section.py
    python scripts/sama_liquidity.py
    python scripts/trinzic_cash_conversion.py
    python scripts/financials_table.py
    python scripts/scenarios_by_half.py
    python scripts/trinzic_cash_from_filings.py
    python scripts/stake_discounts.py
    python scripts/receivables_growth_test.py
    python scripts/saudi_2015_backtest.py
    python scripts/pair_sizing.py
    python scripts/standalone_costs.py
    python scripts/ratings_by_half.py
    python scripts/street_bridge.py
    python scripts/build_ratings_workbook.py
    python scripts/trinzic_tax_and_bottom_up.py
    python scripts/contract_balances.py
    python scripts/spin_flows.py
    python scripts/bris_loan_mark.py
    python scripts/spinco_cash_taxes.py
    python scripts/trinzic_cash_bridge.py
    python scripts/sensitivity_grid.py
    python scripts/check_numbers.py path/to/article.md

Run lng_split.py and trinzic_2027.py before sotp.py. They write results/remainco_2027.csv and results/trinzic_2027.csv, which sotp.py reads. The results folder has the output from my own run on 4 December 2026.

## What each script backs up

- tieout.py checks the filing numbers add up (debt tranches, segment totals, Trinzic's trailing EBITDA, the post-spin baseline, the distribution ratio). It stops with an error if any of them don't.
- debt_relocation.py: KBR's $2,557m of gross debt today against $1,720m at Trinzic plus about $0.8bn at KBR on spin day, the cost of each piece of debt from the 0.89% swap to the 7.25% notes, the $955m of swaps ending in January 2027 (about $15m a year extra at today's SOFR), and the interest bill before and after (about $144m, then about $169m, then about $149m).
- lng_split.py: the $143m Plaquemines LNG JV inside the $425m post-spin baseline (34%), the $282m core at 9.7%, STS margin ex-LNG 13.8% in 2021 and 14.0% in 2026E, the 14.2 cent incremental margin, the 2025 equity earnings jump against segment EBITDA, and my 2027E of $400m against KBR's "more than $425m".
- rates.py: the curve on Dec 2 and Trinzic's floating debt (71%, $12.2m a year per point of SOFR, about $10.6m more if SOFR moved up to the 2-year).
- trinzic_2027.py: my Trinzic 2026E ($488m) and 2027E ($473m), the margin history and the 14% of 2027 revenue that has to come from new business (about $720m).
- peers.py: forward EV/EBITDA and EV/Sales for the government services and engineering peers, and the margin each implies.
- precedent.py: Jacobs and Amentum. About $911m cash before the spin, then 19.46m shares swapped for about $312m of debt at $16.50, 17.5% under the $19.99 close.
- insiders.py: the four open-market buys in May 2026 ($30.60 to $32.47, about $945k).
- definition_change.py: the JV add-back KBR started in Q1 2026 ($14m, $13m, $17m), growth as reported and like-for-like by quarter and segment, and the 2026 guidance on the February definition (about $921m to $981m, midpoint about $951m vs $968m in 2025).
- middle_east.py: STS revenue by quarter split into Middle East and the rest, US revenue, fixed-price revenue, and KBR's receivables through 2026.
- lng_contract.py: Venture Global's Plaquemines capital expenditures by quarter against KBR's STS equity earnings. VG's spend fell 83% in the first nine months of 2026 ($4,783m to $814m) while STS equity earnings fell 7% ($140m to $130m), so earnings per dollar of VG spend went from 2.9 cents to 16.0. data/kzjv_contract_timeline.csv lists the contract versions, including the April 2025 rewrite that removed the cost overrun margin cuts and added a catch-up payment.
- overhead.py: the like-for-like gap between KBR as one company and the two standalone numbers, about $70m in nine months and $93m a year.
- trinzic_value.py: what KBR's own debt slide implies for the retained 19.9% Trinzic stake (about $25.50 a share, 7.3x trailing EBITDA) and the peer multiples.
- sotp.py: the same build on KBR's own EBITDA definition, kept for comparison. Trinzic at 8.5x ($31.75 a share, $15.87 per KBR share), post-spin KBR at 8.5x core after the stake swap at a 17.5% discount ($22.57), the $38.60 total, free cash flow yields (7.7% and 8.0%), what the price implies (7.8x my core, 6.7x KBR's $425m) and the multiples grid.
- valuation_methods.py: the four methods (KBR's definition, add-back stripped, joint ventures valued separately, KBR's definition less a range of joint venture debt), the grid for the base method (25 of 30 cells SELL), the P/E range on joint venture earnings, and the joint venture debt at which KBR's own definition becomes a SELL (about $69m).
- model.py and model/kbr_trinzic_model.xlsx: a simple three-statement model for 2027E-2028E (income statement to EPS, cash flow to free cash flow, a cut-down balance sheet with net debt). 2027E EPS before amortization: Trinzic $2.60, post-spin KBR $1.71, $3.01 per KBR share today against $4.02 consensus. The spreadsheet has live formulas, inputs in blue on the Assumptions sheet, and the price target build on the Valuation sheet.
- scenarios.py (earlier base, kept for comparison): bull $46.47, base $34.30, bear $27.30 at 25/50/25, probability-weighted $35.59, and the rating under nine beta and ERP combinations.
- trinzic_contracts.py: the recompete calendar from USAspending.gov. $3.08bn of FY2026 federal prime obligations to KBR's government entities; on the awards that make up 90% of it, $450m sits on contracts or IDIQs that stop taking orders in 2027 and $681m in 2028.
- recompete_history.py: KBR kept a follow-on after 11 of 15 large prime contracts that ended 2016 to mid-2025 (90% by value), using a loose matching rule. At that miss rate about $300m of the 2027-28 obligations would go, ~6% of Trinzic revenue.
- receivables_split.py: KBR's receivables less Trinzic's (from its Form 10). Post-spin KBR's went from $441m to $709m in nine months (+61%) while Trinzic's fell $54m. Receivables sold to banks were $65m at both dates.
- split_valuation.py: the base case. Post-spin KBR's 2027E own operations ($278m) split into an advisory and technology slice ($172m: 30% of $3,190m revenue at 18%) at 12.05x and the rest ($106m) at 6.3x, the midpoints of KBR's own slide 60 ranges. Gives $37.29 a share (Trinzic $30.98 a share, $15.49 per KBR share; post-spin KBR $21.64), the sensitivity table, receivables scenarios (free cash flow $377m back at 64 days, $115m stuck at 94 days, 13.8% and 4.2% yields), like-for-like 2027E EPS of $3.33 against $4.02 consensus, and bull $46.47 / base $37.29 / bear $28.36, weighted $37.36.
- tech_margin_history.py: KBR's Technology Solutions segment 2018-2020 (10-K FY2020): 24% to 27% EBITDA margins after a share of corporate costs, 25.8% on average, on about $325m of revenue. If that business is the same today, my 18% on the $957m slice implies 14% on the advisory rest. Advisory at 17% gives $38.16, a HOLD. The slice needs 19.8% to reach the HOLD line.
- dcf_receivables.py: free cash flow to equity for both halves. Discount rates from peer_betas.py (Trinzic 9.43%, post-spin KBR 10.25%). Post-spin KBR $23.47 / $21.03 / $19.81 if receivables settle at 64 / 84 / 94 days, Trinzic $39.58, total $40.98. It also prints what KBR's own relevered beta would give, for comparison. Also the return each half's cash flows imply at a range of TZIC prices (results/implied_returns.csv).
- pair_trade.py: for TZIC from $22 to $34, the implied price of post-spin KBR (KBR price less the dividend less half a TZIC share), my value of each half (post-spin KBR moves with TZIC because the stake is swapped at market), and the gap after a 0.41% borrow fee. On below $28.84, flat at $30.43.
- amentum_precedent.py: Amentum against Jacobs after the 2024 spin-off. From the first regular-way close Amentum trailed by 42 points over 12 months. From Jacobs' stake swap on March 10, 2025 it led by 46.
- scenario_weights.py: weights from 10/80/10 to 40/20/40 give $37.32 to $37.39.
- peer_betas.py: discount rates from pure plays. 104 weekly returns against each home index, Blume-adjusted, unlevered with net cash floored at zero. Energy and projects (Fluor, Worley, Technip Energies, MAIRE) give post-spin KBR 10.25%. Government services (Leidos, SAIC, CACI, Booz Allen, V2X, Amentum) give Trinzic 9.43%. The same method gives KBR 0.73 raw against Seeking Alpha's 0.71.
- spin_base_rate.py: five spin-offs where the parent kept a stake (Vontier, Kyndryl, GE HealthCare, Solventum, Amentum). Spin-off minus parent over 6 and 12 months from the first regular-way close and from the first stake disposal. From the first close the spin-off trailed in four of five (12-month median -50 points). From the disposal, median about -2 points without GE, ahead in two of four.
- who_sells_tzic.py: KBR's 13F holders and ETF holders by mandate, in TZIC shares, against KBR's 15.67m retained shares. ESG ETFs get about 0.1m TZIC, dividend ETFs 0.5m, S&P 400 funds 4.3m.
- notes_spread.py: Trinzic's 7.25% notes due 2035 against an interpolated 9-year Treasury on pricing day (about 2.24 points if issued at par).
- check_numbers.py: the last check before publishing. Every number in the article has to show up in results/ or data/, or in a short list of figures quoted straight from filings. Whatever is left gets printed for a hand check.
- credit_and_proxy.py: prints what I took from KBR's amended credit agreement, Trinzic's new one (covenants, and no clause I could find that adds JV EBITDA back) and the 2026 proxy (Business Group Adjusted EBITDA weight 20% to 40%).
- aspire_check.py: why Trinzic's JV add-back is small. Aspire Defence's 2025 group accounts (UK Companies House) show GBP 71.2m of financial income against GBP 64.9m of financial expenses, so there's no net interest to add back. Its GBP 1.16bn of debt is non-recourse.
- lng_split_sensitivity.py: the base case if part of the CFO's $115m LNG figure is KBR's own service margin. $34.30 at zero, $34.67 at $60m a year.
- data/epc_margin_terms.csv: KZJV's margin terms before and after April 2025 against Worley's CP2 fixed fee (June 2025).
- consistent_basis.py: the valuation in the post. It takes KBR's share of joint venture interest, tax, D&A and acquisition costs out of both halves (about $49m in STS and $12m in Trinzic's segment for 2026, Q4 at the Q3 rate), rebuilds the 2027 core ($233m in 2026E, $298m in 2027E at a 10.8 cent incremental margin plus $34m of savings), values both halves at 8.5x and gives $33.85 a share, SELL above about $32.61. It also prints the grid and the multiple the price needs (about 9.7x). Peers' reconciliations (Amentum, V2X) don't add back their share of joint venture items, and net debt has no joint venture debt in it, which is why I use this basis.
- peer_and_fcf_sensitivity.py: the two things I'd push on if this were someone else's work. First, what one KBR share is worth with other peer choices: post-spin KBR all at Fluor's 8.2x gives $33.68, all at Jacobs' 13.0x gives $44.32, and Trinzic at 8.1x to 9.5x moves it $36.14 to $40.45. Second, Trinzic's DCF if it only makes 80% of management's cash flow target: $31.66 for Trinzic and $37.02 for the whole share, back under the HOLD line.
- cross_section.py: receivables in days of revenue for KBR, Técnicas Reunidas, Saipem, Fluor and Worley, plus Technip Energies' balance change. Days are the balance over the period's revenue, annualised, times 365. The filings are named in data/contractor_cross_section.csv and listed under Sources.
- sama_liquidity.py: Saudi government and quasi-government deposits at SAMA (431.8bn to 334.7bn, against a 15.1bn fall over the same months a year earlier), bank claims on the public sector (909.9bn to 971.2bn), and the monthly 3M SAIBOR minus repo spread (96bp in October 2026).
- trinzic_cash_conversion.py: why the rating is SELL. Trinzic turned 58.3% of its 2023-25 EBITDA into operating cash flow before interest ($700m on $1,201m, from its Investor Day). Management's 2027-29 target of more than $700m after interest needs about 68.7%. At the historical rate Trinzic makes about 79% of the target, its cash flow value is $31.14 and one KBR share is worth $36.76.
- financials_table.py: each half on its own, 2026E to 2028E: revenue, EBITDA without the add-back, EPS before amortization and net debt, with each half's 12-month value.
- data/contractor_commentary.csv: what Técnicas Reunidas, Saipem, Technip Energies, Worley and KBR said about the Middle East in their H1 or Q3 results, word for word, with links.
- scenarios_by_half.py: bull, base and bear for each half with my odds (Trinzic 25/50/25, post-spin KBR 20/50/30), the probability-weighted values ($30.43, $21.33, $36.71 for one KBR share), the cash conversion that puts KBR back at HOLD (61.5% against 58.3% delivered), what the price pays for post-spin KBR's advisory slice (12.7x with TZIC at $28) and the Street's targets.
- data/index_treatment.csv: S&P's rules for spin-offs from index companies, with links. No announcement for KBR or Trinzic as of Dec 4.
- trinzic_cash_from_filings.py: Trinzic's cash conversion from its own Form 10 cash flow statements instead of the slide. As reported: 31.7% (2023), 42.0% (2024), 94.6% (2025), 84.9% (LTM to Q3 2026). Without 2024's $62m pension payment and 2025's $128m settled change order: 57.5% and 65.8%. The 2023-25 total is $701m, the slide's "about $700 million". Receivables sold and outstanding fell from $135m to $65m, so selling invoices cut operating cash flow in 2024 and 2025 rather than flattering it. It also prints what each conversion does to the rating.
- stake_discounts.py: what parents got when they sold or swapped their retained stake, against the spin-off's last close: Vontier -1.4%, GE HealthCare -3.1%, Solventum -1.0%, Amentum -17.5% (Kyndryl's was an exchange with no offering price). The median of the four is -2.3%. At the median instead of Amentum's 17.5%, one KBR share is worth $37.88.
- sotp.py now uses a 2.25% discount on KBR's stake sale, the median of four priced precedents (stake_discounts.py). Until Dec 4 it used Amentum's 17.5%.
- data/iraq_oil_2026.csv: Iraq's force majeure, exports, revenue and salary delays in 2026, each with who said it and where.
- data/kbr_claims_note5.csv: KBR's unapproved change orders and claims. $14m at October 2, all of it US government work in Trinzic's segment. None in the energy business, so the Middle East build isn't booked claims.
- data/bris_loan_evidence.csv: what's public about the BRIS loan. One public holder (the Comvest fund, $18.7m of term loan). The loan matures October 3, 2030. KBR's partner sold its stake on October 6, 2025, and BRIS paid capital back to its owners before that closed, $79m of it to KBR. KBR then put $115m back in for the welding deal in 2026.
- receivables_growth_test.py (also prints a second basis on full-year 2025 revenue: growth $91m, slower collection $177m): how much of post-spin KBR's receivables build is a bigger business. STS revenue rose from $667m (Q4 2025) to $762m (Q3 2026). At January's 60 days that explains $63m of the $268m build. The other $205m is slower collection. If the rest of STS still collects in 60 days, Middle East receivables are about 119 days of Middle East revenue.
- saudi_2015_backtest.py: Saudi Arabia's 2015-16 arrears in two contractors' books. Al-Khodari, mostly paid by government bodies (73% to 81% of its receivables): receivables more than a year old went SAR 166m, 219m, 305m at end-2015, 2016 and 2017 (25%, 35%, 51% of the book) while total receivables fell from 657m to 593m and revenue fell by two-thirds. Its days of revenue (153 to 417) are printed but mostly measure the falling revenue, so I don't use them. Técnicas Reunidas, then mostly paid by Aramco and SABIC: receivables flat at about EUR 2.4bn in 2016 while revenue grew 14%. I couldn't get Al-Khodari's 2014 balance sheet, so this shows where the arrears landed, not that they showed up first.
- standalone_costs.py: Trinzic's carve-out history doesn't carry the cost of running as its own company. The two halves earn about $93m a year less than KBR as one. My forecast already leaves about $17m of room, and the 2025 base year stays a HOLD up to about $29m more, so the rating holds while Trinzic carries less than about $45m.
- ratings_by_half.py: a rating for each half on its own cost of equity (Trinzic 9.43%, post-spin KBR 10.15%), on multiples and cash flow, as price bands because TZIC has no price yet. TZIC BUY below $26.60, SELL above $38.27. Post-spin KBR SELL above $20.85, which at KBR's $37.54 means TZIC under $33.06. Also Trinzic's band if it carries $23m, $45m or $93m of standalone cost.
- street_bridge.py: the walk from the Street's 2026 EPS ($4.06) to my 2027 ($3.33): LNG -$0.61, two public companies -$0.57, interest -$0.03, operating growth +$0.48. With the spin items in, the Street's flat 2027 would need +$1.18 of operating growth on 5.4% more revenue.
- build_ratings_workbook.py: writes model/kbr_trinzic_ratings.xlsx. Blue cells are inputs; at the defaults it matches ratings_by_half.py.
- trinzic_tax_and_bottom_up.py: Trinzic sat in KBR's consolidated tax return, so KBR paid most of its tax. Current tax $59m, $55m, $71m (2023-25) against $14m, $13m, $13m paid in cash, $145m over three years. With full tax, conversion is 19.0%, 47.0% (2024 without the pension payment) and 52.7% (2025 without the one-off), 46.3% on average, against 68.7% for management's target. Then Trinzic built from its parts: 22.6% of adjusted EBITDA never reached pre-tax cash on average, interest $124m, cash tax $46m, capex $41m, 2027 free cash flow to equity $145m, $31.37 a TZIC share, and one KBR share $37.16 (SELL).
- trinzic_cash_bridge.py: rebuilds Trinzic's 2025 operating cash flow line by line (it ties to the reported $420m), names what sits between adjusted EBITDA and cash (7.1% over 2023-25: leases, other non-cash items, offset by adjusted EBITDA sitting below operating income plus D&A), and measures working capital without the tax KBR settled and the one-offs: -38m, -72m, -101m, or 12.2% of EBITDA a year in 2024-25 without the fall in receivables sold. It then names the drivers: receivables sold fell $29m (2024) and $41m (2025) and have sat at $65m since; payables fell $60m in 2025, which the MD&A says included a contractual repayment by the Aspire Defence subcontracting entities (amount not disclosed, so I use the $48m fall in those entities' liabilities as a proxy); accrued salaries fell $27m and $19m and came back $17m in the first nine months of 2026. Without the factoring unwind and the Aspire repayment the drain is 6.5% of EBITDA, my central case. It also checks leases: D&A includes operating right-of-use amortization ($23m, $27m, $30m), lease payments come out of cash, and lease liabilities aren't in net debt, so nothing is counted twice. And it names the $130m of pension income adjusted EBITDA strips out.
- sensitivity_grid.py: one KBR share across working capital (none to the 2023-25 average) and the non-cash share (best, average, worst year), at the peer and KBR-beta discount rates.
- spinco_cash_taxes.py: carve-out cash taxes against tax expense, and cash taxes once standalone, for Solventum, Vontier, Kyndryl and GE HealthCare from their own 10-K data. Three of four paid almost nothing in the carve-out.
- spinco_tax_study.py: the same test on eleven spin-offs (adds Embecta, GXO, Organon, Fortrea, Veralto, Knife River and Atmus), using current tax rather than total. Median cash tax over current tax 28% in the last carve-out year, 96% in the first full standalone year. Nine of eleven paid under 60% inside the parent. The unpaid tax was a median 14.0 points of EBITDA (4.4 to 28.6, eight companies with the data). Trinzic 2025: 18% and 12.1 points. I didn't compare operating cash flow conversion before and after: impairments, divestiture gains and restructuring move operating income too much in these years.
- estimates_table.py: my 2026E to 2028E for both halves and 12-month targets, TZIC $35.20 and post-spin KBR $21.61 (midpoints of multiples and cash flow). Together $39.21 a KBR share.
- pair_bases.py: the pair entry on three bases for Trinzic's value: multiples ($30.98, TZIC under $29.05), target ($35.20, under $31.23, closes at $32.78) and cash flow ($39.96, under $33.45). The post uses the target.
- contract_balances.py: post-spin KBR's contract assets 224m to 238m (almost flat, so revenue isn't running ahead of billing) and customer advances 229m to 318m, which net the receivables build down from 268m to 193m.
- spin_flows.py: the selling TZIC faces in days of normal volume, using government services peers' turnover (median 1.07% a day, about 0.84m TZIC shares): KBR's stake 18.7 days, MidCap 400 trackers 5.1 days if TZIC goes to the SmallCap 600.
- bris_loan_mark.py: the Comvest fund marks BRIS's term loan at 99.5 cents (98.5 in December).
- data/iraq_edgar_search.csv: what an EDGAR full-text search for Basra Oil Company, Majnoon and Iraqi receivables found (Halliburton's similar Basra Oil Company contract; no filer reports Iraqi receivables).
- data/iraq_payments_evidence.csv: Basra Oil Company's liquidity problems (MEED, May 2026), arrears to West Qurna-2 staff (September), and the finance ministry's $1bn release to contractors (November).
- pair_sizing.py: the pair as a desk would put it on. $0.86 short of post-spin KBR per $1.00 of TZIC (betas 1.10 and 0.94), entry and exit from pair_bases.py (under about $31.23, out around $32.78 on the target basis), stop if the gap widens 10 more points.
- data/alkhodari_2015_2017.csv, data/iraq_activity_q3_2026.csv: the government-paid contractor's receivables, and what Tenaris and Halliburton said about Iraq.
- data/tenaris_q2_2026.csv, data/kbr_majnoon.csv: Tenaris on drilling in Iraq vs Saudi Arabia, and KBR's two Majnoon contracts.
- rating.py: my rating rule. Cost of equity is the 10-year plus beta times Damodaran's implied ERP (8.79% with the Blume-adjusted beta). SELL at 5 points under, BUY at 5 points over.

## Sources

- KBR Q3 2026 earnings release (8-K, 29 Oct 2026): https://www.sec.gov/Archives/edgar/data/1357615/000135761526000194/q326kbr-exhibit991x10022026.htm
- KBR Q3 2026 10-Q: https://www.sec.gov/Archives/edgar/data/1357615/000135761526000196/kbr-20261002.htm
- KBR 2025 10-K: https://www.sec.gov/Archives/edgar/data/1357615/000135761526000051/kbr-20260102.htm
- KBR 10-Qs Q1 and Q2 2026: https://www.sec.gov/Archives/edgar/data/1357615/000135761526000141/kbr-20260403.htm and https://www.sec.gov/Archives/edgar/data/1357615/000135761526000172/kbr-20260703.htm
- KBR Investor Day release and slides (8-K, 11 Nov 2026): https://www.sec.gov/Archives/edgar/data/1357615/000135761526000205/exhibit99-111112026.htm and https://www.sec.gov/Archives/edgar/data/1357615/000135761526000205/exhibit99-211112026.htm
- Trinzic Investor Day release and slides (8-K, 12 Nov 2026): https://www.sec.gov/Archives/edgar/data/1357615/000135761526000207/exhibit99-111122026.htm and https://www.sec.gov/Archives/edgar/data/1357615/000135761526000207/exhibit99-211122026.htm
- KBR 8-K on the credit agreement and Trinzic notes (24 Nov 2026): https://www.sec.gov/Archives/edgar/data/1357615/000114036126045503/ef20086347_8k.htm
- Trinzic Form 10/A information statement (24 Nov 2026): https://www.sec.gov/Archives/edgar/data/2101664/000114036126045514/ny20061458x11_ex99-1.htm
- Venture Global Q3 2026 10-Q (Plaquemines status, KZJV change orders): https://www.sec.gov/Archives/edgar/data/2007855/000200785526000088/vg-20260930.htm
- FRED: SOFR, DGS10, BAMLH0A1HYBBEY, BAMLC0A4CBBBEY, all as of 2 Dec 2026
- Damodaran implied ERP on 1 Dec 2026: https://pages.stern.nyu.edu/~adamodar/
- Prices, peer multiples, beta, dividends and estimates: Seeking Alpha, 3 Dec 2026 close
- KBR Q3 2026 call and Investor Day transcripts (Seeking Alpha)
- Jacobs/Amentum: https://www.sec.gov/Archives/edgar/data/2011286/000162828025012390/amentumholdingsinc-424b4.htm and https://www.sec.gov/Archives/edgar/data/2011286/000201128624000072/amtm-20240927.htm
- Venture Global Q3 2026 call remarks: https://ventureglobal.com/2026/11/10/venture-global-q3-2026-earnings-call-remarks-as-prepared-for-delivery/
- Venture Global 2025 10-K: https://www.sec.gov/Archives/edgar/data/2007855/000200785526000013/vg-20251231.htm
- KZJV Phase 1 and 2 EPC agreements of April 7, 2025 (VG 10-Q Q2 2025, exhibits 10.1 and 10.2): https://www.sec.gov/Archives/edgar/data/2007855/000200785525000042/exhibit101-q22025.htm and https://www.sec.gov/Archives/edgar/data/2007855/000200785525000042/exhibit102-q22025.htm
- Amendments No. 2 and No. 5 to the Phase 1 agreement (VG S-1, exhibits 10.11 and 10.15): https://www.sec.gov/Archives/edgar/data/2007855/000119312524282957/d146310dex1011.htm and https://www.sec.gov/Archives/edgar/data/2007855/000119312524282957/d146310dex1015.htm
- John Hancock Comvest Private Income Fund 10-Q Q3 2026 and 10-K 2025 (BRIS term loan, SOFR + 5.00%, due 10/3/2030): https://www.sec.gov/Archives/edgar/data/1987221/000119312526458730/ck0001987221-20260930.htm
- Amentum and V2X latest earnings releases: https://www.sec.gov/Archives/edgar/data/2011286/000162828026075523/exhibit991-november232026.htm and https://www.sec.gov/Archives/edgar/data/1601548/000160154826000050/v2xq32026pressreleasefin.htm
- USAspending.gov API (spending_by_transaction, spending_by_award, awards), pulled 4 Dec 2026
- Seeking Alpha KBR estimates and valuation metrics, 3 Dec 2026
- KBR press releases: Majnoon (23 Feb 2026), SATORP (12 Mar 2026), Marjan (6 Oct 2026)
- Aspire Defence Holdings Ltd group accounts 2025, UK Companies House company 04730885
- Venture Global reservation of rights in Zachry Holdings' Chapter 11 (S.D. Tex. 24-90377, docket 2726, 9 Apr 2025), via veritaglobal.net/zhi
- Worley CP2 amended EPC (VG 10-Q Q2 2025 exhibit 10.7): https://www.sec.gov/Archives/edgar/data/2007855/000200785525000042/exhibit107-q22025.htm
- KBR Form 4s (May 2026): https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001357615&type=4

## Gulf sources

- Técnicas Reunidas H1 2026 results release: https://www.tecnicasreunidas.es/wp-content/uploads/2026/07/Tecnicas-Reunidas-H1-2026-Results-Release-ENG-FINAL.pdf
- Saipem consolidated financial report at June 30 2026: https://www.saipem.com/sites/default/files/2026-08/Consolidated%20Financial%20Report%202026.pdf
- Technip Energies H1 2026 results: https://www.ten.com/sites/energies/files/2026-07/technip-energies-h1-2026-financial-results.pdf
- Worley FY2026 results presentation: https://announcements.asx.com.au/asxpdf/20260826/pdf/0737bc99yn68rv.pdf
- Fluor Q3 2026 10-Q: https://www.sec.gov/Archives/edgar/data/1124198/000112419826000078/flr-20260930.htm
- SAMA monthly statistical bulletin, October 2026: https://ent.news/2026/11/2276.pdf
- Ministry of Finance Q3 2026 budget report (general reserve 399.5bn), as reported by Saudi Gazette on Nov 3 2026: data/saudi_q3_2026.csv
- Saudi crude exports, JODI via Reuters: data/oil_q3.csv. Saudi 5-year CDS, Investing.com, Dec 2: data/gulf_signals.csv

## Things to be careful with
- The Form 10/A says transactions with KBR sit in net parent investment and in financing activities, and shows $13m of cash tax against $71m of current tax for 2025. I've asked KBR to confirm the tax went through that route. The rebuilt 2025 cash flow ties to the reported total either way, but where exactly the add-back sits inside the working capital lines isn't disclosed.
- The cross-spin tax numbers come from SEC XBRL in each company's 10-K, not from re-reading every Form 10. Vontier's, Kyndryl's, Embecta's and Organon's carve-out years run partly past the spin. Kyndryl's first standalone year is the year to March 2023, where federal current tax isn't tagged, so its current tax is foreign plus state ($238m).
- The Aspire repayment isn't disclosed. $48m is the fall in the Aspire subcontracting entities' total liabilities, a proxy. If it was smaller, more of 2025's drain recurs and the 12.2% row is closer to right. Amentum is left out because its history is the private Amentum's.
- The post-spin KBR SELL depends on the discount rate. At 10.15% from pure-play peers it's worth $21.31 on cash flow; at 7.96% from KBR's own beta relevered, $29.35 at KBR's $37.54, a BUY. dcf_receivables.py prints both.
- The tax adjustment charges Trinzic its full current tax. If it has tax attributes the Form 10 doesn't show, that's too harsh. The last-12-month figure with full tax is an estimate, because the nine-month cash tax isn't disclosed.
- Consensus is Seeking Alpha's normalized EPS; mine is before amortization of acquired intangibles. That's the closest match I can build, not an identical basis. Whether the Street has rebuilt for the spin is my inference from the totals.
- TZIC has no price yet, so the per-half ratings are price bands. Neither half's dividend is set, so dividends are left out of the per-half returns.
- The Iraq evidence is about Basra Oil Company's cash, not KBR's invoices. KBR doesn't split receivables by country.

- The Halliburton line in data/iraq_activity_q3_2026.csv comes from a third-party transcript with garbled names. It isn't used in the post.
- Al-Khodari's 2015 revenue is from Argaam's summary of its results, not the statements I read (which start at the 2016 comparative).

- Trinzic's historical cash flows are carve-out statements. It had almost no interest to pay as part of KBR ($7m in 2025) and its tax and overhead are allocations. The conversion figures are before standalone interest.
- I can't size the BRIS loan. Only one holder files publicly. The timing (a five-year loan maturing October 2030, a partner sale on October 6, 2025, and a payout to owners before it closed) points to a loan that paid for that payout, but that is my reading of the dates.

- The scenario odds are my judgement. The Street targets are Seeking Alpha's sell-side page on Dec 3 (8 analysts, last 90 days), on the whole company before the split.
- The SELL is about 3 points of Trinzic cash conversion from a HOLD. I say so in the post.

- The cash conversion test compares a before-interest history with an after-interest target, so I add back after-tax interest. Slide 45's $700m is a round number and the 2023-25 business wasn't run as a standalone company. Treat the 79% as a range, not a point.
- The contractor quotes are what managements chose to say in results materials. Técnicas Reunidas and Saipem say they're being paid, so I read the Gulf as war disruption and cost disputes, not a state that has stopped paying. KBR's build is mostly billed invoices and I can't say which clients.

- The Gulf section is a reading, not a proof. Contractor receivables move with revenue growth, unbilled milestone work and country mix, and none of these companies split receivables by country. KBR's Middle East includes Iraq. Half-year comparisons flatter the rise when the first half is quieter, so Técnicas Reunidas is June on June. Saipem is December to June only. Fluor is a control and its days rose a little too.
- SAMA's government deposits line is choppy month to month and isn't the Ministry's general reserve. My seasonality check is one prior year (December 2024 to October 2025). The SAIBOR spread is one wide month.

- The spin-off base rate is five cases, chosen because their disposal dates are in filings. Yahoo's adjusted closes are used. GE's window includes its own GE Vernova spin, so that row says more about GE.
- ETF holdings are from etfbeacon.com and the 13F list from Nasdaq's institutional holdings table. 13F double-counts some shares (it sums to more than KBR's share count). The mandate buckets are my own name-based grouping.
- The borrow fee is one broker's (Interactive Brokers, via IBorrowDesk) and can change after the spin.
- I'm not a tax lawyer. The tax matters agreement and employee matters agreement are the forms filed with the Form 10, not signed versions.
- The DCF uses KBR's 10% growth target for 2028 and holds the 2028 margin after that, so it leans on management. Peer betas and leverage are from Yahoo Finance data pulled Dec 4 2026 (KBR's own market cap matched my share count times price, as a check).
- The Amentum precedent is one case, and Amentum was also merging with another business at the time. The daily price data is from Yahoo Finance's chart data (adjusted for dividends), cross-checked on two dates against Nasdaq.
- The pair table ignores any Trinzic dividend and the cost of borrowing post-spin KBR shares.
- The technology margin history is five or more years old and the business has changed since.
- The 30% advisory share is KBR's own round number from Investor Day. The 18% margin is my estimate, because KBR doesn't split out technology licensing or advisory margin. Moving either one moves the rating between SELL and HOLD (see the sensitivity table).
- The 12.05x and 6.3x are midpoints of the ranges KBR picked for its own peer slide. KBR chose those peers, so the ranges may flatter it.
- The receivables days are rough (post-spin KBR receivables over STS revenue). How much of the build is Aramco and how much is Iraq isn't disclosed.
- I read the covenant definitions myself. I didn't find a JV EBITDA add-back clause, but these are long documents and I could have missed one.
- The 2026 bonus targets aren't in the proxy, so I can't say whether they were set on the old EBITDA definition or the new one.
- KBR's gross debt at separation and after the stake sale (about $0.8bn and $0.4bn) are rounded numbers off a slide. The implied Trinzic price swings a lot with them, from about $19 to $32 a share for $0.3bn to $0.5bn.
- KBR's growth and savings steps for 2027 (about $62m and $34m) are read off bar heights on slide 21. KBR didn't give the numbers.
- KBR's interest after the spin is my guess (about 5% on what's left). Trinzic's $129m comes from the Form 10 pro forma.
- Trinzic 2027E EBITDA ($473m) is mine: Q4 2026 at a 9.0% margin on flat revenue, then 2027 revenue after the $200m NASA hole grown 4.5% at a 9.2% margin.
- The 17.5% exchange discount on KBR's stake is borrowed from Jacobs/Amentum. KBR hasn't said what it expects.
- The overhead gap uses three quarters of KBR's full-year 2026E corporate and pension items, so it's approximate.
- The 8.5x multiples and the 12x P/E on joint venture earnings are judgement calls. The grid and the P/E range show what other choices do.
- Non-LNG STS joint venture earnings (~$20m a year) are STS equity earnings less the CFO's $115m LNG figure, annualised. If the CFO's number includes KBR's own service margin on KZJV work, the non-LNG figure is bigger.
- The three-statement model is simple. D&A, the amortization split between the two companies, post-spin KBR's interest rate and working capital are my estimates.
- The recompete history is a loose rule on 15 contracts: same agency, same 4-digit NAICS, a new KBR award within 18 months before to 12 months after the end. It can count an unrelated award as a follow-on and miss a renamed one.
- The USAspending numbers are obligations, not revenue, prime awards only, and task orders can run past an IDIQ's last order date.
- The add-back split by quarter comes from KBR's reconciliations. Q4 2026 is my estimate at the Q3 rate. I treat it all as outside KZJV, which is a Texas LLC building one plant. BRIS's SWAT deal price and debt aren't disclosed, so I can't add the joint venture debt to EV instead, which would be the other way to get both sides on one basis.
- KBR hasn't split the JV add-back by joint venture, so the like-for-like ex-LNG margin is a range (12.4% to 14.0%). The grid shows what other multiples do.
- STS equity earnings include BRIS and the other STS joint ventures, not just KZJV. VG's capital expenditures cover the whole project, not only KZJV's billings. The catch-up amount and the margin percentages are redacted in VG's filings.
- Plaquemines expansion work and other megaprojects are not in my numbers at all.

- The peer sets are mine, built from KBR's slide and the contractors I know. The sensitivity script shows the rating flips both ways inside a reasonable range of choices. The 12.5x government services median includes Booz Allen and others that trade well above anything Trinzic has earned, so I don't use it, but it's in the table.
- The Trinzic DCF only beats its multiples value because of management's cash flow target. At 80% of it, the cash flow value and the multiples value are about the same.

## Corrections

- Dec 4 2026: the price moved from the $36.67 Dec 3 close to $37.54 at midday Dec 4 (data/market_2026_12_03.csv keeps both). Everything that uses the price was rerun. KBR stays a HOLD, but the 12.2% drain row ($38.73) is now a SELL and the grid is 6 SELL, 4 HOLD, 2 BUY.

- Dec 4 2026: an earlier draft of the eleven-spin study used Kyndryl's year to March 2024 as its first standalone year. The first full year is the one to March 2023 (70%, not 104%), and the median standalone figure is 96%, not 99%.
- Dec 4 2026: drafts used 12.2% of EBITDA as Trinzic's recurring working capital drain. That still held the one-off Aspire repayment inside 2025's payables. Without it the drain is 6.5% (an estimate), and my central KBR value goes from $38.73 to $41.46, still a HOLD.

- Dec 4 2026: my first parts model measured the non-cash share of EBITDA after stripping all working capital lines, which also stripped the add-back of the tax KBR settled, so it held the tax gap and then charged tax again. Measured from operating income it's 7.1%, not 22.6%. The tax finding stands; its effect on value was overstated, and the rating goes back to HOLD with working capital as the swing input.
- Dec 4 2026: drafts compared Trinzic's carve-out cash conversion with management's after-tax target. KBR paid most of Trinzic's tax, so the history was overstated by 10 to 13 points a year. With full tax and a cash flow built from the parts, KBR moves from HOLD to SELL and TZIC's SELL line from $35.65 to $30.04.
- Dec 4 2026: drafts measured Al-Khodari's 2015-17 arrears in days of revenue (153 to 417). Its revenue fell by two-thirds, so that mostly measured the denominator; its total receivables fell. The piece now uses the balance more than a year old.
- Dec 4 2026: drafts gave one rating for KBR as a whole, which stops meaning anything on January 4. Each half now has its own.
- Dec 4 2026: drafts said BRIS took on its term loan to buy a welding business in January 2026. The loan was already held at the same size at end-2025 and matures October 2030. KBR's 10-K ties a payout to owners ($79m to KBR) to its partner's exit on October 6, 2025.
- Dec 4 2026: drafts used Trinzic's Investor Day average (58.3%) for cash conversion and rated KBR SELL. The Form 10 cash flow statements show 65.8% in 2025 without one-offs and 84.9% over the last 12 months. Rating back to HOLD.
- Dec 4 2026: the stake discount was Amentum's 17.5%. Four priced precedents have a median of 2.3%.
