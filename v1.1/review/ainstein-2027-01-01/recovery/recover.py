import csv, ctypes as ct, multiprocessing as mp
import numpy as np
from pathlib import Path
from functools import lru_cache
from box import w,wt,rare
from radial_limit import project
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import PchipInterpolator
so=ct.CDLL(str(Path(__file__).resolve().parent/'radial.so')).solve
so.argtypes=[ct.c_int]*4+[ct.c_double]*2+[ct.c_void_p]*6+[ct.c_double,ct.c_int]
so.restype=ct.c_int
warm=w.warmth()
def report(t,peak,stop=0):
    hit=np.flatnonzero(peak>=20)
    late=peak[t>=60]
    lab='stop' if stop else 'no_cross' if not len(hit) else 'recovered' if late.max()<10 else 'persistent' if late.min()>=20 else 'mixed'
    return [lab,t[hit[0]] if len(hit) else -1,t[hit[-1]] if len(hit) else -1,peak.max(),late.min() if len(late) else -1,late.max() if len(late) else -1,peak[-1]]
@lru_cache(None)
def grid(d,T):
    ts=np.linspace(0,T,T*2000+1)
    eta=cumulative_trapezoid(np.exp(-w.bg(ts)[2]),ts,initial=0)
    r=np.arange(round(28/d)+1)*d
    assert eta[-1]+3<r[-1]
    e=np.arange(int(eta[-1]/d)+1)*d
    t=PchipInterpolator(eta,ts)(e)
    idx=round(np.interp(21.6,ts,eta)/d)
    x,v,A=w.bg(t);a=np.exp(A);y=w.y(t);q=np.sqrt(2/3)*(x+w.x0)
    H=np.sqrt((v*v/2+w.A*(np.sinh(q)-w.e)**2)/3)
    D=a*(2*H+np.sqrt(2/3)*np.tanh(q)*v)
    m=w.cm(t)/y
    b=np.stack([np.sqrt(y),D,.0125*a*np.sqrt(abs(m)),m*a*a+wt[(t/.25).astype(int)],a*a,abs(m)/.42],axis=1)
    return r,t,idx,np.ascontiguousarray(b)
@lru_cache(None)
def draw(seed,d,T):
    r=grid(d,T)[0]
    F,P=project(seed,r).T
    f,v=r*F,r*P/w.y(0)
    f[-1]=v[-1]=0
    return f,v
@lru_cache(None)
def hill(mt):return rare.hill(mt)
def trial(job):
    seed,d,B,mode,edge,mt,T=job
    r,t,i,b0=grid(d,T); b=b0.copy()
    heat=wt[(t/.25).astype(int)]
    if mode=='early':b[:,3]+=warm-heat
    elif mode=='late':b[i:,3]+=warm-heat[i:]
    elif mode=='undriven':b[i:,3]=heat[i:]
    elif mode=='no_heat':b[:,3]-=heat
    else:assert mode in ('normal','rest','trim')
    f,v=draw(seed,d,T)
    out=np.zeros((len(t),5))
    c=np.r_[hill(mt),.006/B**2]
    ret=so(len(r),len(t)-1,0,i,d,0.,b.ctypes.data,c.ctypes.data,f.ctypes.data,v.ctypes.data,out.ctypes.data,None,edge,int(mode=='rest'))
    stop=-ret-2 if ret<0 else ret-1 if ret else len(t)
    z=out[:stop];u=t[:stop]
    assert np.isfinite(z).all()
    summary=[*job,ret,u[-1],t[i],z[i,2] if i<stop else -1,*report(u,z[:,2],ret),z[:,1].max(),z[-1,1],z[-1,3],z[:,0].max()]
    rows=[[*job,u[j],*z[j]] for j in np.unique(np.searchsorted(u,np.arange(0,T+1,.5)).clip(0,len(u)-1))]
    return summary,rows
fields='seed dr B mode edge mt T'.split()
def batch(name,jobs,workers=6):
    for s,d,B,k,R,mt,T in jobs:grid(d,T);hill(mt)
    with mp.get_context('fork').Pool(workers) as pool,open(name+'.csv','w') as f,open(name+'_trace.csv','w') as g:
        a=csv.writer(f,lineterminator='\n');b=csv.writer(g,lineterminator='\n')
        a.writerow(fields+'ret end restart start_h verdict first last peak late_min late_max final max_R final_R final_high_length global_peak'.split())
        b.writerow(fields+'t global_max R core_max high_length center'.split())
        for row,rec in pool.imap(trial,jobs):a.writerow(row);b.writerows(rec);f.flush();g.flush()
def variants():
    return [(m,0) for m in ('normal','early','late','undriven','rest')]+[('trim',r) for r in (.25,.5,1.,2.)]
if __name__=='__main__':
    jobs=[(1,d,200,m,R,172.52,80) for d in (.01,.005) for m,R in variants()]
    jobs+=[(s,.01,200,m,0,172.52,80) for s in range(2,9) for m in ('normal','early')]
    batch('radial',jobs)
