# Saudi Arabia's 2015-16 arrears in two contractors' books: one paid mostly by the government
# (Al-Khodari, 73-81% of receivables owed by government bodies), one paid mostly by Aramco and SABIC
# (Técnicas Reunidas). If the paymaster matters, the arrears should show in the first and not the second.
#
# Careful with days of revenue for Al-Khodari. Its revenue fell by two-thirds over 2015-17, so its
# days figure mostly measures the shrinking denominator. Its total receivables actually fell. The
# clean measure is the overdue balance: receivables more than a year old, in riyals.
import csv, os
HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, '..', 'data')
rows = list(csv.DictReader(open(os.path.join(D, 'alkhodari_2015_2017.csv'))))
print("Al-Khodari (government-paid)")
for r in rows:
    rec, old, rev = float(r['trade_and_retention_receivables_net_sar']), float(r['over_one_year_sar']), float(r['revenue_sar'])
    print(f"  {r['date']}: receivables SAR {rec/1e6:.0f}m, of which over a year old SAR {old/1e6:.0f}m ({old/rec:.0%}); "
          f"{r['government_share_pct']}% owed by government; revenue SAR {rev/1e6:.0f}m "
          f"(days of revenue {rec/rev*365:.0f}, distorted by falling revenue)")
f, l = rows[0], rows[-1]
o0, o1 = float(f['over_one_year_sar']), float(l['over_one_year_sar'])
r0, r1 = float(f['trade_and_retention_receivables_net_sar']), float(l['trade_and_retention_receivables_net_sar'])
v0, v1 = float(f['revenue_sar']), float(l['revenue_sar'])
o16 = float(rows[1]['over_one_year_sar'])
print(f"  2015 to 2017: overdue balance {o1/o0-1:+.0%}, total receivables {r1/r0-1:+.0%}, revenue {v1/v0-1:+.0%}")
print(f"  2015 to 2016 (the decree year): overdue balance {o16/o0-1:+.0%}")
print("Técnicas Reunidas (Aramco and SABIC)")
tr = [r for r in csv.DictReader(open(os.path.join(D, 'tr_receivables_2014_2017.csv'))) if r['period_type'] == 'year']
for r in tr:
    print(f"  {r['date']}: receivables EUR {float(r['trade_and_other_receivables_meur']):.0f}m, revenue EUR {float(r['revenue_meur']):.0f}m, "
          f"{float(r['trade_and_other_receivables_meur'])/float(r['revenue_meur'])*365:.0f} days")
a = {r['date'][:4]: r for r in tr}
print(f"  2015 to 2016: receivables {float(a['2016']['trade_and_other_receivables_meur'])/float(a['2015']['trade_and_other_receivables_meur'])-1:+.1%}, "
      f"revenue {float(a['2016']['revenue_meur'])/float(a['2015']['revenue_meur'])-1:+.1%} (revenue grew, so days are a fair measure here)")
print("official: arrears from end-2015, royal decree to pay them Nov 11 2016, payments resumed late 2016")
print("limit: I couldn't get Al-Khodari's 2014 balance sheet, so this can't show the build led the official admission")
print("limit: I don't have Técnicas' ageing on the same basis, so the two contractors are on different measures")
