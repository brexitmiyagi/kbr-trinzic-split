# Why Trinzic's JV add-back is only ~$12m a year when Aspire Defence carries about GBP 1.16bn of bonds and loans.
# From Aspire Defence Holdings' 2025 group accounts (UK Companies House): its interest bill is more than covered
# by interest income on the PFI finance asset, so net financing is income, not cost. If KBR adds back its share
# of net interest, there's almost nothing to add. Tax and the small D&A of a finance-asset concession are what's left.
import os, csv
HERE = os.path.dirname(os.path.abspath(__file__))
a = {r['item']: float(r['gbp_thousands']) for r in csv.DictReader(open(os.path.join(HERE, '..', 'data', 'aspire_defence_2025.csv')))}
s = a['kbr_share_pct'] / 100
debt = a['borrowings_current_2025'] + a['borrowings_noncurrent_2025']
print(f"Aspire borrowings GBP {debt/1000:,.0f}m; KBR's 45% GBP {s*debt/1000:,.0f}m (non-recourse, serviced from project revenue)")
print(f"financial expenses GBP {a['financial_expenses_2025']/1000:.1f}m vs financial income GBP {a['financial_income_2025']/1000:.1f}m: net financing GBP {(a['financial_income_2025']-a['financial_expenses_2025'])/1000:+.1f}m")
print(f"KBR share of gross interest GBP {s*a['financial_expenses_2025']/1000:.1f}m; of tax GBP {s*a['taxation_2025']/1000:.1f}m; of profit before tax GBP {s*a['profit_before_tax_2025']/1000:.1f}m")
