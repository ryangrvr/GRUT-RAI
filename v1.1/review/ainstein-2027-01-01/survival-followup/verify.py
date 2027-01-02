from path_test import *
def check(ts,p,km):
    a=direction(ts,km,p)
    k2=np.sum(abs(a)**2*K**2)
    print('ts,p,km,norm,k2',ts,p,km,np.linalg.norm(a),k2)
    for dr,cfl in ((.04,.4),(.02,.4),(.02,.2),(.01,.4)):
        r=bracket(a,20.5,dr,cfl,.003)
        print('dr,cfl,bracket,t,peak proxy',dr,cfl,*r,rare.count(r[1],k2,rare.ALL))
def spread(ts,p,km,nu):
    a=direction(ts,km,p)
    for dr,cfl,bottom in ((.04,.4,200.),(.02,.4,200.),(.02,.2,200.),(.02,.4,400.),(.01,.4,200.)):
        F,V=initial(a,dr)
        t,z,*_=w.go(nu*F,nu*V,dr,wt=wt,cfl=cfl,bottom=bottom,mark=20.,T=80,nrow=800)
        z=z[z[:,3]>0]
        if not len(z):
            print('no front',dr,cfl,bottom,nu)
            continue
        u=z[z[:,3]>=1]
        if len(u)==0 or u[-1,3]<3*u[0,3]:
            print('short front',dr,cfl,bottom,nu,z[-1])
            continue
        i=u[0];j=u[u[:,3]>=3*i[3]][0]
        print('dr,cfl,bottom,nu,t1,t2,r1,r2,v,end r',dr,cfl,bottom,nu,i[0],j[0],i[3],j[3],(j[3]-i[3])/(j[4]-i[4]),u[-1,3])
if __name__=='__main__':
    check(17.,0.,1.5)
    check(16.75,1.2,2.)
    spread(16.75,1.2,2.,19.3)
