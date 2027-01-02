"""Check paired outcomes in the saved files. No solver dependency."""
import csv
from collections import Counter
from pathlib import Path
def read(name):
    with Path(__file__).with_name(name+'.csv').open() as f:
        return list(csv.DictReader(f))
for name in ['scan','fine','lifted','boxes','matched','nonlinear','late','latebox','cutoff']:
    rows=read(name)
    print(name,len(rows),dict(Counter(a['label'] for a in rows)))
    for r in rows:
        if r['label']=='recovered':
            assert float(r['initial_global'])<20<=float(r['peak'])
            assert 0<=float(r['late_core'])<10 and float(r['end'])>=79.97
b=read('boxes')
assert len(b)==17
assert all(r['label']==('no_hit' if r['level']=='0' else 'recovered') for r in b)
assert max(float(r['late_global']) for r in b)<1.31
assert all(r['label']==('recovered' if int(r['K'])>8 else 'no_hit') for r in read('cutoff'))
a=read('lifted')
assert len(a)==216 and sum(r['label']=='no_hit' for r in a)==73
assert all(float(r['first'])>0 and float(r['peak_global'])>=100 for r in a if r['label']=='stop')
m=read('matched')
assert len(m)==28 and all(r['label']==('no_hit' if r['seed']=='6' else 'stop') for r in m)
for s in '1234578':
    v=[float(r['first']) for r in m if r['N']=='64' and r['seed']==s]
    assert 0<v[0]<v[1]<v[2]
f=read('forces')
assert all(float(r['detached_t100'])>0 for r in f)
assert all((float(r['ratio'])>18 if r['kind']=='early' else float(r['ratio'])<.25) for r in f)
for lifted in ('0','1'):
    rows=[r for r in read('bound') if r['factor']=='1' and r['lifted']==lifted]
    print('Smallest linear norm',lifted,min(float(r['nu_joint']) for r in rows))
print('Saved outcome checks passed')
p=read('phase')
assert len(p)==10
assert sum(r['shuffled']=='True' for r in p)==9
for r in p:
    if r['shuffled']=='True':
        assert r['label']=='no_hit' and float(r['peak_global'])<5.34
    else:
        assert r['label']=='recovered' and float(r['late_global'])<1.1
print('Phase checks passed')
