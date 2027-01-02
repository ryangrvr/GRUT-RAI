"""Post-plan tests isolating the input mode sum from subsequent evolution."""
import csv,sys
import numpy as np
import box
from box import w,wt,law
from scipy.integrate import quad
def profile(r,L):
    if L:
        vec,amp,a,G,sigma=law(L)
        # Angular average of the exact periodic initial mean. Compress equal frequencies.
        j,inv=np.unique(np.sum(vec**2,axis=1),return_inverse=True)
        k=2*np.pi/L*np.sqrt(j)
        coeff=np.zeros((len(j),2))
        np.add.at(coeff,inv,a.reshape(-1,2)*amp)
    else:
        i=335
        n=w.many(i);K=w.K
        a=np.sqrt(w.w)*w.F[:,i].conj()*(n/(1+n))*np.exp(-.6*K**2)*(K<=2)
        a/=np.linalg.norm(a)
        Vk=np.stack([w.F[:,0],w.P[:,0]],axis=1)
        coeff=(Vk*(a*np.sqrt(w.w))[:,None]).real[K<=2]
        k=K[K<=2]
    return np.sinc(np.outer(r,k)/np.pi)@coeff
def single(L,dr):
    r=(np.arange(round(24/dr))+.5)*dr
    data=profile(r,L)
    def go(nu):
        return w.go(nu*data[:,0],nu*data[:,1]/w.y(0),dr,wt=wt,T=80,mark=20,nrow=800)
    t,z,*_=go(19.27)
    lo,hi=18.,21.
    assert go(lo)[0]<0 and go(hi)[0]>0
    while hi-lo>.003:
        mid=(hi+lo)/2
        if go(mid)[0]>0:hi=mid
        else:lo=mid
    print(L,dr,*profile([0],L)[0]*19.27,t,lo,hi,sep=',',flush=True)
if __name__=='__main__':
    print('mode_sum_side_or_0_for_rare,dr,F0,P0,runaway_t,lo,hi')
    for L in (0,16,24,32,40,48,64,80):
        single(L,.04)
        if L in (0,16,24,32):single(L,.02)
