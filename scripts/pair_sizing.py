# How a desk would put the pair on: beta-weighted, with a stop and an exit, using the pure-play
# betas from peer_betas.py. Gap = TZIC's upside to my value minus post-spin KBR's, net of borrow.
import csv, os
import sotp
HERE = os.path.dirname(os.path.abspath(__file__))
b = {r['half']: float(r['beta']) for r in csv.DictReader(open(os.path.join(HERE, '..', 'results', 'peer_betas.csv')))}
pt = [r for r in csv.DictReader(open(os.path.join(HERE, '..', 'results', 'pair_trade.csv')))]
on = float([r for r in pt if r['tzic'] == 'on_below'][0]['implied_post_spin_kbr'])
flat = float([r for r in pt if r['tzic'] == 'flat_at'][0]['implied_post_spin_kbr'])
tz, rc = [b[k] for k in b if 'rinzic' in k][0], [b[k] for k in b if 'post' in k][0]
print(f"betas: Trinzic {tz:.2f}, post-spin KBR {rc:.2f}; beta-neutral short ${tz/rc:.2f} of post-spin KBR per $1.00 of TZIC")
print(f"entry: only after KBR's stake sale, with TZIC under about ${on:.2f} at KBR ${sotp.PRICE:.2f} (a 10 point gap)")
print(f"exit: gap closes, TZIC about ${flat:.2f} at today's KBR price")
print("stop: gap 10 points wider than at entry (20 points if entered at exactly 10)")
