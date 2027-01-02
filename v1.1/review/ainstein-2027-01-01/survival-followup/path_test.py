"""Fixed benchmark, new normalized directions. Run beside the pinned GRUT code."""
import numpy as np, rare
w=rare.World(1.13,172.10)
wt=w.lost()
K=w.K
def direction(ts,km=1.5,p=0.,weight='soft'):
    i=int(round(ts*20))
    n=w.many(i)
    W={'soft':n/(1+n),'hard':(n>1)*1.,'sqrt':np.sqrt(n/(1+n))}[weight]
    a=np.sqrt(w.w)*W*(K<=km)*np.exp(-p*K**2/2)*w.F[:,i].conj()
    return a/np.linalg.norm(a)
def initial(a,dr):
    x=(np.arange(round(24/dr))+.5)*dr
    sc=np.sinc(np.outer(x,K)/np.pi)
    return sc@(np.sqrt(w.w)*(w.F[:,0]*a).real),sc@(np.sqrt(w.w)*(w.P[:,0]*a).real)/w.y(0)
def bracket(a,hi,dr=.04,cfl=.4,tol=.015):
    F,V=initial(a,dr)
    def run(nu):return w.go(nu*F,nu*V,dr,wt=wt,cfl=cfl)[0]
    t=run(hi)
    if t<=0:return None
    lo=0.
    while hi-lo>tol:
        m=(hi+lo)/2
        t1=run(m)
        if t1>0:hi,t=m,t1
        else:lo=m
    return lo,hi,t
if __name__=='__main__':
    for name in ['soft','hard','sqrt']:
        print(name,bracket(direction(17,weight=name),23))
    a=direction(17)
    F,V=initial(a,.04)
    f,v,*_=w.path(340,1.5,(np.arange(600)+.5)*.04)
    print('reconstruction',np.max(abs(F-f)),np.max(abs(V-v)))
    best=19.86
    for ts in (17,16,18,15,19,23,11,12,24,29):
        for km,p in [(1.5,1.),(1.5,2.),(1.5,-1.),(1.25,0.),(2.,1.),(2.,2.),(2.,.4),(1.5,0.)]:
            b=direction(ts,km,p)
            r=bracket(b,best)
            if r:
                best=r[1]
                print('best',ts,km,p,r)
                np.save('best.npy',b)
    print('end',best)
