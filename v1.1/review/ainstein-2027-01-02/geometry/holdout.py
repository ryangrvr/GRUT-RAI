"""Fresh mode checks using original F and momentum, without the residual formula."""
from limit import limit
from bounds import start,B,solve_ivp,np,write

def raw(e,q):
    A,x0,x,v=start(e)
    def factors(X,V):
        b=np.sinh(B*(X+x0))
        c=np.cosh(B*(X+x0))
        H=np.sqrt((.5*V**2+A*(b-e)**2)/3)
        return H,2*A*B*(b-e)*c,c/np.hypot(e,1),.5*B*b/c*V,.5*e*(e-b)/(1+e*e)
    def rhs(t,z):
        X,V,N=z[:3].real
        H,dU,y,l,D=factors(X,V)
        a=np.exp(N)
        return V,-3*H*V-dU,H,z[4]/(a**3*y),-a*y*(q*q+a*a*D)*z[3]
    H,_,y,l,_=factors(x,v)
    p=(-1j*q-H-l)*np.sqrt(y)
    initial=np.array([x,v,0.,1/np.sqrt(y),p])
    sol=solve_ivp(rhs,(0,80),initial,method='DOP853',rtol=1e-13,atol=1e-15)
    assert sol.success
    X,V,N=sol.y[:3,-1].real
    F,P=sol.y[3:,-1]
    H,_,y,l,_=factors(X,V)
    a=np.exp(N)
    U=F*a*np.sqrt(y);Up=P/(a*np.sqrt(y))+a*(H+l)*U
    return abs(U-1j*Up/q)/2

if __name__=='__main__':
    rows=[]
    for q in [.6,1.3]:
        b=limit(1e-13,q)[-1]
        for e in (85,115,135):
            pred=b/e**2
            obs=raw(e,q)
            rows.append([q,e,b,pred,obs,abs(pred/obs-1)])
    write('holdout','q e coefficient predicted actual relative_error',rows)
    print(max(r[-1] for r in rows))
