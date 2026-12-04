# The pair's entry and exit levels on each Trinzic value I publish, so the trade and the rating use the
# same numbers: multiples base ($30.98), the 12-month target (midpoint of multiples and cash flow) and
# cash flow alone. Same mechanics as pair_trade.py.
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import pair_trade as pt, estimates_table as et
for lab, v in (("multiples base", pt.sv.tps), ("12-month target", et.tz_t), ("cash flow", et.v_tz)):
    pt.TZ_VALUE = v
    print(f"Trinzic at ${v:.2f} ({lab}): pair on with TZIC under ${pt.solve(0.10):.2f}, gap closes at ${pt.solve(0.0):.2f} (KBR ${pt.P:.2f})")
# table on the 12-month target basis (what the piece uses)
pt.TZ_VALUE = et.tz_t
print(f"\nTZIC    market pays for post-spin KBR   my post-spin KBR   TZIC upside   post-spin KBR upside   gap after borrow  (Trinzic ${et.tz_t:.2f})")
for t in (24, 26, 28, 30, 32, 34):
    implied, rcv, ut, ur, gap = pt.row(t)
    print(f"${t:<5} ${implied:6.2f}                           ${rcv:6.2f}             {ut:+6.1%}        {ur:+6.1%}                {gap*100:+5.1f} pts")
