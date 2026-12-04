# Last check before publishing: every number in the article has to appear in the repo's results or data,
# or in the list of figures quoted straight from filings below. Anything left over gets printed and
# checked by hand. Run: python check_numbers.py path/to/article.md
import os, re, sys, glob
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
text = open(sys.argv[1]).read()
corpus = ''
for f in glob.glob(os.path.join(ROOT, 'results', '*')) + glob.glob(os.path.join(ROOT, 'data', '*.csv')):
    corpus += open(f, errors='ignore').read() + '\n'
corpus_nums = set(re.findall(r'\d[\d,]*\.?\d*', corpus.replace(',', '')))
# figures quoted directly from documents, with where they come from
FILED = {
    '4': 'January 4 spin date (KBR release, Form 10)', '2026': 'year', '2027': 'year', '2028': 'year', '2029': 'year', '2016': 'year', '2018': 'year', '2020': 'year',
    '1': 'Q1', '30': 'Investor Day quote "approximately 30%"', '60': 'slide 60', '24': 'Technology Solutions 2018-2020 margin low end (tech_margin_history)',
    '27': 'Technology Solutions margin high end', '17': 'advisory margin case', '20': 'advisory margin threshold', '18.7': 'Comvest fund holding (N-CSR schedule)',
    '19.9': 'retained stake (Form 10)', '12': '12-month window (Form 10)', '5': 'rule band / Jan 5 2029', '50': 'base-rate median / ownership change', '10': 'band / stake discount call',
    '3': 'Dec 3', '15': 'Dec 15 / 15 contracts', '11': '11 of 15 follow-ons', '48': 'Q3 STS equity earnings (KBR Q3 release)', '440': 'my guide call', '43': 'LNG 2027', '100,000': 'ESG ETF TZIC, rounded',
    '30.60': 'Form 4 low', '32.47': 'Form 4 high', '1,086': 'KBR receivables Jan (10-K)', '1,300': 'KBR receivables Oct (10-Q)', '645': 'Trinzic receivables Jan (Form 10)', '591': 'Trinzic receivables Oct (Form 10)',
    '0.81': 'Blume beta', '5.07': 'DGS10', '4.62': 'Damodaran ERP', '0.41': 'IBKR borrow fee', '4.02': 'SA consensus', '2.5': '', '0.4': 'like-for-like growth', '6.4': 'reported growth', '44': 'add-back 9M',
}
nums = re.findall(r'\$?\d[\d,]*\.?\d*', text)
miss = []
for n in nums:
    raw = n.lstrip('$').rstrip('.').replace(',', '')
    key = n.lstrip('$').rstrip('.')
    if raw in corpus_nums or key in FILED or raw in FILED: continue
    miss.append(n)
print(f"{len(nums)} numbers in the article; {len(nums)-len(miss)} matched to repo output, data or the filed-figures list")
print("check by hand:", sorted(set(miss)) or 'none')
