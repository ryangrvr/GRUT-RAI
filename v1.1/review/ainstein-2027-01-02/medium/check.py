"""Read only. Run in this directory without -O."""
from collections import Counter
import csv
assert __debug__
def data(s):
    with open(s+'.csv') as f:return list(csv.DictReader(f))
def filt(rows,**kw):
    return [x for x in rows if all(x[k]==str(v) for k,v in kw.items())]
def codes(rows):return Counter(x['label'] for x in rows)
r=data('pilot')+data('follow')+data('spatial')
assert len(r)==104
base=filt(r,N=48)
for mode,m,d,n,f in [('base',0,0,8,7),('frozen',0,.006,8,0),('frozen',0,.012,8,0),('wave',.25,.006,8,0),('wave',.25,.012,8,0),('wave',1,.006,8,2),('wave',1,.012,8,0),('local',.25,.006,8,8)]:
    u=filt(base,kind=mode,mu=m,shift=d)
    print(mode,m,d,codes(u),min(float(x['peak']) for x in u),max(float(x['peak']) for x in u))
    assert len(u)==n==len(set(x['seed'] for x in u)) and codes(u)==Counter(stop=f,no_hit=n-f)
assert codes(filt(r,kind='bare'))=={'stop':11,'no_hit':1}
assert codes(filt(r,kind='wave',mu=4))=={'stop':4}
for x in filt(r,N=64)+filt(r,kind='matched'):
    y,=filt(base,seed=x['seed'],kind='wave' if x['kind']=='matched' else x['kind'],mu=x['mu'],shift=x['shift'])
    assert x['label']==y['label']
d=data('scale')
assert len(d)==12 and codes(filt(d,horizon=140))=={'no_hit':4}
for seed in (1,7):
    u=filt(d,horizon=80,seed=seed)
    assert codes(u)=={'stop':4} and len(set(x['end'] for x in u))==1
e=data('energy')
assert len(e)==4 and all(3.9<float(a['relative_error'])/float(b['relative_error'])<4.1 for a,b in zip(e,e[1:]))
a=data('stress')
assert len(a)==16
for seed in (1,7):
    for nu in [22,25,30,40]:
        t=filt(a,seed=seed,nu=nu)
        assert sorted(x['kind'] for x in t)==['frozen','wave']
        print(seed,nu,sorted((x['kind'],x['label'],x['peak']) for x in t))
for x in r+d+a:
    if x['label']=='stop':assert float(x['peak_global'])>=100
    if x['label']=='no_hit':assert float(x['peak'])<20 and float(x['end'])>=80
b=data('bare')
assert len(b)==8 and codes(filt(b,seed=7))=={'no_hit':2}
assert codes(filt(r+b,kind='bare',mu=.25,shift=.006,N=48,dt=.025))=={'stop':6,'no_hit':2}
c=data('refine')
assert len(c)==6
for x in a+c:
    stop=x['kind']=='wave' and (x['nu']=='40' or (x['seed']=='7' and x['nu']=='30'))
    assert x['label']==('stop' if stop else 'no_hit')
    if x['kind']=='frozen':assert float(x['peak_global'])<15
assert codes(filt(c,kind='wave'))=={'stop':3}
print('Stored checks pass')
