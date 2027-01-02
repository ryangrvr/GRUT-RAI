"""Stored-table checks for the January 2 transfer packet. Run without Python -O."""
import csv, json
from collections import Counter
from pathlib import Path
def read(name):
    with open(name+'.csv') as fp:return list(csv.DictReader(fp))
def counts(tab):return Counter(x['label'] for x in tab)
def select(tab,**kw):return [x for x in tab if all(str(v)==x[k] for k,v in kw.items())]
def one(tab,**kw):
    x,=select(tab,**kw)
    return x
assert __debug__
a=read('primary');b=read('fresh');sp=read('spatial')
for sample in (select(a,kind='base',mode='full'),select(b,kind='fresh')):
    assert counts(sample)=={'stop':7,'no_hit':1}
    for x in select(sample,label='stop'):
        assert .9<float(x['force_share'])<.96 and .2<float(x['ratio'])<.3
for mode in ('linear','no_self'):
    assert counts(select(a,mode=mode))=={'no_hit':8}
assert counts(select(a,mode='no_loss'))=={'stop':8}
assert counts(select(b,kind='light'))=={'stop':6,'no_hit':2}
assert counts(select(sp,N=96))=={'stop':4,'no_hit':4}
assert one(sp,N=128,seed=1)['label']=='no_hit'
assert one(sp,N=128,seed=4)['label']=='stop'
e=read('edge');assert len(e)==705 and counts(e)['recovered']==5
assert counts(select(read('finer'),dr=.005))=={'no_hit':5}
assert counts(read('candidates'))=={'stop':10}
assert counts(select(read('transfer'),N=64))=={'no_hit':7}
s=read('sweep');assert len(s)==1728 and counts(s)['recovered']==27
print('Radial parameter screen',counts(s))
c=read('cluster')
assert counts(select(c,mt=171.6))=={'recovered':18}
assert counts(select(c,mt=172.52))=={'stop':8}
assert all(float(x['local_at_peak'])<0 for x in read('atpeak'))
assert all(float(x['local'])<0 for x in read('signs'))
d=read('branches')
for mode in ('full','no_heat','lowpass'):
    assert counts(select(d,mode=mode))=={'recovered':2}
assert counts(select(d,mode='no_drive'))=={'stop':2}
assert counts(select(d,mode='raw'))=={'no_hit':8}
o=read('outward')
assert counts(select(o,seed=6,order=4))=={'recovered':5}
assert all(float(x['local'])>0 and float(x['ratio'])>1 and float(x['isolated_peak'])>=100 for x in select(o,seed=6,order=4))
assert counts([x for x in o if int(x['seed'])>=81])=={'stop':8}
f=read('spectral')
assert len(f)==8
assert all(x['label']=='recovered' for x in select(f,seed=6,cut=0))
assert all(x['label']=='no_hit' for x in f if int(x['cut'])>0)
u=one(o,N=128);v=one(f,N=64)
print('Seed 6 FD128 and Fourier64',u['peak'],v['peak'])
assert counts(read('second'))=={'recovered':2}
assert {int(x['N']) for x in read('second')}=={96,128}
j=read('isolate')
assert len(j)==5 and len({(x['hit'],x['h']) for x in j})==1
for lo,hi in [(1,0),(1,.5),(0,1),(1,.9),(1,1)]:
    r=one(j,low=lo,high=hi)
    assert abs(float(r['h'])-20.0408899)<1e-6
    if lo==1 and hi>=.9:
        assert r['status']=='complete' and float(r['end'])==80 and 0<=float(r['late_core'])<10
    else:
        assert r['status']=='stop' and float(r['peak'])>=100
assert abs(float(one(j,low=1,high=1)['peak'])-float(one(f,N=48,cut=0)['peak']))<1e-8
print('Second-order repeats and five matched restarts passed')
for name in ['primary','fresh','spatial','outward','cluster','spectral','branches','second','border']:
    for r in read(name):
        if r['label']=='recovered':
            assert float(r['initial_global'])<20<=float(r['peak']) and 0<=float(r['late_core'])<10 and float(r['end'])>=79.99
        if r['label']=='stop':assert float(r['peak_global'])>=100
tags={json.loads(x)['id'] for x in Path('patches.jsonl').read_text().splitlines()}
assert len(tags)==22
for name in ['enclosure','strong','envelope']:assert {x['id'] for x in read(name)}==tags
assert min(float(x['margin']) for x in read('strong'))>0
print('All stored-table checks passed.')
