"""Maximize linear displacement at a single point and time for a fixed mode cost."""
from evolve import *
from spectrum import vectors
def generate(N,T):
    L=16;dt=.025
    r,K,ix=vectors(L)
    q,p,_,_=modes(L,5)
    d=4*(N/L*np.sin(np.pi*r/N))**2
    sym=(d*(1+d*(L/N)**2/12)).sum(1)
    b=bg(dt,80)
    # Two whitened cosine quadratures. The sine quadratures vanish at the origin.
    X=np.stack((q[ix],np.zeros(len(ix))))
    V=np.stack((p.real[ix],p.imag[ix]))
    scale=np.sqrt(2*eps/L**3)
    history=[]
    for j,row in enumerate(b):
        history.append(scale*np.linalg.norm(X))
        if j==round(T/dt):
            direction=X/np.linalg.norm(X)
            rms=history[-1]
        a,beta,_,_,kick,drift=row[:6]
        m=2*w.A*B*B*(1+2*beta*beta-w.e*beta)
        V-=kick*(a*sym+a**3*m)*X
        X+=drift*V
    coeff=19.27*direction
    assert abs(np.linalg.norm(coeff)-19.27)<1e-10
    field=np.stack((q[ix]*coeff[0],p.real[ix]*coeff[0]+p.imag[ix]*coeff[1]))
    f=np.zeros((2,N,N,N),complex)
    f[(slice(None),*r.T)]=f[(slice(None),*(-r).T)]=field*(N**3*scale/2)
    f=np.fft.ifftn(f,axes=(1,2,3)).real
    return f,19.27*rms,19.27*max(history),np.argmax(history)*dt
def one(args):
    seed,N,T,sign=args
    pulse,predicted,ceiling,tmax=generate(N,T)
    v=np.zeros((2,5,N,N,N+4))
    v[:,:4]=initial(N,16,seed,19.27)[0]
    v[:,4,:,:,2:-2]=sign*pulse
    dt=.025;b=bg(dt,80)
    l=fit(172.52).copy();l[0]+=shift
    c=np.r_[eps,w.A,w.e,w.sm,l,1.,1.]
    j=round(T/dt)
    h=run(v,b[:j+1],c,16.,4)
    assert len(h)==j+1
    actual=v[0,4,0,0,2]
    t_h=h[-1,1]
    if t_h<100:
        rest=run(v,b[j:],c,16.,4)
        assert np.allclose(rest[0],h[-1])
        h=np.vstack((h[:-1],rest))
    lab=assess(dt*np.arange(len(h)),h[:,0],h[:,1],h[-1,1]>=100)
    return [*args,sign*predicted,actual,ceiling,tmax,t_h,*lab]
if __name__=='__main__':
    modes(16,5);law(16);bg(.025,80);fit(172.52);kernel()
    jobs=[(s,N,T,g) for s,t in ((1,21.55),(7,23.875)) for N,T in [(48,16.75),(48,t),(64,t)] for g in [1,-1]]
    with mp.get_context('fork').Pool(4) as pool:
        write('aligned','seed N target sign expected_z actual_z max_linear_z t_max_linear global_at_target'+outcome,pool.imap(one,jobs))
