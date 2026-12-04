# Is post-spin KBR booking revenue ahead of its right to bill? Under cost-to-cost accounting that shows
# up as contract assets (work done, not yet billable). "Unbilled receivables" inside accounts receivable
# are different: KBR already has the unconditional right to bill them. So split post-spin KBR's
# balances (KBR less Trinzic) and net the customer advances (contract liabilities) against them.
import csv, os
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, '..', 'data')
b = {r['item']: (float(r['jan_2_2026']), float(r['oct_2_2026'])) for r in csv.DictReader(open(os.path.join(D, 'contract_balances.csv')))}
ca = [b['kbr_contract_assets'][i] - b['trinzic_contract_assets'][i] for i in (0, 1)]
cl = [b['kbr_contract_liabilities'][i] - b['trinzic_contract_liabilities'][i] for i in (0, 1)]
ar = [441.0, 709.0]   # receivables_split.py
print(f"post-spin KBR contract assets {ca[0]:.0f} -> {ca[1]:.0f} ({ca[1]-ca[0]:+.0f}m)")
print(f"post-spin KBR contract liabilities (customer advances and billings ahead of work) {cl[0]:.0f} -> {cl[1]:.0f} ({cl[1]-cl[0]:+.0f}m)")
net = [ar[i] + ca[i] - cl[i] for i in (0, 1)]
print(f"receivables + contract assets - contract liabilities {net[0]:.0f} -> {net[1]:.0f} ({net[1]-net[0]:+.0f}m), against {ar[1]-ar[0]:+.0f}m in receivables alone")
print("read: contract assets barely moved, so revenue isn't running ahead of billing; the build is in invoices and unbilled amounts KBR has the right to bill. Customer advances offset about a third of it")
