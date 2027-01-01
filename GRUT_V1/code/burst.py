"""The Higgs relation as the beginning: growth, slant, ripples, heat, and the owner's law.   python burst.py"""
import numpy as np,json
from scipy.optimize import brentq
from scipy.integrate import quad
# V = lam h^4/4, room for relations per edge ~ 1 + xi h^2 (units: Planck mass 2.435e18 GeV = 1). After taking the edge as the measure: U = V/(1+xi h^2)^2, and a step in h counts as dchi
A=2.10e-9;Mp=2.435e18;out={}
def world(lam,xi):
    O=lambda h:1+xi*h*h;U=lambda h:lam*h**4/4/O(h)**2;dc=lambda h:np.sqrt(O(h)+6*xi*xi*h*h)/O(h);lU=lambda h:4/h-4*xi*h/O(h);eps=lambda h:(lU(h)/dc(h))**2/2
    def eta(h):d=1e-4*h;g=lambda x:lU(x)/dc(x);return (g(h+d)-g(h-d))/2/d/dc(h)+g(h)**2                         # U''/U
    he=brentq(lambda h:eps(h)-1,.3/np.sqrt(xi),3/np.sqrt(xi));N=lambda h:quad(lambda x:dc(x)**2/lU(x),he,h,limit=200)[0];return U,eps,eta,he,N
def at(Nw,lam):                                                     # strength of the pattern fixes xi
    def f(lx):
        xi=np.exp(lx);U,eps,eta,he,N=world(lam,xi);h=brentq(lambda h:N(h)-Nw,he*1.01,40/np.sqrt(xi));return np.log(U(h)/(24*np.pi**2*eps(h))/A)
    xi=np.exp(brentq(f,np.log(200*np.sqrt(lam/.01)),np.log(5e5*np.sqrt(lam/.01))));U,eps,eta,he,N=world(lam,xi);h=brentq(lambda h:N(h)-Nw,he*1.01,40/np.sqrt(xi));return xi,U(h),eps(h),eta(h),U(he),h,he
def steps(Trh,lam=.01):                                             # how many steps before the end were our waves made? from then until today all lengths are known
    N=57.
    for _ in range(30):
        xi,U,e,et,Ue,h,he=at(N,lam);H=np.sqrt(U/3);g=106.75;rr=np.pi**2/30*g*(Trh/Mp)**4;re=min(4/3*Ue,1e9);rr=min(rr,re)
        Neff=np.log((2.7255*8.617e-14/Mp)*(43/11/g)**(1/3)/(rr/(np.pi**2/30*g))**.25)                          # from the heat until today: a_rh/a_0
        n=np.log(H/(.05*6.394e-39/Mp))+Neff-(1/3)*np.log(re/rr) if rr<re else np.log(H/(.05*6.394e-39/Mp))+Neff
        if abs(n-N)<1e-3:break
        N=n
    return N,xi,U,e,et,Ue,h,he
print('1.-3. heat (GeV), steps before the end, slant, ripples, xi for lam = 0.01, growth rate (GeV):')
for T in(1e13,1e14,1e15,1e16):
    N,xi,U,e,et,Ue,h,he=steps(T);ns=1-6*e+2*et;r=16*e;Tm=(4/3*Ue*30/np.pi**2/106.75)**.25*Mp;print('   %.0e  %.1f  %.4f  %.4f  %.0f  %.1e  (most heat possible %.1e)'%(T,N,ns,r,xi,np.sqrt(U/3)*Mp,Tm));out['%.0e'%T]=[N,ns,r,xi]
for nm,m,s in(('sky alone',.968,.003),('with galaxies',.9745,.0033)):print('   slant %.4f to %.4f against %s %.4f +- %.4f: %.1f to %.1f sigma'%(out['1e+13'][1],out['1e+15'][1],nm,m,s,abs(out['1e+13'][1]-m)/s,abs(out['1e+15'][1]-m)/s))
U_,eps,eta,he,N=world(.01,out['1e+14'][3]);print('   steps of growth possible if it starts with twice as strong a relation as when our waves were made: %.0f; it ends where the change of the room is as fast as its growth, by itself'%N(2*steps(1e14)[6]))
# 4. who gets the heat? ---------------------------------------------------------------------------------------------------------------------------------------------------------
y=.05/174e9;print('4. a half without force is tied to the Higgs relation %.0e times as strongly as the heaviest quark; its share of the heat: about %.0e; neutrinos then 3.044, measured 2.99 +- 0.07: %.1f sigma'%(y,y*y,abs(3.044-2.99)/.07))
g2,g3,gs=.51,.52,106.75
for nm,al in(('strong',.52**2/4/np.pi),('weak',.51**2/4/np.pi),('electric',.47**2/4/np.pi)):print('   %s force faster than the growth of the room below %.0e GeV'%(nm,al**2*Mp/(np.pi**2*gs/90)**.5))
# 6. the owner's law: O = what the edge has gained; S = room on the edge = 8 pi^2/H^2 ---------------------------------------------------------------------------------------------------
xi=out['1e+14'][3];U,eps,eta,he,N=world(.01,xi);S=lambda h:24*np.pi**2/U(h);S0=24*np.pi**2*4*xi**2/.01;Ns=np.array([10,20,40,60,80.]);hs=[brentq(lambda h:N(h)-n,he*1.001,60/np.sqrt(xi)) for n in Ns];O=np.array([S(h)-S0 for h in hs]);gain=np.array([2*eps(h)*S(h) for h in hs]);print('6. what is organized in one step goes with the power of what is organized already: ',np.round(np.diff(np.log(gain))/np.diff(np.log(O)),3),'; at the start the edge had room for %.1e, and organized before our waves: %.1e'%(S0,O[3]));json.dump(out,open('burst.json','w'),indent=1)
