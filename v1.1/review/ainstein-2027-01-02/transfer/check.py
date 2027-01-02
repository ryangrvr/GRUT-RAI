import numpy as np
from scipy.integrate import quad
from scipy.special import expit
def data(name,n):
    a=np.genfromtxt(name+'.csv',names=True,delimiter=',',dtype=None,encoding='utf8')
    assert len(a)==n
    assert all(np.isfinite(a[k]).all() for k in a.dtype.names if a[k].dtype.kind in 'if')
    return a
a=data('source',24)
assert np.all(a['spacelike_fraction']>0)
assert np.max(abs(a['spacelike_energy'][:4]-a['spacelike_energy'][4:8]))<.002
assert np.max(abs(a['spacelike_fraction'][8:16]-a['spacelike_fraction'][16:]))<.005
b=data('kinetic',21)
for group in np.split(b,3):
    r=group[:6]
    assert r['maxf'].max()<=1 and r['minf'].min()>=0
    assert r['missed'].max()<1.e-6
    assert (r['ratio']<1).all()
    assert r['err_sector'].max()<1e-7 and r['err_top'].max()<1e-7
    assert r['err_sector'][2]<.1*r['err_sector'][1]
    assert abs(r['injected'][3]/r['injected'][2]-1)<1e-4
    assert abs(r['injected'][2]/r['injected'][1]-1)<1e-5
assert b[6]['maxf']>1
m=data('moving',6)
for s in ('E','P'):
    assert m['kick_'+s].max()<1e-13
    x=m['rel_'+s]
    assert x[0]>x[1]>x[2] and max(x[2:5])<2e-9 and x[-1]>.03
    assert abs(m['final_'+s][4]-m['final_'+s][2]*(1 if s=='E' else -1))<1e-12
# direct thermal integrals T=1, m=0, 12 internal states
A=.105*12/(2*np.pi**2)*quad(lambda x:x*expit(-x),0,np.inf,epsabs=1e-13,epsrel=1e-13)[0]
rho=12/(2*np.pi**2)*quad(lambda x:x**3*expit(-x),0,np.inf,epsabs=1e-13,epsrel=1e-13)[0]
assert abs(A-.21/4)<1e-14 and abs(rho-10.5*np.pi**2/30)<1e-13
# Check Lorentz covariance of the new source for four fields and non-axial boosts.
metric=np.diag([-1.,1.,1.,1.])
rng=np.random.default_rng(20270102)
def current(D): # D[mu,a] = contravariant gradient
    l,N=np.linalg.eigh(-D.T@metric@D)
    if l[-1]<=0:return np.zeros(4)
    Z=D@N[:,-1]
    return Z*np.sign(Z[0])*np.sqrt(l[-1])
worst=0.
for i in range(2000):
    D=rng.normal(size=(4,4))
    n=rng.normal(size=3);n/=np.linalg.norm(n)
    v=rng.uniform(-.9,.9);g=1/np.sqrt(1-v*v)
    B=np.eye(4);B[0,0]=g;B[0,1:]=B[1:,0]=g*v*n;B[1:,1:]+=(g-1)*np.outer(n,n)
    Q=current(D);boost=current(B@D)
    assert Q[0]>=0 and Q@metric@Q<1e-11
    worst=max(worst,np.linalg.norm(boost-B@Q)/max(1,np.linalg.norm(B@Q)))
assert worst<1.e-9
print('PASS. Thermal M2/T2',A,'rho/T4',rho,'max boost residual',worst)
# Trace correction at fixed field state, in units of M_kin^2
from sympy import symbols,sqrt,Rational,simplify
beta,eps,u=symbols('beta eps u',real=True)
alpha=sqrt(Rational(2,3))*beta/(2*sqrt(1+beta**2))
assert simplify(1+eps*alpha**2*u-eps*u/6-(1-eps*u/(6*(1+beta**2))))==0
print('Curvature correction verified')
