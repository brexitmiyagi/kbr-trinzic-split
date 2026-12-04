# Small helper so every script reads the same inputs.
import os, csv
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data')

def kv(name, col='value'):
    with open(os.path.join(DATA, name)) as f:
        return {r['item']: float(r[col]) for r in csv.DictReader(f)}

def rows(name):
    with open(os.path.join(DATA, name)) as f:
        return list(csv.DictReader(f))

M = kv('market_2026_12_03.csv')
Q = kv('kbr_q3_2026.csv', 'value_musd')
T = kv('trinzic_form10.csv')
R = kv('kbr_remainco_investor_day.csv')
RT = kv('kbr_rates.csv')
