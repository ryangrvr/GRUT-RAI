"""Run in a scratch directory using the pinned GRUT modules from replay.sh."""
import ctypes as ct, multiprocessing as mp, csv, subprocess
from functools import lru_cache
from pathlib import Path
import numpy as np
from box import initial,law,w,wt,rare
from focus import write,outcome,assess
eps=(3.3e13/2.435e18)**2
shift=3*w.k**2*w.e**2/(1+w.e**2)*eps
B=np.sqrt(2/3)
def build():
    subprocess.run('gcc -Wall -Wextra -O3 -fopenmp-simd -march=native -ffast-math -fPIC -shared -o swing.so swing.c -lm'.split(),check=True)
@lru_cache(None)
def kernel():
    f=ct.CDLL(str(Path('swing.so').resolve())).run
    f.argtypes=[ct.c_int,ct.c_double,ct.c_int]+[ct.c_void_p]*5+[ct.c_int]
    return f
@lru_cache(None)
def bg(dt,T):
    t=np.arange(round(T/dt)+1)*dt
    X,_,N=w.bg(t);Xm,_,Nm=w.bg(t+.5*dt)
    u=B*(X+w.x0);um=B*(Xm+w.x0)
    a=np.exp(N);kick=np.where(t==0,.5*dt,dt);m=abs(w.cm(t)/w.y(t))
    return np.ascontiguousarray(np.stack([a,np.sinh(u),np.cosh(u),wt[np.floor(t/.25+1.e-9).astype(int)]/a**2,kick,dt*np.exp(-3*Nm),np.sinh(um),np.cosh(um),m/.42,np.exp(-.0125*np.sqrt(m)*kick)],axis=1))
@lru_cache(None)
def fit(mt):return rare.hill(mt)
def run(v,b,c,L,order):
    N=v.shape[2];h=np.zeros((len(b),4))
    assert all(r.dtype==np.float64 and r.flags.c_contiguous for r in [v,b,c,h])
    code=kernel()(N,L,len(b)-1,b.ctypes.data,c.ctypes.data,v[0].ctypes.data,v[1].ctypes.data,h.ctypes.data,order)
    assert code>=0 and np.isfinite(h).all() and np.isfinite(v).all(),code
    return h[:code+1]
def trial(job):
    seed,mode,N,dt,order,mt,nu=job
    v=np.zeros((2,5,N,N,N+4));v[:,:4]=initial(N,16,seed,nu)[0]
    b=bg(dt,80)
    l=fit(mt).copy()
    if mode not in ['base','unshifted']:l[0]+=shift
    c=np.r_[eps if mode not in ['base','contact'] else 0.,w.A,w.e,w.sm,l,float(mode!='omit_kinetic'),float(mode!='local')]
    h=run(v,b,c,16.,order)
    t=np.arange(len(h))*dt
    lab=assess(t,h[:,0],h[:,1],h[-1,1]>=100)
    ix=np.flatnonzero(h[:,1]>=20)
    j=int(ix[0]) if len(ix) else len(h)-1
    return [*job,*lab,h[j,1],h[:j+1,2].max(),h[:j+1,3].max(),h[:,2].max(),h[:,3].max(),h[int(16/dt),1]]
header='seed mode N dt order mt nu'+outcome+' sample_global max_dx_to_sample max_dmass_to_sample max_dx_all max_dmass_all h16'
def batch(name,jobs,n=5):
    law(16);fit(172.52);bg(.025,80);kernel()
    with mp.get_context('fork').Pool(n) as pool:
        write(name,header,pool.imap_unordered(trial,jobs))
    with open(name+'.csv') as f:rows=list(csv.reader(f))[1:]
    write(name,header,sorted(rows))
if __name__=='__main__':
    build()
    batch('main',[(s,m,48,.025,4,172.52,19.27) for s in (1,7,2,3,4,5,6,8) for m in ('base','full')])
    batch('refine',[(s,m,N,d,4,172.52,19.27) for N,d in [(64,.025),(48,.0125)] for s in [1,7] for m in ('base','full')])
    batch('controls',[(s,m,48,.025,4,172.52,19.27) for s in [1,7] for m in ('contact','unshifted','omit_kinetic','local')])
