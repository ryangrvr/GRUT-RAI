"""Gaussian wave conditioning at the initial time. No edits during evolution."""
from box import w,wt,rare,table
import numpy as np, csv, multiprocessing as mp
from functools import lru_cache
from scipy.integrate import solve_ivp
from pathlib import Path
import subprocess,ctypes,os
w.c=rare.hill(172.52)
@lru_cache(None)
def modes(L,K):
    n=int(L*K/(2*np.pi))
    v=np.indices((2*n+1,)*3).reshape(3,-1).T-n
    m=(v*v).sum(1)
    v=v[(m*(2*np.pi/L)**2<K*K)&((v@np.array([(2*n+1)**2,2*n+1,1]))>0)]
    k,idx,cnt=np.unique((v*v).sum(1),return_inverse=True,return_counts=True)
    k=np.sqrt(k)*2*np.pi/L
    om=np.sqrt(k*k+w.cm(0)/w.y(0))
    amp=np.stack([1/np.sqrt(2*om*w.y(0)),np.sqrt(om*w.y(0)/2)],axis=1)
    return v,k,idx,cnt,amp
@lru_cache(None)
def evolve_linear(L,K):
    _,k,_,_,amp=modes(L,K)
    def ode(t,q):
        a=np.exp(w.bg(t)[2]);y=w.y(t);f,p=q.reshape(2,-1)
        return np.r_[p/(a**3*y),-(a*y*k*k+a**3*w.cm(t))*f]
    s=solve_ivp(ode,(0,24),np.r_[amp[:,0],-1j*amp[:,1]],method='DOP853',rtol=2e-10,atol=1e-12,dense_output=True)
    assert s.success
    return s.sol
@lru_cache(None)
def direction(L,K,t,style):
    v,k,idx,cnt,amp=modes(L,K)
    f,p=evolve_linear(L,K)(t).reshape(2,-1)
    y=w.y(t);a=np.exp(w.bg(t)[2])
    om=np.sqrt((k/a)**2+1e-3+max(0,w.cm(t)/y))
    n=np.maximum(0,(abs(p)**2/(a**3*y*om)+abs(f)**2*a**3*y*om)*.5-.5)
    W={'raw':np.ones_like(k),'occupied':n/(1+n),'smooth':n/(1+n)*np.exp(-.6*k*k),'curve':(n>1)*k**2,'lifted':(n>1).astype(float),'short':(k>=K/2).astype(float)}[style]
    b=np.sqrt(2*y/L**3)*np.stack([f.real,-f.imag],axis=1)
    norm=lambda x:np.sqrt((cnt[:,None]*x*x).sum())
    d=W[:,None]*b
    if not norm(d):raise ValueError('No selected modes')
    d/=norm(d)
    response=(cnt[:,None]*d*b).sum()
    cost=cnt*(d*d).sum(1)
    return d,response,norm(b),cost[n>1].sum(),np.sqrt(cost@(k*k)),cost@n
def init(N,L,K,t,style,nu,seed,custom=None,phase=False):
    v,k,idx,cnt,amp=modes(L,K)
    assert np.abs(v).max()<N//2
    d=(direction(L,K,t,style)[0] if custom is None else custom)[idx].ravel()
    z=np.random.default_rng(seed).normal(size=(4,2,len(d))) if seed else np.zeros((4,2,len(d)))
    z[0,0]+=(nu-z[0,0]@d)*d
    assert abs(z[0,0]@d-nu)<1e-10
    z=z.reshape(4,2,-1,2)
    coeff=(z[:,0]-1j*z[:,1])*amp[idx]*np.sqrt(2/L**3)*(N**3/2)
    if phase:
        angle=np.random.default_rng(1701+seed).uniform(-np.pi,np.pi,len(v))
        shuffled=coeff*np.exp(1j*angle)[None,:,None]
        np.testing.assert_allclose(abs(shuffled),abs(coeff),atol=1e-11)
        coeff=shuffled
    a=np.zeros((2,4,N,N,N+4),np.float32)
    for i in range(4):
        for j in range(2):
            q=np.zeros((N,N,N),complex)
            q[tuple(v.T)]=coeff[i,:,j];q[tuple(-v.T)]=coeff[i,:,j].conj()
            a[j,i,:,:,2:-2]=np.fft.ifftn(q).real
    return a
def assess(t,h,g,stop):
    hit=np.flatnonzero(h>=20);late=t>=60
    mx=g[late].max() if late.any() else -1
    cm=h[late].max() if late.any() else -1
    lab='initial_high' if g[0]>=20 else 'stop' if stop else 'no_hit' if not len(hit) else 'recovered' if cm<10 else 'other'
    return [lab,g[0],h.max(),t[h.argmax()],t[hit[0]] if len(hit) else -1,t[hit[-1]] if len(hit) else -1,cm,mx,g.max(),t[-1]]
def write(name,header,seq):
    with open(name+'.csv','w') as fp:
        wr=csv.writer(fp,lineterminator='\n');wr.writerow(header.split())
        for row in seq:wr.writerow(row);fp.flush()
outcome=' label initial_global peak peak_t first last late_core late_global peak_global end'
