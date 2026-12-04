# How big the likely selling in TZIC is, in days of normal trading. TZIC has no volume yet, so I
# use the daily turnover (volume / shares) of listed government services companies over the six weeks
# to Dec 3, 2026, times TZIC's 78.7m shares. New spin-offs usually trade more than this in their first
# weeks, so these day counts are on the high side for the first month and about right after that.
import csv, os, statistics as st, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import sotp
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, '..', 'data')
vol = {r['ticker']: float(r['avg_daily_volume']) for r in csv.DictReader(open(os.path.join(D, 'volume_oct21_dec3_2026.csv')))}
sh = {r['ticker']: float(r['shares']) for r in csv.DictReader(open(os.path.join(D, 'shares_outstanding_peers.csv')))}
peers = ['AMTM', 'VVX', 'CACI', 'SAIC', 'LDOS']
turn = {t: vol[t] / sh[t] for t in peers}
for t in peers: print(f"  {t}: {vol[t]/1e6:.2f}m shares a day, {turn[t]:.2%} of shares outstanding")
med = st.median(turn.values())
tz_adv = med * sotp.TSH * 1e6
print(f"median turnover {med:.2%} (KBR itself {vol['KBR']/sh['KBR']:.2%}); TZIC at that rate about {tz_adv/1e6:.2f}m shares a day")
blocks = [("KBR's retained stake", 15.67), ("S&P MidCap 400 trackers, if TZIC goes to the SmallCap 600", 4.29),
          ("technology, industrials and ESG ETFs (mandate mismatch)", 0.80 + 0.10 + 0.10), ("dividend and income ETFs, if TZIC pays none", 0.51)]
for lab, m in blocks:
    print(f"  {lab}: {m:.2f}m TZIC shares = {m*1e6/tz_adv:.1f} days of normal volume")
