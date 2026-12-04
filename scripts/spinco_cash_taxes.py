# Does the carve-out tax gap show up in other spin-offs? For each spin-off, cash taxes paid in its
# carve-out history against its tax expense, then the same in its first standalone years, from the
# spin-off's own 10-K data (SEC XBRL). Amentum is left out: its reported history is the private
# Amentum's, not Jacobs' carve-out, so it doesn't test this.
import csv, os
HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, '..', 'data', 'spinco_cash_taxes.csv'))))
for r in rows:
    p, e = float(r['cash_taxes_paid_musd']), float(r['tax_expense_musd'])
    print(f"{r['company']:14s} {r['period']:16s} {r['status']:28s} cash taxes {p:5.0f}m on tax expense {e:4.0f}m = {p/e:5.0%}")
co = [r for r in rows if r['company'] != 'Trinzic']
low = sorted({r['company'] for r in co if 'carve-out' in r['status'] and float(r['cash_taxes_paid_musd']) / float(r['tax_expense_musd']) < 0.10})
print(f"\ncarve-outs that paid under 10% of their tax expense in cash: {', '.join(low)} ({len(low)} of {len({r['company'] for r in co})}); GE HealthCare paid its taxes in its carve-out history")
print("once standalone, cash taxes went from near zero to: Solventum 244m (spin year) and 181m, Vontier 167m, Kyndryl 167m then 191m")
