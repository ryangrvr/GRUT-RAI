"""Independent curvature transfer and the residual at constant density."""
import numpy as np
from spectrum import w,B,eps,terms,history,modes,write,lru_cache,solve_ivp
from scipy.optimize import brentq
H,dv,*_=terms(w.X,w.V)
Klow=2*np.pi/32
def background(t):
    r,Nend=history()
    x,v,N=r.sol(t)
    h,vp,_,sl=terms(x,v)
    return h,v/h,vp/v+sl*h,np.exp(N-Nend)
@lru_cache(None)
def propagate(K,before=5,match=False):
    r,Nend=history()
    tend=r.t[-1]
    def crossing(t):
        x,v,N=r.sol(t)
        return terms(x,v)[0]*np.exp(N-Nend)-K
    tx=brentq(crossing,0,tend)
    dx=Nend-r.sol(tx)[2]
    start=before if match else before+dx
    t0=brentq(lambda t:Nend-r.sol(t)[2]-start,0,tend)
    h,u,dl,a=background(t0)
    R0=1/(a*np.sqrt(2*K)*u)
    p0=(-1j*K/a-h-dl)*R0
    def rhs(t,y):
        h,u,dl,a=background(t)
        R,P=y
        return P,-(3*h+2*dl)*P-(K/a)**2*R
    s=solve_ivp(rhs,(t0,tend),np.array([R0,p0]),method='DOP853',rtol=2e-11,atol=1e-13)
    assert s.success
    hf,u,dl,af=background(tend)
    R,P=s.y[:,-1]
    phase=R.conjugate()/abs(R)
    q=u*R*phase;p=u*(P+dl*R)*phase
    a_lapse=w.V*q/(2*hf)
    Vp=-3*hf*w.V-dv
    drho=w.V*(p-w.V*a_lapse)+Vp*q
    dt=drho/(-3*hf*w.V*w.V)
    qr=q-w.V*dt
    pr=p-w.V*a_lapse-dv*dt
    assert abs(qr-u*P*phase/(3*hf))<2e-8*abs(q)
    assert abs(w.V*pr+Vp*qr)<2e-8*abs(q)
    return dx,q,p,qr,pr
if __name__=='__main__':
    q,p,*_=modes(32,5)
    dx,A,C,*_=propagate(Klow,5,True)
    print('Cross-check Q, Qdot',abs(A/q[0]-1),abs(C/p[0]-1))
    assert max(abs(A/q[0]-1),abs(C/p[0]-1))<1e-6
    rows=[]
    for k in [Klow]+[H*2.**(-j) for j in range(1,11)]:
        for depth in (5,6):
            dx,Q,P,Qr,Pr=propagate(k,depth)
            norm=np.sqrt(eps*k**3/(2*np.pi**2))
            rows.append([k,k/H,depth,dx,abs(Q),P.real,P.imag,Qr.real,Qr.imag,Pr.real,Pr.imag,abs(Qr/Q),norm*abs(Q),norm*abs(Qr)])
    write('clocks','K ratio before_exit exit_to_end Q P_real P_imag Qrho_real Qrho_imag Prho_real Prho_imag fraction flat_per_log density_per_log',rows)
