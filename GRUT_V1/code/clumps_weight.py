"""1. Does the height of the dark waves last while their weight grows?  2. Weight and unevenness, wave by wave, with the light kinds of that time.   python clumps_weight.py"""
import numpy as np,json
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from yardstick_burst import k6,M,As
from shake_numbers import world
MeV=M*1e9;H0=1.4562e-33;T0=2.7255*8.617333e-5;hc=1.973270e-7;Ms=1.98847e30;eV=1.602177e-19;c=2.99792458e8;Om=dict(d=.2580,b=.0481)      # shares today that go with a growth of 68.26: 0.1202 and 0.0224 / h^2
# light kinds: lattice calculation of arXiv 1606.07494, table S2 (knots in log10 of T/MeV): energy, and energy / entropy
_l=np.array([0,.5,1,1.25,1.6,2,2.15,2.2,2.4,2.5,3,4,4.3,4.6,5,5.45]);_g=np.array([10.71,10.74,10.76,11.09,13.68,17.61,24.07,29.84,47.83,53.04,73.48,83.10,85.56,91.97,102.17,104.98]);_r=np.array([1.00228,1.00029,1.00048,1.00505,1.02159,1.02324,1.05423,1.07578,1.06118,1.04690,1.01778,1.00123,1.00389,1.00887,1.00750,1.00023]);G_,R_=CubicSpline(_l,_g),CubicSpline(_l,_r);gE=lambda T:G_(np.clip(np.log10(T/1e6),0,5.45));gS=lambda T:gE(T)/R_(np.clip(np.log10(T/1e6),0,5.45))
class Burst:                                                        # the swing with full motion (nothing slow assumed), from long before the end until after ~12 swings. time in 1/weight of the swing, planck mass 1
    def __init__(s,e,k):
        s.e=e;s.o=o=world(e,k);A=1/(2*(1+e*e)*k6**2);s.mb=o['m'];x0=np.arcsinh(e)/k6;U=lambda q:A*(np.sinh(k6*q)-e)**2;Uq=lambda q:2*A*(np.sinh(k6*q)-e)*k6*np.cosh(k6*q);s.U=U
        H=lambda q,v:np.sqrt((v*v/2+U(q))/3)
        f=lambda t,y:[y[1],-3*H(y[0],y[1])*y[1]-Uq(y[0]),H(y[0],y[1])]
        ev=lambda t,y:y[1]**2-U(y[0]);ev.direction=1
        q0=o['q']-.35;r=solve_ivp(f,(0,900),[q0,-Uq(q0)/3/H(q0,0),0.],events=ev,rtol=1e-10,atol=1e-12,dense_output=True,max_step=.5);s.t1=r.t_events[0][0];s.n1=r.y_events[0][0][2];s.sol=r.sol;s.T=min(r.t[-1],s.t1+80);t=np.linspace(0,s.T,60000);q,v,n=s.sol(t);s.t,s.n=t,n-s.n1;s.q=q;s.H=H(q,v);s.m2=(1+np.sinh(k6*q)**2)/(1+e*e)
        s.ex=lambda N:np.interp(-N,s.n[s.t<=s.t1],s.t[s.t<=s.t1])          # time at which N steps are left
    def wave(s,N):                                                   # one wave that leaves the edge N steps before the end. (a^3 m^2 A')' + a m^2 k^2 A = 0 ; v = a m A / k starts as the smallest unrest
        tx=s.ex(N);H=np.interp(tx,s.t,s.H);a=lambda t:np.exp(np.interp(t,s.t,s.n));m2=lambda t:np.interp(t,s.t,s.m2);k=a(tx)*H;t0=s.ex(N+4.6);hh=lambda t:np.interp(t,s.t,s.H)
        dm=lambda t:np.interp(t,s.t,np.gradient(np.log(s.m2),s.t))
        def f(t,y):A,p=y[:2]+1j*y[2:];h=-(3*hh(t)+dm(t))*p-(k/a(t))**2*A;return [p.real,h.real,p.imag,h.imag][0:1]+[h.real]+[p.imag,h.imag]
        g=lambda t,y:[y[1],-(3*hh(t)+dm(t))*y[1]-(k/a(t))**2*y[0],y[3],-(3*hh(t)+dm(t))*y[3]-(k/a(t))**2*y[2]]
        A0=k/(a(t0)*np.sqrt(m2(t0)))/np.sqrt(2*k);lg=-(hh(t0)+dm(t0)/2);y0=[A0,A0*lg,0.,-A0*k/a(t0)];tt=np.concatenate([[tx+ (s.t1-tx)*.6,s.t1],np.linspace(s.t1+3,s.T,40)]);r=solve_ivp(g,(t0,s.T),y0,t_eval=tt,rtol=1e-7,atol=1e-12*A0,method='DOP853',max_step=2.)
        Z=np.sqrt((r.y[0]**2+r.y[2]**2)*k**3/2/np.pi**2);th=k*H/2/np.pi/np.sqrt(m2(tx));return Z/th,k/(a(s.T)*hh(s.T)),m2(tt)
# 2. after the burst: a(T), growth, and each wave with constant weight ----------------------------------------------------------------------
_T=np.logspace(6.3,11.3,4000);_a=(3.909/gS(_T))**(1/3)*T0/_T;_H=np.sqrt(np.pi**2*gE(_T)/90)*_T**2/MeV;Ha=lambda a:np.exp(np.interp(np.log(a),np.log(_a[::-1]),np.log(_H[::-1])));aH=lambda m:np.exp(np.interp(np.log(m),np.log(_H),np.log(_a)))
def after(K,m,end=20.,dp=.05):                                       # K = k / (m a at H = m), all waves at once. Height 1 at the start. Returns the slow wave psi: A = Re[psi e^{-i m t}] once all is slow, and how far it is turned at a = end x a(H=m)
    s=aH(m);k=K*s*m;x=np.log(s*min(.02,.3/K.max()));A,p=np.ones_like(K),np.zeros_like(K);mt=m/Ha(np.exp(x))/2;xe=np.log(s*end)
    f=lambda a,A,p:(lambda H:(p*(k*k+a*a*m*m)/(a**3*m*m)/H,-a*m*m*A/H))(Ha(a))
    while x<xe-1e-12:
        a=np.exp(x);h=min(.02,dp*Ha(a)/np.sqrt((k.max()/a)**2+m*m),xe-x);a2,a3=np.exp(x+h/2),np.exp(x+h);k1=f(a,A,p);k2=f(a2,A+h/2*k1[0],p+h/2*k1[1]);k3=f(a2,A+h/2*k2[0],p+h/2*k2[1]);k4=f(a3,A+h*k3[0],p+h*k3[1]);A=A+h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]);p=p+h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1]);mt+=h/6*m*(1/Ha(a)+4/Ha(a2)+1/Ha(a3));x+=h
    a=np.exp(x);Ad=p*(k*k+a*a*m*m)/(a**3*m*m);w=np.sqrt((k/a)**2+m*m);z=(A+1j*Ad/w)*np.exp(1j*mt);return z*np.sqrt(m/w)   # the number of things in a wave lasts: energy m^2 |z|^2 / 2a^2 divided by w
def dark(e,k,KK=np.logspace(-2.1,1.6,90),m=1.6e-9):
    B=Burst(e,k);o=B.o;kp=.05/3.0857e22*hc;tp=B.ex(o['steps']);np_=np.log(np.exp(-o['steps'])*np.interp(tp,B.t,B.H));lk=B.n+np.log(B.H);up=B.t<=B.t1;Hp=o['H']*1e9
    psi=after(KK,m)
    for _ in range(12):
        s=aH(m);kk=KK*s*m;l=np.log(kk/kp)+np_;tx=np.interp(l,lk[up],B.t[up]);Hx=np.interp(tx,B.t,B.H)/np.interp(tp,B.t,B.H)*Hp;mx=m*np.sqrt(np.interp(tx,B.t,B.m2));P=(kk*Hx/2/np.pi/mx)**2*abs(psi)**2;I=np.trapezoid(P,np.log(KK))*m*m/2;rho=I*(s*20.)                                # rho a^3 = m^2 |psi|^2 a / 2
        want=Om['d']*3*H0**2*MeV**2;mn=m*(want/rho)**.8*1.;done=abs(mn/m-1)<1e-5;m=mn
        if done:break
    return dict(m=m,K=KK,P=P/np.trapezoid(P,np.log(KK)),psi=psi,ks=aH(m)*m/hc,N=np.interp(tx,B.t,-B.n),Tst=np.interp(np.log(m),np.log(_H),_T)/1e9,o=o,s=aH(m),B=B)
if __name__=='__main__':
    B=Burst(90.,1.3);print('1. waves followed through the burst and %d swings after it. Weight^2 grows from the exit to today, and the height at the end / the height that is taken for granted:'%((B.T-B.t1)/2/np.pi))
    for N in(45,31.5,20,10,5):
        z,kh,mm=B.wave(N);print('   leaves %4.1f steps before the end: weight^2 grows %5.0f times ; height at the end of the burst %.3f, after the swinging %.3f, changes during the swinging by %.0e (the wave is then %.0e of the edge)'%(N,1/np.interp(B.ex(N),B.t,B.m2),z[1],z[-1],np.ptp(z[1:])/z[1],kh))
    R=[]
    for e in(3e3,113.,95.,90.,84.,77.):
        D=dark(e,1.3);i=np.argmax(D['P']);R.append(dict(e=e,slant=D['o']['ns'],ripples=D['o']['r'],m=D['m']));print('2. slant %.4f, ripples %.4f: weight %.3e eV ; starts to swing at %.2f GeV ; most of it in waves of %.2e km today, that left the edge %.1f steps before the end'%(D['o']['ns'],D['o']['r'],D['m'],D['Tst'],2*np.pi/(D['K'][i]*D['ks'])/1e3,D['N'][i]))
    json.dump(R,open('clumps.json','w'),indent=1,default=float)
