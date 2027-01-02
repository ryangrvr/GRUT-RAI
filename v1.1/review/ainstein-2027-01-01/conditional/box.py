"""Matched 3D conditional Gaussian forcing. See PLAN.md before use."""
import ctypes as C,sys,csv,itertools,multiprocessing as mp
from functools import lru_cache
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
import rare
w=rare.World(1.13,172.10)
wt=w.lost()
@lru_cache(None)
def law(L):
    # Enumerate exactly one representative from each conjugate pair. Zero mode excluded as in shake.py.
    m=int(L/np.pi)
    vec=np.array([v for v in itertools.product(range(-m,m+1),repeat=3)
                  if v>(0,0,0) and np.dot(v,v)<=(L/np.pi)**2])
    k=vec*(2*np.pi/L)
    K,ix=np.unique(np.sum(vec**2,axis=1),return_inverse=True)
    K=np.sqrt(K)*2*np.pi/L
    y0=w.y(0); om=np.sqrt(K**2+w.cm(0)/y0)
    f0=1/np.sqrt(2*om*y0); p0=np.sqrt(om*y0/2)
    def ode(t,q):
        a=np.exp(w.bg(t)[2]); y=w.y(t); f,p=q.reshape(2,-1)
        return np.r_[p/(a**3*y),-(a*y*K*K+a**3*w.cm(t))*f]
    target=16.75
    s=solve_ivp(ode,(0,target),np.r_[f0,-1j*p0],method='DOP853',rtol=2e-10,atol=1e-12)
    assert s.success
    f,p=s.y[:,-1].reshape(2,-1)
    A=np.exp(w.bg(target)[2]);y=w.y(target); om=np.sqrt(K**2/A**2+1e-3+max(w.cm(target)/y,0))
    n=np.maximum((abs(p)**2/(A**3*y)/om+abs(f)**2*A**3*y*om)/2-.5,0)
    weight=(n/(1+n))*np.exp(-.6*K**2)
    a=(weight[:,None]*np.stack((f.real,-f.imag),1))[ix]
    scale=np.sqrt(2/L**3)
    sigma=np.linalg.norm(a)*scale
    a/=np.linalg.norm(a)
    G=(a[None,:,:]*k.T[:,:,None]).reshape(3,-1)
    G/=np.linalg.norm(G,axis=1)[:,None]
    assert np.max(abs(G@G.T-np.eye(3)))<1e-12
    return vec,scale*np.stack((f0[ix],p0[ix]),1),a.ravel(),G,sigma
def initial(N,L,seed,nu):
    vec,amp,a,G,sigma=law(L)
    assert np.abs(vec).max()<N//2
    # (component, cosine or sine, mode, field or momentum)
    z=np.random.default_rng(seed).normal(size=(4,2,len(a))) if seed else np.zeros((4,2,len(a)))
    target=np.array([nu,0,0,0])
    z[:,0]+=(target-z[:,0]@a)[:,None]*a
    z[0,1]-=(G@z[0,1])@G
    err=max(abs(z[:,0]@a-target).max(),abs(G@z[0,1]).max())
    assert err<1e-11
    z=z.reshape(4,2,-1,2)
    coeff=(z[:,0]-1j*z[:,1])*amp*(N**3/2)
    out=np.zeros((2,4,N,N,N+4))
    for h in range(4):
        for u in (0,1):
            q=np.zeros((N,N,N),complex)
            q[tuple(vec.T)]=coeff[h,:,u];q[tuple(-vec.T)]=coeff[h,:,u].conj()
            out[u,h,:,:,2:-2]=np.fft.ifftn(q).real
    assert np.max(abs(out[:,:,:,:,2]-np.einsum('hmq,mq->qh',z[:,0],amp)[:,:,None,None])[:,:,0,0])<1e-11
    return out,err,sigma
@lru_cache(None)
def table(N,L,dt,T):
    t=np.arange(round(T/dt)+1)*dt
    a=np.exp(w.bg(t)[2]); y=w.y(t);cm=w.cm(t)
    mass=cm/y; heat=wt[np.floor(t/.25+1e-9).astype(int)]/a**2
    # First kick is a half kick. Use a midpoint drift with canonical momentum.
    kick=np.where(t==0,dt/2,dt)
    drift=dt/(np.exp(3*w.bg(t+dt/2)[2])*w.y(t+dt/2))
    return np.ascontiguousarray(np.stack([y,a*y*(N/L)**2/12,a**3*y,a**3*y*(mass+heat),
         abs(mass)/.42,np.exp(-.0125*np.sqrt(abs(mass))*kick),kick,drift],axis=1))
@lru_cache(None)
def kern(bits):
    fun=C.CDLL(str(Path(__file__).resolve().parent/('box64.so' if bits==64 else 'kernel.so'))).advance
    fun.argtypes=[C.c_int,C.c_double,C.c_int,C.c_double]+[C.c_void_p]*5
    fun.restype=C.c_int
    return fun
def trial(job,return_trace=False):
    N,L,seed,nu,dt,bits=job
    v,err,sigma=initial(N,L,seed,nu)
    state=np.array(v,np.float64 if bits==64 else np.float32,copy=True,order="C")
    bg=table(N,L,dt,60)
    r=np.zeros(2*len(bg)+1)
    c=np.ascontiguousarray(w.c)
    code=kern(bits)(N,L,len(bg)-1,dt,bg.ctypes.data,state[0].ctypes.data,state[1].ctypes.data,c.ctypes.data,r.ctypes.data)
    it=int(r[-1]); trace=r[:2*(it+1)].reshape(-1,2)
    assert code!=-2 and np.isfinite(state).all() and np.isfinite(trace).all()
    if return_trace:return trace
    return [*job,sigma,err,code,round(it*dt,6),trace[:,0].max(),trace[:,1].max(),v[0,0,0,0,2],v[1,0,0,0,2]]
def batch(jobs,workers=6):
    for L in sorted(set(j[1] for j in jobs)):law(L)
    for N,L,_,_,dt,_ in jobs:table(N,L,dt,60)
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow('N L seed nu dt bits sigma constraint_error code end_t local_max global_max F0 P0'.split())
    with mp.get_context('fork').Pool(workers) as pool:
        for row in pool.imap(trial,jobs):
            out.writerow(row);sys.stdout.flush()
if __name__=='__main__':
    jobs=[(32,16,s,q,.05,32) for s in range(9) for q in (18,19.27,21)]
    jobs+=[(48,16,s,19.27,.05,32) for s in range(9)]
    jobs+=[(N,16,s,19.27,dt,bits) for N,dt,bits in ((48,.025,32),(64,.05,32),(32,.05,64)) for s in range(3)]
    jobs+=[(N,L,0,19.27,.05,32) for N,L in ((48,24),(64,32),(72,24))]
    batch(jobs)
