# Open-market buys by KBR insiders in 2026 (Form 4, code P).
from load import rows
tot = 0
for r in rows('insider_buys_2026.csv'):
    v = int(r['shares']) * float(r['price']); tot += v
    print(f"{r['date']} {r['name']:<20}{r['role']:<14}{int(r['shares']):>7,} at ${float(r['price']):.2f} = ${v:,.0f}")
print(f"total ${tot:,.0f}")
