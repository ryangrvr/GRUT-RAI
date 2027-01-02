"""Symbolic check followed by independent raw and canonical mode evolutions."""
from patch import *
from scipy.integrate import simpson
from scipy.optimize import brentq

def algebra():
    import sympy as s
    b,e,k,v=s.symbols('b e k v',real=True)
    c=s.sqrt(1+b*b)
    deriv=lambda g:s.diff(g,b)*s.sqrt(s.Rational(2,3))*c
    y=c/s.sqrt(1+e**2)
    f=s.sqrt(y)
    U=3*(b-e)**2/(4*(1+e**2))
    D=3*k*e*(e-b)/(1+e**2)
    value=D+deriv(f)/f*deriv(U)-deriv(deriv(f))/f*v**2-(4*U-v**2)/6
    target=(3*k-s.Rational(1,2))*e*(e-b)/(1+e**2)-(deriv(s.atan(b))*v)**2/4
    assert s.simplify(value-target)==0
    print('Symbolic difference',s.simplify(value-target),flush=True)

def benchmark(r,k):
    sol=background(r);t=np.linspace(0,80,32001)
    x,v,N,H=sol(t)
    b,c,U,Ux=props(x);a=np.exp(N)
    Hd=-v*v/2+r*Kunit/a**2
    vd=-3*H*v-Ux
    fl=.5*B*b/c
    fd=fl*v
    fdd=fl*vd+(.5*B**2/c**2+fl**2)*v*v
    D=3*k*w.e*(w.e-b)/C**2
    geom=D-(fdd+3*H*fd)-(Hd+2*H**2+r*Kunit/a**2)
    delta=(3*k-.5)*w.e*(w.e-b)/C**2
    neg=-v*v/(6*c*c)
    err=max(abs(geom-delta-neg))
    fried=max(abs(3*(H**2+r*Kunit/a**2)-U-v*v/2))
    assert err<1e-11 and fried<1e-11
    integral=simpson(-neg*a,x=t)
    def root(i):
        j=np.flatnonzero(sol(t)[i][:-1]*sol(t)[i][1:]<0)[0]
        return brentq(lambda u:sol(u)[i],t[j],t[j+1])
    tc,ts=root(0),root(1)
    xc,vc=sol(tc)[:2];xs=sol(ts)[0]
    return [r,k,err,fried,tc,-vc**2/(6*C**2),ts,props(xs)[0],max(-neg),max(abs(delta)),integral,max(qL/a/H),max(abs(N-background(0)(t)[2]))]

def mode(r,k,rtol):
    sol=background(r)
    # Spectral label q^2 = eigenvalue of -Laplacian + spatial curvature.
    q=np.array([2*np.pi/16,.5,1.,1.5,2.])
    lam=q*q-r*Kunit
    def values(t):
        x,v,N,H=sol(t)
        b,c,_,_=props(x)
        a=np.exp(N)
        return b,c,a,H,v
    b,c,a,H,v=values(0)
    u=1/np.sqrt(2*q)+0j
    p=-1j*q*u
    F=u/np.sqrt(c/C)
    P=(p-(H+.5*B*b*v/c)*u)*np.sqrt(c/C)
    def raw(t,y):
        b,c,a,H,v=values(t)
        F,P=y.reshape(2,-1)
        D=3*k*w.e*(w.e-b)/C**2
        return np.r_[P/(a**3*c/C),-a*(c/C)*(lam+a*a*D)*F]
    def canonical(t,y):
        b,c,a,H,v=values(t)
        X,Y=y.reshape(2,-1)
        d=(3*k-.5)*w.e*(w.e-b)/C**2-v*v/(6*c*c)
        return np.r_[Y/a,-(q*q+a*a*d)*X/a]
    def evolve(rhs,start):
        z=solve_ivp(rhs,(0,80),start,method='DOP853',rtol=rtol,atol=rtol*.01)
        assert z.success
        return z.y[:,-1].reshape(2,-1)
    A,P=evolve(raw,np.r_[F,P])
    X,Y=evolve(canonical,np.r_[u,p])
    b,c,a,H,v=values(80)
    A*=a*np.sqrt(c/C)
    Ap=P/(a*np.sqrt(c/C))+a*(H+.5*B*b*v/c)*A
    error=(abs(A-X)+abs(Ap-Y))/(abs(X)+abs(Y))
    mix=lambda f,p:abs(np.sqrt(q/2)*f-1j*p/np.sqrt(2*q))
    return [[r,k,rtol,j,er,m1,m2] for j,er,m1,m2 in zip(q,error,mix(A,Ap),mix(X,Y))]
if __name__=='__main__':
    algebra()
    cases=[(r,k) for r in (0,1,-1,19.27,-19.27) for k in (1/6,1.13)]
    rows=[benchmark(*c) for c in cases]
    write('identity','R_multiple k identity_error constraint_error first_minimum residue_at_minimum first_turn beta_at_turn max_abs_residue max_abs_linear integral max_qL_over_aH max_abs_dln_a',rows)
    print(rows[0],flush=True)
    write('modes','R_multiple k tolerance q relative_state_error mix_raw mix_canonical',
          (a for r,k in cases[:6] for tol in (2e-10,2e-12) for a in mode(r,k,tol)))
