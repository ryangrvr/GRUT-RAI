"""Canonical scalar modes. No Higgs solver outcomes are used in this file."""
from test import w,np,B,eps,write,lru_cache
from scipy.integrate import solve_ivp
from itertools import product
def terms(x,v):
    b=np.sinh(B*(x+w.x0));c=np.cosh(B*(x+w.x0))
    H=np.sqrt((.5*v*v+w.A*(b-w.e)**2)/3)
    dv=-3*H*v-2*w.A*B*(b-w.e)*c
    Uxx=2*w.A*B*B*(1+2*b*b-w.e*b)
    slow=.5*(v/H)**2
    return H,dv,Uxx,slow
@lru_cache(None)
def history():
    def ode(t,y):
        x,v,N=y;H,dv,_,_=terms(x,v)
        return v,dv,H
    def end(t,y):
        return terms(*y[:2])[3]-1
    end.terminal=True;end.direction=1
    r=solve_ivp(ode,(0,400),[-4.2,0,0],method="DOP853",events=end,rtol=3e-13,atol=1e-14,dense_output=True)
    assert r.status==1
    x,v,N=r.y[:,-1]
    assert abs(x-w.X)<1e-8 and abs(v-w.V)<1e-8
    return r,N
@lru_cache(None)
def vectors(L):
    lim=2 if L==16 else .24165499
    m=int(L*lim/(2*np.pi))
    n=np.array([p for p in product(range(-m,m+1),repeat=3) if p>(0,0,0) and np.linalg.norm(p)*2*np.pi/L<=lim])
    sq,ix=np.unique(np.sum(n*n,axis=1),return_inverse=True)
    return n,np.sqrt(sq)*2*np.pi/L,ix
@lru_cache(None)
def modes(L,depth):
    _,K,_=vectors(L)
    r,Nend=history()
    from scipy.optimize import brentq
    t0=brentq(lambda t:r.sol(t)[2]-Nend+depth,0,r.t[-1])
    a0=np.exp(-depth)
    H0=terms(*r.sol(t0)[:2])[0]
    q=1/(a0*np.sqrt(2*K))
    p=(-H0-1j*K/a0)*q
    def deriv(t,y):
        x,v,N=r.sol(t); H,dv,Uxx,slow=terms(x,v)
        mass=Uxx-((3+slow)*v*v+2*v*dv/H)
        z,p=y.reshape(2,-1)
        return np.r_[p,-3*H*p-(K**2*np.exp(2*(Nend-N))+mass)*z]
    s=solve_ivp(deriv,(t0,r.t[-1]),np.r_[q,p],method='DOP853',rtol=5e-11,atol=2e-12)
    assert s.success
    q,p=s.y[:,-1].reshape(2,-1)
    wr=-2*(q.conj()*p).imag
    assert np.max(abs(wr-1))<2e-6
    phase=q.conj()/abs(q)
    return abs(q),p*phase,wr,K/(a0*H0)
def perturb(n,L,seed,depth=5,proper=False,cut=2.):
    vec,K,ix=vectors(L)
    q,p,_,_=modes(L,depth)
    H=terms(w.X,w.V)[0]
    if proper:p=p-w.V*w.V/(2*H)*q
    # Real Gaussian Wigner covariance for one representative of each conjugate pair.
    z=np.random.default_rng([20270102,L,seed]).normal(size=(2,2,len(ix)))
    G=z[:,0]+1j*z[:,1]
    r=np.array([q[ix]*G[0],p.real[ix]*G[0]+p.imag[ix]*G[1]])
    r*=np.sqrt(eps/(2*L**3))*(K[ix]<=cut)
    c=np.zeros((2,n,n,n),complex)
    c[(slice(None),*vec.T)]=r*n**3
    c[(slice(None),*(-vec).T)]=r.conj()*n**3
    u=np.fft.ifftn(c,axes=(1,2,3))
    assert np.max(abs(u.imag))<1e-14
    assert np.allclose(np.mean(u.real**2,axis=(1,2,3)),2*(abs(r)**2).sum(1),rtol=1e-11,atol=1e-22)
    return u.real
def tables():
    rows=[]
    for L in (16,32):
        vec,K,ix=vectors(L)
        for d in (5,6):
            q,p,wr,start=modes(L,d)
            for j,k in enumerate(K):
                rows.append([L,d,k,2*np.sum(ix==j),start[j],q[j],p.real[j],p.imag[j],wr[j]])
            print('L, depth, multiplicity, field RMS, velocity RMS, maximum Wronskian error',L,d,2*len(ix),np.sqrt(2*eps/L**3*np.sum(q[ix]**2)),np.sqrt(2*eps/L**3*np.sum(abs(p[ix])**2)),max(abs(wr-1)),flush=True)
        u,v,*_=modes(L,5)
        print('Max absolute relative shift in amplitudes',max(abs(u/q-1)),max(abs(v/p-1)),flush=True)
    write('spectrum','L depth K count start_K_aH q p_re p_im wronskian',rows)
if __name__=='__main__':tables()
