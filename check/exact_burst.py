"""Slant and ripples of the burst from the exact mode equations (no slow-roll formula), against the frozen table of GRUT 1.0.   python exact_burst.py
Own code: uses nothing of the project. Units M_P = 1. U = C (sinh(k q) - e)^2, k = sqrt(2/3), canonical q."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
kk=np.sqrt(2/3);As=2.10e-9;MP=2.435e18;g=106.75;kpiv=.05*6.3942e-39            # GeV today for 0.05/Mpc
def bg(e,C):
    x0=np.arcsinh(e)/kk;U=lambda q:C*(np.sinh(kk*q)-e)**2;dU=lambda q:2*C*kk*np.cosh(kk*q)*(np.sinh(kk*q)-e)
    q=-1.0 if e>500 else x0-6.3                                             # far enough up the hill; the start is forgotten
    f=lambda n,y:[y[1],-(3-y[1]**2/2)*(y[1]+dU(y[0])/U(y[0]))]
    # find a start with about 66 steps
    def total(q):
        ev=lambda n,y:y[1]**2/2-1;ev.terminal=True;s=solve_ivp(f,(0,400),[q,-dU(q)/U(q)],events=ev,rtol=1e-9,atol=1e-11,method='DOP853',dense_output=True);return s,(s.t_events[0][0] if len(s.t_events[0]) else 400)
    lo,hi=x0-1.0,x0-25.0
    for _ in range(60):
        mid=(lo+hi)/2;s,n=total(mid)
        if n>66:hi=mid
        else:lo=mid
        if abs(n-66)<.2:break
    return s,n,U
def spec(s,ne,U,Nex):                                                          # curvature and tensor power for the wave that leaves the edge Nex steps before the end
    H=lambda n:np.sqrt(U(s.sol(n)[0])/(3-s.sol(n)[1]**2/2));n1=ne-Nex;K=np.exp(n1)*H(n1);out=[]
    for scal in(1,0):
        def z(n):
            q,p=s.sol(n);return np.exp(n)*(abs(p) if scal else 1/np.sqrt(2.)*1)
        n0=n1-5.;w=lambda n:(np.log(z(n+1e-4))-np.log(z(n-1e-4)))/2e-4
        def f(n,y):
            q,p=s.sol(n);ep=p*p/2;return np.r_[y[2:],-(1-ep+2*w(n))*y[2:]-(K*np.exp(-n)/H(n))**2*y[:2]]     # R'' + (1 - eps + 2 z'/z) R' + (k/aH)^2 R = 0
        a0=np.exp(n0);u=1/np.sqrt(2*K)/z(n0);y0=[u,0,-w(n0)*u,-K/(a0*H(n0))*u]
        r=solve_ivp(f,(n0,n1+6),y0,rtol=1e-8,atol=1e-14,method='DOP853');P=K**3/2/np.pi**2*(r.y[0,-1]**2+r.y[1,-1]**2);out.append(P if scal else 8*P/2)
    return out,H(n1),K                                                          # tensor: 8 x (field of unit norm / M_P)^2 : z = a/sqrt2 gives 2x, hence /2
def world(e,k):
    C=1e-10*(90/e)**2;s,ne,U=bg(e,C);T=4e10;N=52.
    for _ in range(30):
        (Ps,Pt),H,K=spec(s,ne,U,N);sc=As/Ps;H1=H*np.sqrt(sc)*MP                 # the size of the hill from the measured strength
        He=np.sqrt(U(s.sol(ne)[0])/(3-1))*np.sqrt(sc)*MP;rho=3*He**2*MP**2;m=np.sqrt(2*C*sc*kk*kk*(1+e*e))*MP
        one=kk**2*m**3/(128*np.pi*MP**2);G=4*one*((6*k-1)**2+1);T=(90/np.pi**2/g)**.25*np.sqrt(G*MP)*(1-1/((6*k-1)**2+1))**.25
        rr=np.pi**2/30*g*T**4;n=np.log(H1/kpiv)+np.log(2.7255*8.617e-14*(43/11/g)**(1/3)/T)-np.log(rho/rr)/3
        if abs(n-N)<1e-4:break
        N=n
    d=.05;(a,_),_,K1=spec(s,ne,U,N+d);(b,_),_,K2=spec(s,ne,U,N-d);ns=1+np.log(b/a)/np.log(K2/K1);d=1.;(a2,_),_,Ka=spec(s,ne,U,N+d);(b2,_),_,Kb=spec(s,ne,U,N-d);(c,_),_,Kc=spec(s,ne,U,N);x=np.log([Ka,Kc,Kb]);y=np.log([a2,c,b2]);run=2*((y[2]-y[1])/(x[2]-x[1])-(y[1]-y[0])/(x[1]-x[0]))/(x[2]-x[0])
    return dict(e=e,k=k,N=N,ns=ns,r=Pt/Ps,run=run,H=H1,m=m,T=T)
if __name__=='__main__':
    tab={.9630:.0039,.9680:.0045,.9705:.0048,.9730:.0051,.9750:.0054}
    q=np.array([[w['ns'],w['r'],w['e'],w['H'],w['T'],w['run'],w['N'],w['m']] for w in(world(e,1.3) for e in(3000.,400.,160.,113.,95.,84.,77.,73.))]);o=np.argsort(q[:,0]);q=q[o]
    for v in q:print('mixed piece %6.0f: steps %.2f slant %.4f ripples %.5f running %+.5f | growth %.3e GeV, swing %.2e GeV, heat %.2e GeV'%(v[2],v[6],v[0],v[1],v[5],v[3],v[7],v[4]))
    print('frozen table against the exact equations:');[print('   slant %.4f: ripples frozen %.4f, exact %.5f, off by %+.5f (allowed 0.0003)'%(a,b,np.interp(a,q[:,0],q[:,1]),np.interp(a,q[:,0],q[:,1])-b)) for a,b in tab.items()]
