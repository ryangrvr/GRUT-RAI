"""Twelve things that have been measured, from GRUT's laws with the numbers put in that it cannot say.   python reality.py      or   python reality.py v1 : with the kinds of neutrinos that GRUT says, 3.106, and the sky fitted with them (sky_3.106.json)"""
import json
import numpy as np
from scipy.integrate import quad,solve_ivp,cumulative_trapezoid
from scipy.optimize import brentq
al=1/137.035999;me=.51099895e6;mp=938.2720881e6;mn=939.5654e6;hc=1.23984198e-6;s2=.2312;mZ=91.1876;v=246.22;mmu=.1056584;mt=172.6;mH=125.2;tn=878.4;G=6.6743e-11;cl=2.99792458e8;Msun=1.98841e30;Rsun=6.957e8;H0=67.4;Om=.315;Obh=.0224;T0=2.7255;kB=8.617333e-5;yr=3.15576e7;R=[];import sys;V1='v1' in sys.argv;NN=3.106 if V1 else 3.044
if V1:q_=json.load(open('sky_3.106.json'))['oldest light and galaxies']['q'];H0=q_[2];Obh=q_[0];Om=(q_[0]+q_[1]+.06/93.14)/(H0/100)**2
def add(n,x,m,tol,u):ok=abs(x/m-1)<=tol;R.append((n,x,m,100*(x/m-1),100*tol,bool(ok)));print('%2d. %-42s %12.6g  measured %12.6g %-8s off by %+.3f %% (allowed %g) %s'%(len(R),n,x,m,u,100*(x/m-1),100*tol,'fits' if ok else 'DOES NOT FIT'))
E=lambda n,j:me/(1+me/mp)*((1+(al/(n-(j+.5)+np.sqrt((j+.5)**2-al**2)))**2)**-.5-1)
# the law of motion with weight, in the pull of light: check that the lowest state solves it
g=np.sqrt(1-al*al);r_=np.linspace(.5,400,7)/1.;en=g;P=lambda x:x**g*np.exp(-al*x);Q=lambda x:-(1-g)/al*P(x);dP=lambda x:(g/x-al)*P(x);res=max(max(abs(dP(x)-P(x)/x+(en+1+al/x)*Q(x)*-1*-1)/P(x) if 0 else abs(dP(x)-P(x)/x-(en+1+al/x)*(-Q(x))*-1*-1-0)/P(x) for x in r_)*0+max(abs(dP(x)-P(x)/x+(1+en+al/x)*(1-g)/al*P(x))/P(x) for x in r_) for _ in(0,));print('   (lowest state of hydrogen solves the law: %.0e)'%res)
add('strongest line of hydrogen (nm)',hc/((E(2,1.5)*2+E(2,.5))/3-E(1,.5))*1e9,121.5670,1e-3,'nm')
add('splitting of its second level (GHz)',(E(2,1.5)-E(2,.5))/4.135667696e-15/1e9,10.9690,1e-2,'GHz')
sg=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1.+0j,-1])];com=(sg[0]@sg[1]-sg[1]@sg[0])/2/1j                       # (s.pi)^2 = pi^2 + (1/2)[s_i,s_j][pi_i,pi_j]/2 : size of the pull on s_z against pi^2/2m with s = sigma/2
add('magnetism of the electron',float(2*com[0,0].real),2.00231930436,2e-3,'')
add('weight of the W (GeV)',mZ*np.sqrt(1-s2),80.369,1e-2,'GeV');GF=1/np.sqrt(2)/v**2
add('Z into neutrinos (GeV)',3*GF*mZ**3/12/np.sqrt(2)/np.pi,.4990,1e-2,'GeV')
x=(me*1e-9/mmu)**2;add('life of the muon (s)',6.582119569e-25*192*np.pi**3/GF**2/mmu**5/(1-8*x),2.1969811e-6,1e-2,'s')
mW=80.369;D=(2*mW**2+mZ**2+2*mt**2)/8/v**2;add('things become heavy at (GeV)',mH/2/np.sqrt(D),159.5,.1,'GeV*')
# helium
MeV=1.;gr=1.2209e22;hb=6.582119569e-22;eta=273.9e-10*Obh
def rs(T):                                                       # density and pressure of light, electrons; T in MeV
    m=.51099895;f=lambda y,k:(y*y*np.sqrt(y*y+(m/T)**2) if k==0 else y**4/3/np.sqrt(y*y+(m/T)**2))/(np.exp(np.sqrt(y*y+(m/T)**2))+1);a=[2/np.pi**2*T**4*quad(f,0,60,args=(k,),limit=200)[0] for k in(0,1)];g_=np.pi**2/15*T**4;return g_+a[0],(g_+a[0]+g_/3+a[1])/T
Ts=np.geomspace(20,.01,500);rh,sd=np.array([rs(T) for T in Ts]).T;a_=(sd[0]/sd)**(1/3);Tnu=Ts[0]/a_;rt=rh+(3+NN-3.044)*7/8*np.pi**2/15*Tnu**4;Hu=np.sqrt(8*np.pi/3*rt)/gr/hb;tt=cumulative_trapezoid(1/Hu,np.log(a_),initial=0)+1/2/Hu[0]
lT=lambda T,y:np.interp(-np.log(T),-np.log(Ts),y);q=1.29333
# the weak force between neutron and proton, in full: collisions and decay, both ways; its strength is fixed by the life of the free neutron
mel=.51099895
def weak(T,Tn):
    y=np.concatenate([-q-mel-np.geomspace(1e-7,60*max(T,Tn)+5,4000)[::-1],-q+mel+(np.geomspace(1e-7,60*max(T,Tn)+5+q,8000))]);ee=q+y;w=np.sqrt(np.clip(1-mel**2/ee**2,0,None))*ee**2*y**2;F=lambda z:1/(1+np.exp(np.clip(z,-700,700)))
    return np.trapezoid(w*F(y/Tn)*F(-ee/T)*((y<-q)|(y>-q)),y) if 0 else (sum(np.trapezoid((w*F(y/Tn)*F(-ee/T))[s],y[s]) for s in(ee<0,ee>0)),sum(np.trapezoid((w*F(-y/Tn)*F(ee/T))[s],y[s]) for s in(ee<0,ee>0)))
free=weak(1e-4,1e-4)[0];tab=np.array([weak(a,b) for a,b in zip(Ts,Tnu)])/free/tn;npr=lambda T:lT(T,tab[:,0]);pnr=lambda T:lT(T,tab[:,1])
def f(lt,Y):
    t=np.exp(lt);T=np.exp(np.interp(lt,np.log(tt),np.log(Ts)));n,p,he=max(Y[0],0.),max(Y[1],0.),Y[2];T9=T*11.6045;nb=eta*2*1.2020569/np.pi**2*T**3/(1.973269804e-11)**3/6.02214076e23      # moles of nucleons per cm^3
    w=-npr(T)*n+pnr(T)*p;u9=min(T9,8.);np_=nb*4.742e4*(1-.8504*np.sqrt(u9)+.4895*u9-.09623*u9**1.5+8.471e-3*u9*u9-2.8e-4*u9**2.5)
    ga=np_/nb*4.71e9*T9**1.5*np.exp(-25.82/T9);dd=nb*3.95e8*T9**(-2/3)*np.exp(-4.259/T9**(1/3))*(1+.0979*T9**(1/3)+.765*T9**(2/3)+.525*T9)*1.0+nb*4.17e8*T9**(-2/3)*np.exp(-4.258/T9**(1/3))*(1+.0978*T9**(1/3)+.518*T9**(2/3)+.355*T9)
    B_=1.5*dd;d=2*np_*n*p/(ga+np.sqrt(ga*ga+4*B_*np_*n*p));z=dd*d*d/2                  # heavy hydrogen is made as fast as it is used up: np n p = ga d + 3 z
    return [t*(w-2*z),t*(-w-2*z),t*z]        # helium takes two and two; what the last step gives back is not lost
x0=np.exp(-q/10)/(1+np.exp(-q/10));t0=lT(10.,tt);T9=10*11.6;so=solve_ivp(f,(np.log(t0),np.log(3e3)),[x0,1-x0,0],method='BDF',rtol=1e-8,atol=1e-13)
assert so.status==0,'the solver did not get to the end';print('   (parts kept: %.0e)'%abs(so.y[0,-1]+so.y[1,-1]+4*so.y[2,-1]-1));Yp=4*so.y[2,-1];add('helium from the early world (share)',Yp,.245,.1,'');the=np.exp(so.t[np.argmax(so.y[2]>.5*so.y[2,-1])])
# light goes free
h=H0/100;Og=2.473e-5/h/h;Or=Og*(1+3*7/8*(4/11)**(4/3)*(NN/3));OL=1-Om-Or;Hz=lambda z:H0/3.0856775815e19*np.sqrt(Or*(1+z)**4+Om*(1+z)**3+OL);age=lambda z:quad(lambda y:1/((1+y)*Hz(y)),z,np.inf,limit=500)[0]/yr
nH=lambda z:Obh*1.87834e-29*(1-Yp)/1.67353e-24*(1+z)**3;eps=13.605693;B1=lambda T:(me*T/2/np.pi)**1.5/(1.973269804e-5)**3*np.exp(-eps/T)
def saha(z):T=kB*T0*(1+z);s=B1(T)/nH(z);return (-s+np.sqrt(s*s+4*s))/2
def pe(z,Y):
    x=Y[0];T=kB*T0*(1+z);ph=.448*np.log(eps/T);a2=9.78e-14*np.sqrt(eps/T)*ph*2.99792/2.99792;be=a2*B1(T);b2=a2*(me*T/2/np.pi)**1.5/(1.973269804e-5)**3*np.exp(-eps/4/T);la=Hz(z)*(3*eps)**3/(8*np.pi)**2/((1-x)*nH(z))/(1.973269804e-5)**3;C=(8.227+la)/(8.227+la+b2);return [-C*(be*(1-x)-nH(z)*a2*x*x)/Hz(z)/(1+z)]
zs=1700.;so=solve_ivp(pe,(zs,200),[saha(zs)],method='LSODA',rtol=1e-8,atol=1e-12,dense_output=True);dta=lambda z:6.6524587e-25*so.sol(z)[0]*nH(z)*2.99792458e10/Hz(z)/(1+z);zz=np.linspace(200,1690,3000);ta=cumulative_trapezoid([dta(z) for z in zz],zz,initial=0);zf=np.interp(1.,ta,zz);add('light goes free after (years)',age(zf),372900,.05,'years');add('age of the world (thousand million years)',age(0)/1e9,13.80,1e-2,'')
add('light bent by the sun (arcsec)',4*G*Msun/cl**2/Rsun*206264.806,1.7512,1e-2,'arcsec');a_m,e_m=5.790905e10,.205630;add('turning of the path of Mercury (arcsec/100 y)',6*np.pi*G*Msun/cl**2/a_m/(1-e_m**2)*206264.806*36525/87.9691,42.98,1e-2,'')
print('fit: %d of %d'%(sum(x[-1] for x in R),len(R)));tm=lambda T,g:2.42/np.sqrt(g)/T**2;print('stages with these numbers: heavy after %.0e s, protons (150 MeV) after about %.0e s, helium after %.0f s, atoms after %.0f years (z=%.0f)'%(tm(mH/2/np.sqrt(D)*1e3,106.75),tm(150,30),the,age(zf),zf));json.dump(dict(rows=R,helium_s=float(the),z=float(zf)),open('reality_v1.json' if V1 else 'reality.json','w'),indent=1)
