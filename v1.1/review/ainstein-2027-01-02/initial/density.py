"""Doubled-box sensitivity to the time slice of the initial data."""
from evolve import *
from clocks import propagate,Klow
from spectrum import vectors
def uniform(n,L,seed,**kwargs):
    assert L==32
    r,K,ix=vectors(L)
    assert len(K)==1 and K[0]==Klow
    _,_,_,Q,P=propagate(Klow)
    z=np.random.default_rng([20270102,L,seed]).normal(size=(2,2,len(ix)))
    G=z[:,0]+1j*z[:,1]
    samples=np.array([a.real*G[0]+a.imag*G[1] for a in (Q,P)])*np.sqrt(eps/(2*L**3))
    c=np.zeros((2,n,n,n),complex)
    c[(slice(None),*r.T)]=samples*n**3
    c[(slice(None),*(-r).T)]=samples.conj()*n**3
    return np.fft.ifftn(c,axes=(1,2,3)).real
def test_density(args):return job(args,draw=uniform)
if __name__=='__main__':
    law(16);fit(172.52);kernel();propagate(Klow)
    with mp.get_context('fork').Pool(2) as pool:
        write('density',columns,pool.imap(test_density,[(s,'density',32,96,.025) for s in (1,7)]))
