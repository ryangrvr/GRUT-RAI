"""Angular average of component 1 at t=0. Auxiliary scalar comparison only."""
from measure import *
from box import wt
def project(seed,r):
    vec,amp,a,G,sigma=law(16)
    z=np.random.default_rng(seed).normal(size=(4,2,len(a)))[0,0]
    z+=(19.27-z@a)*a
    k2,idx=np.unique(np.sum(vec**2,axis=1),return_inverse=True)
    co=np.zeros((len(k2),2))
    np.add.at(co,idx,z.reshape(-1,2)*amp)
    return np.sinc(np.outer(r,np.sqrt(k2)*2/16))@co
def radial(job):
    seed,dr,B,cfl=job
    r=(np.arange(round(20/dr))+.5)*dr
    F,P=project(seed,r).T
    t,z,*_=w.go(F,P/w.y(0),dr,wt=wt,bottom=B,cfl=cfl,mark=20,T=36,nrow=1800)
    if t>=0 or not np.isfinite(z).all():
        return [*job,'invalid',t,z[:,3].max(),z[-1,3],-1,-1,-1]
    row=[*job,"ok",t,z[:,3].max(),z[-1,3]]
    u=z[z[:,3]>=1]
    if not len(u) or not np.any(u[:,3]>=3*u[0,3]):return row+[-1,-1,-1]
    x=u[0]; y=u[u[:,3]>=3*x[3]][0]
    return row+[x[0],y[0],(y[3]-x[3])/(y[4]-x[4])]
if __name__=='__main__':
    w.c=rare.hill(172.52)
    for seed in (1,6):
        assert np.max(abs(initial(32,16,seed,19.27)[0][:,0,0,0,2]-project(seed,[0])[0]))<1e-12
    jobs=[(1,h,B,.4) for h in (.08,.04,.02,.01,.005,.0025) for B in (200,400)]+[(6,.02,200,.4)] + [(1,h,B,.15) for h in (.005,.0025) for B in (200,400)]
    with mp.get_context('fork').Pool(5) as pool,open('radial_limit.csv','w') as f:
        out=csv.writer(f,lineterminator='\n');out.writerow('seed dr B cfl status stop max_R final_R first triple speed'.split())
        for row in pool.imap(radial,jobs):out.writerow(row);f.flush()
