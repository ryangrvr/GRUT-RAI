"""Independent NumPy updates, SciPy FFT Laplacian, double precision, no stabilization."""
from sweep import change
from box import initial,law,table,rare
from focus import mp,csv,np,assess,outcome,write
from scipy.fft import rfftn,irfftn
def go(job,save=False):
    N,dt,cut,s=job
    L=16
    F,P=np.ascontiguousarray(initial(N,L,s,19.27)[0][:,:,:,:,2:-2])
    q=2*np.pi*np.fft.fftfreq(N,L/N)
    k2=q[:,None,None]**2+q[None,:,None]**2+q[None,None,:N//2+1]**2
    r=np.fft.fftfreq(N)*L
    core=r[:,None,None]**2+r[None,:,None]**2+r[None,None,:]**2<=9
    lam0,lam1,lam2=rare.hill(171.75)
    b=table(N,L,dt,80)
    h=np.empty((len(b),2));guard=False
    first=[-1.]*4
    def fft(f):return rfftn(f,axes=(1,2,3))
    def inv(f):return irfftn(f,axes=(1,2,3),overwrite_x=True)
    for i,(y,_,z,m,lim,damp,kick,drift) in enumerate(b):
        h2=y*np.einsum('i...,i...->...',F,F)
        h[i]=np.sqrt([np.max(h2[core]),np.max(h2)])
        if h[i,1]>=100:guard=True;break
        if i==len(b)-1:break
        a=(z/y)**(1/3)
        logh=.5*np.log(h2+1e-6)
        mass=m+z*h2*(lam0+logh*(lam1+lam2*logh))
        d=np.where(h2<lim,damp,1.)
        modes=fft(F)
        lap=inv(-k2*modes)
        if first[0]<0 and h[i,0]>=20:
            if save:
                np.savez('restart%d.npz'%N,F=F,P=P,i=i,dt=dt)
                return
            ix=(slice(None),*np.unravel_index(h2.argmax(),h2.shape))
            f=F[ix]
            project=lambda a1:-np.dot(f,a1[ix])/(a*a*np.dot(f,f))
            first=[h[i,1],project(lap),project(inv(-k2*(k2>4)*modes)),-mass[ix[1:]]/z]
        P=d*P+(.5*kick*(1+d))*((a*y)*lap-mass*F)
        if cut>0:P=inv(fft(P)*(k2<=cut*cut))
        F+=drift*P
    assert np.isfinite(h[:i+1]).all()
    return [*job,*first,*assess(np.arange(i+1)*dt,h[:i+1,0],h[:i+1,1],guard)]
if __name__=='__main__':
    change(1.33);law(16)
    jobs=[(64,.025,0,6),(48,.025,2,6),(48,.025,0,6),(32,.0125,0,6),(32,.025,0,6),(32,.025,2,6),(32,.025,4,6),(32,.025,0,81)]
    with mp.get_context('fork').Pool(5) as p:
        write('spectral','N dt cut seed hit_h inward above2 local'+outcome,p.imap_unordered(go,jobs))
