"""Read-only regression checks. Run without -O."""
import csv
from collections import Counter
from math import sqrt
assert __debug__
def read(name):
    with open(name+'.csv') as f:return list(csv.DictReader(f))
def subset(rows,**kw):return [x for x in rows if all(x[k]==str(v) for k,v in kw.items())]
def get(rows,**kw):
    r,=subset(rows,**kw)
    return r
s=read('spectrum')
assert max(abs(float(x['wronskian'])-1) for x in s)<2e-6
for L,count in [(16,514),(32,6)]:
    for d in (5,6):
        t=subset(s,L=L,depth=d)
        assert sum(int(x['count']) for x in t)==count
        print('Spectral RMS',L,d,sqrt((3.3e13/2.435e18)**2/L**3*sum(int(x['count'])*float(x['q'])**2 for x in t)))
c=read('clocks');p=read('precision');g=read('coefficient')
assert len(p)==len(c)==22 and len(g)==4
C=float(g[-1]['coefficient'])
assert abs(C-float(g[-2]['coefficient']))<1e-10
for d in (5,6):
    u=subset(p,before_exit=d)
    assert len(u)==11 and abs(float(u[-1]['scaled'])/C-1)<1e-5
    assert abs(float(u[0]['direct'])-.063606)<1e-6
    assert all(float(a['direct'])>float(b['direct']) for a,b in zip(u,u[1:]))
pairs=read('pairs');fine=read('fine');large=read('long');extra=read('sensitivity');density=read('density');aligned=read('aligned')
assert list(map(len,[pairs,fine,large,extra,density,aligned]))==[24,12,6,6,2,12]
def key(r):return tuple(r[k] for k in ('seed','N','L','dt'))
base={key(r):r for r in pairs+fine+large if r['kind']=='zero'}
assert len(base)==14
for group in [pairs,fine,large]:
    assert all(sorted(x['kind'] for x in group if key(x)==k)==['minus','plus','zero'] for k in set(map(key,group)))
for x in pairs+fine+large+extra+density:
    y=base[key(x)]
    assert x['label']==y['label']==('no_hit' if x['seed']=='6' else 'stop')
    assert (x['first'],x['end'])==(y['first'],y['end'])
    if x['label']=='stop':assert float(x['peak_global'])>=100
    else:assert float(x['peak'])<20 and float(x['end'])==80
for seed in [1,7]:
    a,b=[get(large,seed=seed,kind=k) for k in ('plus','minus')]
    assert abs(float(a['peak_global'])-float(b['peak_global']))<1e-7
    assert abs(float(get(large,seed=seed,kind='zero')['peak'])-float(get(pairs,seed=seed,kind='zero')['peak']))<1e-7
    assert {x['kind'] for x in subset(extra,seed=seed)}=={'proper','earlier','narrow'}
    m=get(pairs,seed=seed,kind='zero')
    delta=lambda x: abs(float(x['h20'])-float(m['h20']))
    draw=max(map(delta,subset(pairs,seed=seed)))
    grid=min(map(delta,subset(fine,seed=seed,kind='zero')))
    print('H at t=20, largest signed-draw change and smaller grid/time change',seed,draw,grid)
    assert draw<grid
for x in aligned:
    assert x['label']=='stop' and abs(float(x['actual_z'])/float(x['expected_z'])-1)<.01
print('Outcomes on side 16',Counter((x['kind'],x['label']) for x in pairs))
print('Stored checks passed.')
