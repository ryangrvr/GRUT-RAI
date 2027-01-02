"""Separate sensitivity to the hard field stop. Never overwrite the default-stop rows."""
from radial_limit import *
def again(job):
    dr,cfl=job
    r=(np.arange(round(20/dr))+.5)*dr
    F,P=project(1,r).T
    t,z,*_=w.go(F,P/w.y(0),dr,wt=wt,bottom=400,stop=1800,cfl=cfl,mark=20,T=36,nrow=3600)
    assert np.isfinite(z).all()
    u=z[z[:,3]>=1]
    triple=-1;speed=-1
    if len(u) and np.any(u[:,3]>=3*u[0,3]):
        x=u[0]; y=u[u[:,3]>=3*x[3]][0]
        triple=y[0];speed=(y[3]-x[3])/(y[4]-x[4])
    return [dr,cfl,t,abs(z[:,2]).max(),z[-1,3],triple,speed]
if __name__=='__main__':
    w.c=rare.hill(172.52)
    with mp.get_context('fork').Pool(4) as p,open('guard.csv','w') as f:
        out=csv.writer(f,lineterminator='\n');out.writerow('dr cfl stop1800 max_sampled_center last_R triple speed'.split())
        for row in p.imap(again,[(dr,cfl) for dr in (.005,.0025) for cfl in (.4,.15)]):out.writerow(row);f.flush()
