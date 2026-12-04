# Rough recompete record from USAspending. Large KBR prime contracts (definitive contracts and IDIQs of $50m+)
# whose performance or ordering period ended between 2016 and mid-2025, and whether KBR got a new award from
# the same agency in the same 4-digit NAICS within 18 months before to 12 months after the end. One manual fix:
# FA8808-13-C-0009 -> FA8808-19-C-0006 (same Space and Missile Systems office, same scope), which the rule
# missed because USAspending files the first under DCMA. It's a loose rule on a small sample.
import os, csv
HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, '..', 'data', 'recompete_history.csv'))))
n = len(rows); kept = [r for r in rows if r['kbr_successor_found'] == 'True']
tv = sum(float(r['amount_musd']) for r in rows); kv_ = sum(float(r['amount_musd']) for r in kept)
print(f"{n} large contracts ended 2016-mid 2025; KBR had a follow-on in {len(kept)} ({len(kept)/n:.0%}), {kv_/tv:.0%} by value")
for r in rows:
    if r['kbr_successor_found'] != 'True': print(f"  no follow-on found: {r['award_id']} ${float(r['amount_musd']):.0f}m {r['awarding_subagency'][:30]} {r['description'][:45]}")
loss = (1 - len(kept) / n) * (450 + 681)
print(f"at the historical miss rate by count, ~${loss:.0f}m of the $1,131m on 2027-28 vehicles would go, ~{loss/5141:.1%} of 2027E Trinzic revenue")
