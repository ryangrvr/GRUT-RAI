"""Near-boundary search for original K<=2 conditional draws. Only amplitude and mass varied."""
from scan import *
from box import law
@lru_cache(None)
def projected(L,seed,dr):
    vec,amp,a,G,sigma=law(L)
    r=(np.arange(round(28/dr))+.5)*dr
    z=np.random.default_rng(seed).normal(size=(4,2,len(a)))[0,0] if seed else np.zeros_like(a)
    z-=(z@a)*a
    k2,ix=np.unique((vec*vec).sum(1),return_inverse=True)
    coeff=np.zeros((len(k2),4))
    np.add.at(coeff,ix,np.hstack((z.reshape(-1,2)*amp,a.reshape(-1,2)*amp)))
    return (np.sinc(np.outer(r,2*np.sqrt(k2)/L))@coeff).T
@lru_cache(None)
def hill(mt):return rare.hill(mt)
def test(job):
    L,s,mt,nu,dr=job
    F,P,A,B=projected(L,s,dr);w.c=hill(mt)
    stop,a,*_=w.go(F+nu*A,(P+nu*B)/w.y(0),dr,T=80,wt=wt,bottom=0,stop=100,nrow=8000)
    assert np.isfinite(a).all()
    return [*job,stop,*assess(a[:,0],a[:,2],a[:,3],stop>0)]
def branch(job):
    L,s,mt,d=job
    rows=[]
    def push(nu):
        r=test((L,s,mt,nu,d));rows.append(r)
        return r[5]>0
    lo=12.
    if push(lo):return rows
    for hi in (16.,18.,19.27,20.,22.,24.,28.,32.,36.,40.):
        if push(hi):break
        lo=hi
    else:return rows
    for j in range(9):
        mid=.5*(lo+hi)
        if push(mid):hi=mid
        else:lo=mid
    return rows
header='L seed mt nu dr stop'+outcome
if __name__=='__main__':
    mts=(172.52,172.10,172.05,172.,171.95,171.90)
    for m in mts:hill(m)
    for L in (16,24):law(L)
    with mp.get_context('fork').Pool(7) as p:
        jobs=[(L,s,mt,.04) for mt in mts for L in (16,24) for s in (0,1,4,6)]
        write('edge',header,(r for rows in p.imap(branch,jobs) for r in rows))
