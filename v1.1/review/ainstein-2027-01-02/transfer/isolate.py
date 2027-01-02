"""Counterfactual change only in the spatial force, from first hit onward."""
from spectral import *
def part(job):
    N,low,high=job
    data=np.load('restart%d.npz'%N)
    F=data['F'];P=data['P'];dt=float(data['dt']);j=int(data['i'])
    k=2*np.pi*np.fft.fftfreq(N,16/N)
    k2=k[:,None,None]**2+k[None,:,None]**2+k[None,None,:N//2+1]**2
    k2*=np.where(k2>4,high,low)
    r=np.fft.fftfreq(N)*16
    core=r[:,None,None]**2+r[None,:,None]**2+r[None,None,:]**2<=9
    l0,l1,l2=rare.hill(171.75);b=table(N,16,dt,80)
    h=[]
    for i in range(j,len(b)):
        y,_,z,m,lim,damp,kick,drift=b[i]
        a=(z/y)**(1/3)
        u=y*np.einsum('i...,i...->...',F,F)
        h.append(np.sqrt([np.max(u[core]),np.max(u)]))
        if u.max()>=10000 or i==len(b)-1:break
        t=.5*np.log(u+1e-6)
        mass=m+z*u*(l0+t*(l1+l2*t))
        d=np.where(u<lim,damp,1.)
        lap=irfftn(-k2*rfftn(F,axes=(1,2,3)),axes=(1,2,3),overwrite_x=True)
        P=d*P+(.5*kick*(1+d))*((a*y)*lap-mass*F)
        F+=drift*P
    h=np.asarray(h);assert np.isfinite(h).all()
    late=h[np.arange(j,i+1)*dt>=60]
    return [*job,j*dt,h[0,0],h[:,0].max(),i*dt,late[:,0].max() if len(late) else -1,'stop' if u.max()>=10000 else 'complete']
if __name__=='__main__':
    change(1.33);law(16)
    go((48,.025,0,6),save=True)
    with mp.get_context('fork').Pool(5) as p:
        write('isolate','N low high hit h peak end late_core status',p.imap_unordered(part,[(48,1,x) for x in [0,.5,.9,1]]+[(48,0,1)]))
