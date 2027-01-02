"""Scalar s-wave conditional residuals. Run in a fresh Linux process with the pinned code on PYTHONPATH."""
import csv,sys,multiprocessing as mp
import numpy as np
import rare
w=rare.World(1.13,172.10)
wt=w.lost()
i=335
K=w.K; n=w.many(i)
a=np.sqrt(w.w)*w.F[:,i].conj()*(n/(1+n))*np.exp(-.6*K**2)*(K<=2)
a/=np.linalg.norm(a)
mat={}
for dr in (.04,.02):
    r=(np.arange(round(24/dr))+.5)*dr
    mat[dr]=np.sinc(np.outer(r,K)/np.pi)*np.sqrt(w.w)
def trial(job):
    seed,nu,dr,bottom=job
    z=np.random.default_rng(seed).normal(size=(2,len(a)))
    b=(z[0]+1j*z[1])*(K<=2) if seed else 0*a
    b+=(nu-np.vdot(a,b).real)*a
    assert abs(np.vdot(a,b).real-nu)<1e-12
    F=mat[dr]@(w.F[:,0]*b).real
    V=mat[dr]@(w.P[:,0]*b).real/w.y(0)
    t,s,*_=w.go(F,V,dr,wt=wt,bottom=bottom,mark=20,T=60 if bottom else 80,nrow=600)
    assert np.isfinite(s).all()
    first=last=v=''
    if bottom:
        # Same radial contour observable as the previous check.
        u=s[s[:,3]>=1]
        if len(u):
            x=u[0]; first=x[0]; y=u[u[:,3]>=3*x[3]]
            if len(y):
                y=y[0]; last=y[0]; v=(y[3]-x[3])/(y[4]-x[4])
    return [*job,t,first,last,v,int((v!='' and v>.5) if bottom else t>0),s[:,3].max()]
if __name__=='__main__':
    jobs=[(s,q,d,0) for d,S in [(.04,64),(.02,8)] for s in range(S+1) for q in (18,19.27,21)]
    jobs+=[(s,19.27,.04,b) for s in range(9) for b in (200,400)]
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow('seed nu dr floor runaway_t first_t triple_t speed event maxR'.split())
    with mp.get_context('fork').Pool(6) as pool:
        for row in pool.imap(trial,jobs):
            out.writerow(row);sys.stdout.flush()
