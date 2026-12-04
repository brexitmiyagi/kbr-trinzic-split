# The two documents I read for this version: the credit agreements and the 2026 proxy.
# Neither has a number I calculate with, so this just prints what I took from them.
import csv, os
HERE = os.path.dirname(os.path.abspath(__file__))
def rows(name):
    with open(os.path.join(HERE, '..', 'data', name)) as f:
        return list(csv.DictReader(f))
print("covenants (both build Consolidated EBITDA from GAAP net income; I found no clause adding JV EBITDA back)")
for r in rows('credit_agreement_covenants.csv'):
    print(f"  {r['borrower']:8} {r['test']:42} {r['limit']:6} {r['period']}")
print("\n2026 short-term incentive weights (2026 targets not disclosed)")
for r in rows('proxy_sti_weights.csv'):
    print(f"  {r['group'][:22]:22} {r['metric']:48} {r['weight_2025'] or '-':>4} -> {r['weight_2026']}")
print("\nadvisory split inputs")
for r in rows('advisory_split_inputs.csv'):
    print(f"  {r['input']:38} {r['value']:7} {r['source']}")
