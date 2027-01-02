"""Exact least coefficient norm in the linear starting-wave map at a specified time."""
from scan import *
def optimal(L,K,t,only,factor):
    _,k,idx,cnt,amp=modes(L,K)
    f,p=evolve_linear(L,K)(t).reshape(2,-1)
    y=w.y(t);a=np.exp(w.bg(t)[2])
    om=np.sqrt((k/a)**2+1e-3+max(0,w.cm(t)/y))
    n=np.maximum(0,(abs(p)**2/(a**3*y*om)+abs(f)**2*a**3*y*om)*.5-.5)
    b=np.sqrt(2*y/L**3)*np.stack([f.real,-f.imag],axis=1)
    if only:b[n<=1]=0
    if not np.any(b):return None
    g=(k/a)**2
    weight=cnt*np.sum(b*b,1);var=weight.sum()
    mean=g@weight/var
    residual=((g-mean)**2)@weight
    lam=np.polynomial.polynomial.polyval(.5*np.log(400+1e-6),w.c)
    local=-w.cm(t)/y-wt[int(np.floor(t/.25+1e-9))]/a**2-400*lam
    gap=max(factor*local-mean,0)
    if gap>0 and residual<1e-20:return None
    d=20*b/var
    if gap:d+=20*b*((g-mean)*gap/residual)[:,None]
    val=cnt*(d*b).sum(1)
    assert abs(val.sum()-20)<1.e-6 and g@val>=20*factor*local-1.e-6
    nu=np.sqrt(cnt@(d*d).sum(1))
    return [t,only,factor,a,local,mean,20/np.sqrt(var),nu,(g@val)/20],d
def test(job):
    t,only,factor,dr=job
    row,d=optimal(16,8,t,only,factor)
    _,k,idx,cnt,amp=modes(16,8)
    f,p=(basis(16,8,dr)@(cnt[:,None]*d*amp*np.sqrt(2/16**3))).T
    stop,a,*_=w.go(f,p/w.y(0),dr,T=80,wt=wt,bottom=0,stop=100,nrow=8000)
    assert np.isfinite(a).all()
    return [*row,dr,stop,*assess(a[:,0],a[:,2],a[:,3],stop>0)]
if __name__=='__main__':
    rows=[];jobs=[]
    for only in (0,1):
        for factor in (1,2):
            for j in range(1,481):
                t=j/20
                ans=optimal(16,8,t,only,factor)
                if ans is None:continue
                rows.append(ans[0])
                if j%10==0 and ans[0][7]<150:jobs.append((t,only,factor,.04))
    header='t lifted factor a local typical_curvature nu_height nu_joint curvature'
    write('bound',header,rows)
    with mp.get_context('fork').Pool(6) as p:
        write('nonlinear',header+' dr stop'+outcome,p.imap(test,jobs))
