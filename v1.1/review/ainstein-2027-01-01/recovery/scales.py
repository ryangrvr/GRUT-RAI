"""Static diagnostic for the simulated force. No vacuum tunneling inference."""
from recover import *
from scipy.optimize import brentq
from scipy.integrate import quad
from shake import Mp
M=rare.M
c=hill(172.52)
with open('scales.csv','w') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow('B time mass2 drive heat max_warm quartic20 force20 outer_min potential_depth background ratio'.split())
    for B in (100,200,400):
        for t in (21.6,26.,40.,60.,80.,100.):
            x,v,N=w.bg(t);a=np.exp(N)
            rho=(v*v/2+w.A*(np.sinh(np.sqrt(2/3)*(x+w.x0))-w.e)**2)*(Mp/M)**2
            drive=w.cm(t)/w.y(t); heat=wt[int(t/.25)]/a**2
            def q(h):
                l=.5*np.log(h*h+1e-6)
                return (c[0]+l*(c[1]+l*c[2])+.006*h*h/B**2)*h*h
            def eff(h):return drive+heat+q(h)
            high=brentq(eff,50,2*B)
            V=quad(lambda h:eff(h)*h,0,high)[0]
            out.writerow([B,t,drive+heat,drive,heat,warm/a**2,q(20),eff(20),high,-V,rho,-V/rho])
