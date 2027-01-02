from collections import defaultdict
from csv import DictReader

def read(name,count):
    with open(name+'.csv') as src:
        rows=[{k:float(x) if x else None for k,x in d.items()} for d in DictReader(src)]
    assert len(rows)==count,(name,len(rows))
    return rows
def groups(rows,keys,flag):
    g=defaultdict(dict)
    for d in rows:
        k=tuple(d[j] for j in keys.split())
        seed=int(d['seed'])
        assert seed not in g[k]
        g[k][seed]=int(d[flag])
    print(keys,'mean  hits/draws  crossing_seeds')
    for k,v in sorted(g.items()):
        m=v.pop(0,'-')
        assert set(v.values())<={0,1}
        print(' '.join('%g'%a for a in k),m,str(sum(v.values()))+'/'+str(len(v)),','.join(str(i) for i in sorted(v) if v[i]))
r=read('radial',240)
groups(r,'nu dr floor','event')
bench=read('box',48)+read('domains',33)+read('finer',4)
light=read('light',21)
heavy=read('heavy',21)
match={}
for mass,rows in [(172.10,bench),(172.,light),(172.52,heavy)]:
    print('mass',mass)
    for d in rows:
        assert d['constraint_error']<1e-10
        key=d['L'],d['seed'],d['nu']
        v=d['F0'],d['P0']
        assert max(abs(x-y) for x,y in zip(v,match.setdefault(key,v)))<1e-11
    groups(rows,'L N nu dt bits','code')
print('brackets for radial means')
for d in read('isolate',12):
    print(*(d[k] for k in ('mode_sum_side_or_0_for_rare','dr','lo','hi')))
