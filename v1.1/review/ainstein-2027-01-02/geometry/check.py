"""Verify the numerical tables with Python's standard library and assertions enabled."""
import csv
from collections import Counter
assert __debug__
def read(name):
    with open(name+'.csv') as f:return list(csv.DictReader(f))
p=read('patches');f=read('fine')
assert len(p)==32 and len(f)==16
def key(x):return (x['N'],x['dt'],x['seed'])
refs={key(x):x for x in p+f if x['mode']=='flat'}
assert len(refs)==12
for k in refs:
    t=[x for x in p+f if key(x)==k]
    assert sorted(x['mode'] for x in t)==['cancel','flat','minus','plus']
    assert len({(x['label'],x['first'],x['end']) for x in t})==1
for x in p+f:
    if x['seed']=='6':
        assert x['label']=='no_hit' and float(x['peak'])<20 and float(x['end'])==80
    else:
        assert x['label']=='stop' and float(x['peak_global'])>=100 and float(x['first'])>0
for rows in (p,f):
    print(Counter((x['mode'],x['label']) for x in rows))
    for names in [('plus','minus'),('cancel',)]:
        for col in ('h20','interp20','interp100'):
            print(names,col,max(abs(float(x[col])-float(refs[key(x)][col])) for x in rows if x['mode'] in names))
a=read('identity');m=read('modes');b=read('bounds');s=read('limit');h=read('holdout')
assert [len(x) for x in (a,m,b,s,h)]==[10,60,8,3,6]
assert all(float(x['residue_at_minimum'])<0 and float(x['beta_at_turn'])!=90 for x in a)
assert max(float(x['identity_error']) for x in a)<1e-11
assert max(float(x['constraint_error']) for x in a)<1e-11
assert max(float(x['relative_state_error']) for x in m if float(x['tolerance'])==2e-12)<1e-9
assert all(float(x['peak_abs_mix'])<float(x['limit']) for x in b)
ref=float(s[-1]['mix_coefficient'])
assert abs(ref-float(s[-2]['mix_coefficient']))<1e-9
assert max(abs(ref/(float(x['final_abs_mix'])*float(x['e'])**2)-1) for x in b)<2e-5
assert {(float(x['q']),int(x['e'])) for x in h}=={(q,e) for e in (85,115,135) for q in (.6,1.3)}
err=max(abs(float(x['predicted'])/float(x['actual'])-1) for x in h)
assert err<.001
print('Maximum held-out relative error',err)
print('Table checks passed')
