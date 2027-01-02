"""Checks only the stored tables. Run with assertions on."""
import csv
from collections import Counter
assert __debug__
def read(name):
    with open(name+'.csv') as f:return list(csv.DictReader(f))
main=read('main');rep=read('refine');ctrl=read('controls')
assert (len(main),len(rep),len(ctrl))==(16,8,8)
def key(r):return (int(r['seed']),int(r['N']),float(r['dt']))
def occ(seq):return Counter(r['label'] for r in seq)
base={key(r):r for r in main+rep if r['mode']=='base'}
full={key(r):r for r in main+rep if r['mode']=='full'}
assert len(base)==12 and base.keys()==full.keys()
for mode in ('base','full'):
    a=[x for x in main if x['mode']==mode]
    assert occ(a)=={'stop':7,'no_hit':1} and [x['seed'] for x in a if x['label']=='no_hit']==['6']
assert occ(ctrl+rep)=={'stop':16}
for r in main+rep+ctrl:
    for field in ('label','first','end'):assert r[field]==base[key(r)][field]
    if r['label']=='stop':assert float(r['peak_global'])>=100
    if r['mode']=='full':assert 0<float(r['max_dx_all'])<1e-6
print('Matched times and labels pass for the 12 pairs and 8 controls.')
rows=read('energy')
assert len(rows)==4 and max(float(x['reverse']) for x in rows)<1e-11
for a,b in zip(rows,rows[1:]):assert 3.9<float(a['rel_error'])/float(b['rel_error'])<4.1
opt=read('optimal');bounds=read('bounds')
assert len(opt)==12 and len(bounds)==9
for x in opt:
    assert float(x['K_eff'])==0 and abs(float(x['max_gain'])-float(x['replay']))<1e-8
    assert float(x['max_gain'])<min(float(b['source_gain']) for b in bounds if b['T']==x['T'])
for T in ['21.55','25','80']:
    g=[float(b['source_gain']) for b in bounds if b['T']==T]
    assert max(g)/min(g)<1.00001
a=read('focus_bound')
assert len(a)==11 and {key(x) for x in a}=={k for k,r in full.items() if r['label']=='stop'}
for x in a:
    assert x['T']==full[key(x)]['first']
    assert 0<float(x['actual_z'])<=float(x['bound_z'])<.001
    assert 0<float(x['actual_D'])<=float(x['bound_D'])
    total=sum(float(x[n]) for n in ('direct','normalization','gradient','velocity','nonlinear'))
    assert abs(total-float(x['bound_z']))<1e-15
for name in ('point_gain','bound_z','actual_z','bound_D','actual_D'):
    print(name, min(float(x[name]) for x in a),max(float(x[name]) for x in a))
print('All checks passed.')
st=read('standing')
assert len(st)==9
for k in ('0.0',str(1/6),'1.13'):
    e=[float(x['error']) for x in st if x['k']==k]
    assert e[0]>e[1]>e[2] and e[2]<6e-5
print('Standing-wave check passed.')
