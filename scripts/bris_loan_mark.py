# Where the one public holder of BRIS's term loan marks it. A loan marked well under par would be a
# credit warning on the joint venture behind part of KBR's EBITDA add-back. This one isn't.
import csv, os
HERE = os.path.dirname(os.path.abspath(__file__))
B = {r['item']: r['value'] for r in csv.DictReader(open(os.path.join(HERE, '..', 'data', 'bris_loan_evidence.csv')))}
par = float(B['comvest_term_loan_principal_2026_09_30_kusd'])
for lab, k in (("Dec 31 2025", 'comvest_term_loan_fair_value_2025_12_31_kusd'), ("Sep 30 2026", 'comvest_term_loan_fair_value_2026_09_30_kusd')):
    fv = float(B[k]); print(f"{lab}: fair value {fv:,.0f}k on {par:,.0f}k principal = {fv/par*100:.1f} cents on the dollar")
