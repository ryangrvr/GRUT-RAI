"""Initial local energy and momentum sources, in m_chi units without epsilon."""
import csv
import numpy as np
from scipy.fft import fftn,ifftn
from torus import neutral,L,nu,w
from box import initial
from numpy.linalg import norm
y=w.y(0); D=w.cm(0)/y
def contract(a,b):return np.sum(a*b,axis=-1)
def test(name,res,seed,f,v,g,weight):
    # f,v (...,components), g (...,space,components)
    u=y*contract(f,f)
    gate=(D>.42*u)
    old=.0125*np.sqrt(D)*gate*y
    power=old*contract(v,v)
    recoil=-old[...,None]*np.einsum('...ij,...j->...i',g,v)
    bad=norm(recoil,axis=-1)>power*(1+1e-12)
    # C_ab = -grad F_a . grad F_b has at most one positive eigenvalue.
    M=v[...,None]*v[...,None,:]-np.einsum('...ia,...ib->...ab',g,g)
    eig,R=np.linalg.eigh(M)
    n=R[...,:,-1]
    z=contract(n,v)
    k=np.einsum('...ij,...j->...i',g,n)
    lam=np.maximum(eig[...,-1],0.)
    rate=3*.21/(16*np.pi)*np.sqrt(D)*np.maximum(1-.42*u/D,0)**1.5
    q=y*rate*np.sqrt(lam)
    new=q*abs(z)
    momentum=-q[...,None]*np.sign(z)[...,None]*k
    assert np.min(new-norm(momentum,axis=-1))>=-1.e-14
    avg=lambda a: np.sum(weight*a)/np.sum(weight)
    return [name,res,seed,avg(gate),avg(bad)/avg(gate),avg(power*bad)/avg(power),
            avg(power),avg(new),avg(new)/avg(power),avg((new>0)&gate)/avg(gate),
            avg(y*rate*contract(v,v))/avg(power),avg(norm(momentum,axis=-1))]
def cases():
    for h in (.04,.02):
        r=np.arange(round(8/h)+1)*h
        f,p,*_=w.path(580,1.5,r)
        df=np.gradient(f,h,edge_order=2);df[0]=0
        wt=r*r;wt[-1]*=.5
        for a in (14.41,15.,16.,19.27):
            yield test('radial',h,a,a*f[:,None],a*p[:,None],a*df[:,None,None],wt)
    for N in (33,49):
        k=np.array(np.meshgrid(*([np.fft.fftfreq(N)*N*(2*np.pi/L)]*3),indexing='ij'))
        for seed in range(1,9):
            q=neutral(N,seed)[0]
            f,p=q[:,:,:,:,2:-2]
            df=ifftn(1j*k[:,None]*fftn(f,axes=(-3,-2,-1)),axes=(-3,-2,-1)).real
            yield test('neutral',N,seed,np.moveaxis(f,0,-1),np.moveaxis(p,0,-1)/y,
                       np.moveaxis(df,(0,1),(-2,-1)),np.ones_like(f[0]))
if __name__=='__main__':
    with open('source.csv','w') as out:
        writer=csv.writer(out)
        writer.writerow('kind resolution seed_or_nu gate spacelike_fraction spacelike_energy old_power new_power ratio timelike_fraction phase_only_ratio new_abs_momentum'.split())
        for row in cases():
            writer.writerow(row);out.flush()
