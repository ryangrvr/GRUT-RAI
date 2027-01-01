"""How long the burst can have lasted, and whether the bend of space can still be seen.   python burst_length.py
Hill: (sinh(sqrt(2/3) x) - e)^2. Steps of the burst = integral of U / U' over the part where the room runs away (slope U'^2 / 2 U^2 < 1); by the exact motion as a check."""
import numpy as np
from scipy.integrate import quad,solve_ivp
c=np.sqrt(2/3);b=lambda x:np.sinh(c*x);sl=lambda x,e:-2*c*np.cosh(c*x)/(e-b(x))                                   # U'/U
def ends(e):
    x=np.linspace(-12,np.arcsinh(e)/c-1e-6,400001);ok=sl(x,e)**2/2<1;return x[ok][0],x[ok][-1]
def exact(e):                                                                                                   # from the far end of the flat part, at rest
    x0,x1=ends(e);f=lambda N,y:[y[1],-(3-y[1]**2/2)*(y[1]+sl(y[0],e))];ev=lambda N,y:y[1]**2/2-1;ev.terminal=True;ev.direction=1;s=solve_ivp(f,(0,1000),[x0,0.],events=ev,rtol=1e-9,atol=1e-11);return s.t[-1]
print('number e : greatest length on paper (3 pi e / 4), by the integral, by the exact motion from the far end | before the pivot, 52 steps from the end | before the largest waves that we see, about 57')
for e in(77,84,90,95,113):
    a,z=ends(e);n=quad(lambda x:-1/sl(x,e),a,z,limit=500)[0];m=exact(e);print('%4d : %5.0f %5.0f %5.0f | %4.0f | %4.0f'%(e,.75*np.pi*e,n,m,m-52,m-57))
print('largest waves: ln(0.05 / 0.00023) = %.1f steps before the pivot'%np.log(.05/.00023))
# bend today: at the beginning of the burst of order 1, then less by exp(-2 x steps before the largest waves left)
for d in(0,1,2,3,3.5,4,5,10):print('   burst began %4.1f steps before the largest waves left: bend today about %.0e  %s'%(d,np.exp(-2*d),'could be measured (errors today 0.001)' if np.exp(-2*d)>1e-3 else 'too small'))
