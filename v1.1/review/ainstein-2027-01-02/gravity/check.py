"""Regression checks for this packet. Only the initial gravity plan preceded the tests."""
import numpy as np
def data(name,count):
    a=np.genfromtxt(name+'.csv',names=True,delimiter=',',dtype=None,encoding='utf8')
    assert len(a)==count
    for k in a.dtype.names:
        if a[k].dtype.kind in 'if':assert np.isfinite(a[k]).all()
    return a
g=data('runs',31)
z=g[-1]
assert z['nu']==0 and z['time']==80 and z['height']==0 and z['dl']<1e-8
assert (g[:-1]['hit']==1).all()
assert (g['minout']>.99999).all() and (g['maxin']>0).all()
for i in range(0,30,2):
    x,y=g[i:i+2]
    assert x['live']==1 and y['live']==0
    assert all(x[k]==y[k] for k in ('dr','dt','nu','radius'))
    assert abs(x['time']-y['time'])<2e-6
for q in np.split(g[:-1:2],3):
    a,b,c,t,r=q
    assert abs(b['time']-r['time'])<1e-8
    assert abs(b['time']-t['time'])<1e-4
    assert abs(c['time']-b['time'])<.0002
    assert c['excess']<2.2e-7 and c['dl']<2e-7
    for k in 'mpg':
        ratio=q['d'+k]/q['s'+k]
        assert ratio[0]>ratio[1]>ratio[2] and ratio[2]<.001
gap=data('gap',8)
assert (gap['time']==80).all() and not gap['hit'].any() and (gap['minout']>.99999).all()
assert gap[2]['dg']/gap[2]['sg']<.03
a=data('torus',16)
for k in ['condition_error','neutral_error','ham','div','trace','tt_div','tt_trace']:
    assert np.max(abs(a[k]))<1e-12
assert (a['norm']>.004).all() and (a['relative_dP']<.042).all()
for k in ['electric','magnetic','tt_rate']:
    assert (a[k]>1e-11).all() and np.max(abs(a[k][:8]/a[k][8:]-1))<1e-7
pairs=data('sensitivity',16)
for u,v in zip(pairs[::2],pairs[1::2]):
    assert u['projected']==0 and v['projected']==1 and u['seed']==v['seed']
    assert u['label']==v['label']==('no_hit' if u['seed']==6 else 'stop')
    assert abs(u['end']-v['end'])<.026
for q in np.split(data('bracket',18),2):
    assert (q['time1000']>0).tolist()==[True]*4+[False]*2+[True]*3
for q in np.split(data('sample',183),3):
    assert np.count_nonzero(np.diff(q['time1000']>0))==3
for q in np.split(data('refine',16),4):
    assert (q['time1000']>0).tolist()==[True,False,False,True]
for q in np.split(data('open',27),3):
    assert q[0]['stop_time']>0 and q[2]['stop_time']<0 and (q[3:]['stop_time']>0).all()
print('All gravity, constraint, preparation and outcome checks passed.')
