"""Curved local expansion on the same scalar lattice. Lattice derivatives remain flat."""
from test import (w,np,B,write,fit,shift,eps,initial,run,build,kernel,wt,law,mp,
                  csv,lru_cache,assess,outcome)
from scipy.integrate import solve_ivp
with open('clocks.csv') as f:
    mode,=[r for r in csv.DictReader(f) if float(r['ratio'])==1/16 and r['before_exit']=='5']
qL=float(mode['K'])
H0=qL*16
u0=w.V/H0
Qamp=float(mode['flat_per_log'])
Ramp=Qamp/u0
dX=Qamp*float(mode['Qrho_real'])/float(mode['Q'])
Kunit=-2*qL*qL*Ramp/3
C=np.hypot(1,w.e)
def props(x):
    b=np.sinh(B*(x+w.x0))
    c=np.cosh(B*(x+w.x0))
    return b,c,w.A*(b-w.e)**2,2*w.A*B*(b-w.e)*c
rho0=props(w.X)[2]+.5*w.V**2
assert abs(rho0/3-H0**2)<1e-13
@lru_cache(None)
def background(r):
    x=w.X+r*dX
    v=np.sqrt(2*(rho0-props(x)[2]))
    K=r*Kunit
    def rhs(t,state):
        X,V,N,H=state
        return V,-3*H*V-props(X)[3],H,-.5*V**2+K*np.exp(-2*N)
    result=solve_ivp(rhs,(0,81),[x,v,0.,np.sqrt(rho0/3-K)],method='DOP853',rtol=2e-13,atol=2e-15,dense_output=True)
    assert result.success
    return result.sol
def fdata(x,v):
    b,c,_,_=props(x)
    return np.sqrt(c/C),.5*B*b/c*v
@lru_cache(None)
def table(dt,r,cancel):
    sol=background(r)
    t=np.arange(round(80/dt)+1)*dt
    x,v,N,H=sol(t);xm,_,Nm,_=sol(t+.5*dt)
    b,c,_,_=props(x);bm,cm,_,_=props(xm)
    kick=np.where(t==0,dt/2,dt);m=abs(.5*w.sm*(w.e-b))
    heat=wt[np.floor(t/.25+1.e-9).astype(int)]*np.exp(-2*N)
    if cancel:heat=heat+v*v/(6*c*c)
    return np.ascontiguousarray(np.stack([np.exp(N),b,c,heat,kick,dt*np.exp(-3*Nm),bm,cm,m/.42,np.exp(-.0125*np.sqrt(m)*kick)],axis=1))
def trial(job):
    s,mode,n,dt=job
    r={'plus':1,'minus':-1,'flat':0,'cancel':0,'high':19.27,'low':-19.27}[mode]
    v=np.zeros((2,5,n,n,n+4))
    v[:,:4]=initial(n,16,s,19.27)[0]
    # Match h=f F and its proper-time derivative pdot=P/f+(fdot/f)h across patches.
    f,a=fdata(w.X,w.V)
    g,b=fdata(*background(r)(0)[:2])
    v[1,:4]=g*(v[1,:4]/f+(a-b)*f*v[0,:4])
    v[0,:4]*=f/g
    lam=fit(172.52).copy();lam[0]+=shift
    coeff=np.r_[eps,w.A,w.e,w.sm,lam,1.,1.]
    h=run(v,table(dt,r,mode=='cancel'),coeff,16.,4)
    times=np.arange(len(h))*dt
    def interp(level):
        j=np.flatnonzero(h[:,0]>=level)
        if not len(j):return -1
        i=j[0];return (i-1+(level-h[i-1,0])/(h[i,0]-h[i-1,0]))*dt
    return [*job,*assess(times,h[:,0],h[:,1],h[-1,1]>=100),h[round(20/dt),1],interp(20),interp(100)]
def batch(name,jobs):
    law(16);kernel();fit(172.52)
    for r in (0,1,-1):background(r)
    with mp.get_context('fork').Pool(6) as pool:
        write(name,'seed mode N dt'+outcome+' h20 interp20 interp100',pool.imap(trial,jobs))
if __name__=='__main__':
    build()
    print('qL H0 u0 Qamp Ramp dX Kunit',qL,H0,u0,Qamp,Ramp,dX,Kunit,flush=True)
    modes=('flat','plus','minus','cancel')
    batch('patches',[(s,m,48,.025) for s in (1,7,6,2,3,4,5,8) for m in modes])
    batch('fine',[(s,m,n,d) for s in (1,7) for n,d in [(48,.0125),(64,.025)] for m in modes])
