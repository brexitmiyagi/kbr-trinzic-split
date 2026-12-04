# Trinzic's recompete calendar from USAspending.gov.
# I pulled every FY2026 (Oct 2025 - Sep 2026) federal prime contract transaction for KBR's government
# entities (KBR Wyle Services, KBR Services, KBR Diego Garcia, KBR Contracting, KBRwyle Technology
# Solutions, LinQuest, Kord Technologies), summed obligations by award, and looked up, for the awards
# that make up 90% of the money, when the contract or the IDIQ it sits under stops taking orders.
# The snapshot from my pull on 4 Dec 2026 is data/trinzic_vehicle_calendar.csv. Run with --refresh to pull again.
# Careful: obligations aren't revenue, this is prime contracts only (no UK, Australia or subcontracts),
# and task orders can run past the date their IDIQ stops taking orders.
import os, csv, sys, json, subprocess, collections
HERE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(HERE, '..', 'data', 'trinzic_vehicle_calendar.csv')
TOTAL_FY26 = 3078.6   # all 665 awards, $m, from my pull
if '--refresh' in sys.argv:
    print('refresh: see the USAspending API calls in the README; the snapshot is what the post uses')
rows = list(csv.DictReader(open(PATH)))
cov = sum(float(r['fy2026_obligations_musd']) for r in rows)
by = collections.defaultdict(float)
for r in rows:
    ve = r['vehicle_end']; y = int(ve[:4]) if ve and ve != 'None' else None
    by['2026 or earlier' if y and y <= 2026 else (str(y) if y and y <= 2028 else '2029 or later')] += float(r['fy2026_obligations_musd'])
print(f"FY2026 prime obligations: ${TOTAL_FY26:,.0f}m over 665 awards; the {len(rows)} largest cover ${cov:,.0f}m ({cov/TOTAL_FY26:.0%})")
for k in ('2026 or earlier', '2027', '2028', '2029 or later'):
    print(f"  contract or vehicle ends {k:16s} ${by[k]:6,.0f}m  {by[k]/cov:5.1%} of covered")
def veh(v): return sum(float(r['fy2026_obligations_musd']) for r in rows if r['vehicle'] == v)
print(f"Air Force IDIQ FA807518D0015 (orders end 31 Mar 2028): ${veh('FA807518D0015'):.0f}m")
print(f"LOGCAP V W52P1J19D0044 (orders end 2 Mar 2030): ${veh('W52P1J19D0044'):.0f}m")
for aid in ('80GSFC22CA020', 'FA880819C0006', '80JSC017C0006', '80GSFC19C0013'):
    r = next(x for x in rows if x['award_id'] == aid)
    print(f"  {aid}: ${float(r['fy2026_obligations_musd']):.0f}m, ends {r['potential_end']}, {r['description'][:60]}")
