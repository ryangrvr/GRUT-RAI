"""Tesla's way: the places stay as they are, and a field between them does it all. And: can a star be alone in a closed world, and how strong is gravity as a pure number?   python star_tesla.py"""
from mpmath import mp,mpf,quad,sqrt,pi,cos,sin
mp.dps=40;G,c=mpf('6.6743e-11'),mpf(299792458);a=mpf('5.7909e10');e=mpf('.20563');m=G*mpf('1.98841e30')/c**2/a;r1,r2=1-e,1+e;sec=180*3600/pi
def merc(gt,gr):                                                  # gt, gr: how the field changes times and lengths at places that stay
    L=(gt(r2)-gt(r1))/(gt(r1)/gr(r1)/r1**2-gt(r2)/gr(r2)/r2**2);E=gt(r1)*(1+L/gr(r1)/r1**2)
    def f(s):r=1-e*cos(s);return sqrt(L)/r**2*e*sin(s)/sqrt(gr(r)*(E/gt(r)-1)-L/r**2)
    return (2*quad(f,[mpf('1e-12'),pi/2,pi-mpf('1e-12')])-2*pi)*sec*mpf(36525)/mpf('87.9691')
print('7. Mercury, places stay: the field does not act on itself %.1f", it does %.1f" (measured 42.98)'%(merc(lambda r:1-2*m/r,lambda r:1+2*m/r),merc(lambda r:((1-m/2/r)/(1+m/2/r))**2,lambda r:(1+m/2/r)**4)));ms=G*mpf('1.98841e30')/c**2/mpf('6.957e8');print('   light is turned by %.3f" either way. The places that stay say that it goes straight: 0'%(4*ms*sec))
import numpy as np
x=np.random.default_rng(0).normal(size=(400000,4));x/=np.linalg.norm(x,axis=1)[:,None];cap=x[:,0]>.98;opp=x[:,0]<-.98;print('8. closed world, at its smallest moment: a single star leaves an unbalanced weight of %.2f, two on opposite sides %.2f, one and an even background taken away %.2f'%(x[cap,0].mean(),(x[cap,0].sum()+x[opp,0].sum())/(cap.sum()+opp.sum()),x[cap,0].mean()-x[:,0].mean()))
l=float(c)/(69.23e3/3.0857e22*.7011**.5);print('9. strength of gravity as a pure number, like the 1/137 of light: %.0e'%(1.054571817e-34*6.6743e-11/2.99792458e8**3/l**2))
