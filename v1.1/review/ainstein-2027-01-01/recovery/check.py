"""Audit the stored outcomes with only Python's standard library. Run here."""
import csv
from collections import Counter
from pathlib import Path
def read(name):
    with Path(__file__).with_name(name+'.csv').open() as f:
        return list(csv.DictReader(f))
def counts(name):
    return Counter(r['verdict'] for r in read(name))
a=read('fresh')
assert [int(r['seed']) for r in a]==list(range(9,73))
assert Counter((r['causal_state'],r['fv_state']) for r in a)=={('persistent','persistent'):60,('stop','persistent'):2,('no_cross','no_cross'):2}
corrected={r['seed']:r['causal_state'] for r in a}
assert {s for s,v in corrected.items() if v=='stop'}=={'17','42'}
corrected.update({r['seed']:r['verdict'] for r in read('refined')})
assert len(read('unedited'))==64
assert all(corrected[r['seed']]==r['fv_state'] for r in a)
for name in ['unedited','unedited48']:
    for r in read(name):
        assert r['verdict']==corrected[r['seed']]
        if r['verdict']=='persistent':assert float(r['late_min'])>=20
        else:assert float(r['peak'])<20
assert counts('unedited')=={'persistent':62,'no_cross':2}
for d in (.01,.005):
    x,y=[r for r in read('before') if float(r['prep'])==21 and float(r['edge']) in (.45,.55) and float(r['dr'])==d]
    assert x['first']==y['first'] and float(x['peak'])>=20 and float(x['late_max'])<1 and float(y['late_min'])>200
assert len(read('before3'))==8
for r in read('before3'):
    assert float(r['first'])==21.56
    assert float(r['final'])<1.31 if float(r['edge'])==.45 else float(r['final'])>257
for n,k in [('48',8),('72',4)]:
    assert sum(r['N']==n and r['verdict']=='persistent' for r in read('transfer'))==k
assert len(read('isolate'))==12
for r in read('isolate'):
    assert (r['hit']=='True')==(r['B']=='0')
g=read('gated')
assert {r['seed'] for r in g}==set('12345678') and len(g)==8
for r in g:
    assert float(r['first'])==float(r['unstabilized_first']) and int(r['code'])==0
print('Paired tests passed. Unedited',counts('unedited'),'Gated',counts('gated'))
print('Largest discrepancy in recorded maxima',max(float(r['max_trace_difference']) for r in g))
