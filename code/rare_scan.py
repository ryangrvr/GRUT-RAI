"""Steps 3 and 4 of v1.1/SAFE.md: the least nu for each k, and how many deadly places that means.   python rare_scan.py k mt"""
import sys,numpy as np,rare as q
k,mt=float(sys.argv[1]),float(sys.argv[2]);w=q.World(k,mt);b=q.least(w,kmaxs=(1.,1.5,2.,2.5,3.,4.),every=40)
if len(b)<2:print('mt %.2f k %.2f: no lump up to 60 times the usual unrest falls'%(mt,k));sys.exit()
i=int(round(b[1]/60*1200));km=b[2];W=w.warmth();L=w.lost()
v={}
for nm,kw in (('finer spacing',dict(dr=.02)),('half the step',dict(cfl=.2)),('hard filter',dict(soft=False)),('no loss',dict(loss=0.)),('warm top quarks',dict(wt=L)),('all energy warm from the start',dict(warm=W)),('followed for 150 beats',dict(T=149.))):v[nm]=w.nu(i,km,**kw)[0]
n,t,_,S,k2,tr=b;print('mt %.2f k %.2f: nu %.2f (t* %.0f, waves to %.1f, sigma %.3f, falls at %.0f) | box %.1e, all %.1e | %s'%(mt,k,n,t,km,S,tr,q.count(n,k2,q.BOX),q.count(n,k2,q.ALL),', '.join('%s %.2f'%z for z in v.items())),flush=True)
