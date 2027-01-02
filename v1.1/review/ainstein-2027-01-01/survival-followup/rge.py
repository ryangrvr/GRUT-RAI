"""Five-coupling diagnostic from Buttazzo et al. arXiv:1307.3536, equations 96-99,101.
Reuse the branch's lower orders and weak-scale matching. Independent third order terms.
No bottom/tau Yukawas. Optional pure QCD fourth-order term."""
import numpy as np
from scipy.optimize import brentq
from pathlib import Path
import rare
def correction(q,order):
    x,y,z,t,l=q  # g1^2,g2^2,g3^2,yt^2,lambda
    k=1/(16*np.pi**2)
    a=t*(189*t/16-29*z/5-471*y/32-2827*x/800)+l*(-9*l/5+9*y/10+27*x/50)+297*z*z/5+789*y*y/64-388613*x*x/24000-3*z*y/5-137*z*x/75+123*y*x/160
    b=t*(147*t/16-7*z-729*y/32-593*x/160)+l*(-3*l+3*y/2+3*x/10)+81*z*z+324953*y*y/1728-5597*x*x/1600+39*z*y-z*x/5+873*y*x/160
    c=t*(15*t-40*z-93*y/8-101*x/40)+65*z*z/2+109*y*y/8-523*x*x/120+21*z*y+77*z*x/15-3*y*x/40
    if order==4:c-=2472.28*k*z**3
    d=(t*t*(58.6028*t+198*l-157*z-1593*y/16-2437*x/80)+l*t*(15*l/4+16*z-135*y/2-127*x/10)
       +t*(363.764*z*z+16.990*y*y-24.422*x*x+48.370*z*y+18.074*z*x+34.829*y*x)
       +l*l*(-36*l+45*y+9*x)+l*(-171*y*y/16-1089*x*x/400+117*y*x/40)
       -619.35*z**3+169.829*y**3+16.099*x**3+73.654*z*z*y-15.096*z*z*x-21.072*z*y*y-22.319*z*x*x-321*z*y*x/20-4.743*y*y*x-4.442*y*x*x)
    e=(l**3*(6011.35*l+873*t-387.452*y-77.490*x)+l*l*t*(1768.26*t+160.77*z-359.539*y-63.869*x)
       +l*l*(-790.28*y*y-185.532*x*x-316.64*y*x)+l*t*t*(-223.382*t-662.866*z-5.470*y-21.015*x)
       +l*t*(356.968*z*z-319.664*y*y-74.8599*x*x+15.1443*z*y+17.454*z*x+5.615*y*x)
       +l*y*y*(-57.144*z+865.483*y+79.638*x)+l*x*x*(-8.381*z+61.753*y+28.168*x)
       +t**3*(-243.149*t+250.494*z+74.138*y+33.930*x)
       +t*t*(-50.201*z*z+15.884*y*y+15.948*x*x+13.349*z*y+17.570*z*x-70.356*y*x)
       +t*z*(16.464*y*y+1.016*x*x+11.386*y*x)+t*y*y*(62.500*y+13.041*x)+t*x*x*(10.627*y+11.117*x)
       +z*(7.536*y**3+.663*x**3+1.507*y*y*x+1.105*y*x*x)
       -114.091*y**4-1.508*x**4-37.889*y**3*x+6.500*y*y*x*x-1.543*y*x**3)
    return k**3*np.array([x*x*a,y*y*b,z*z*c,t*d,e])
def solver(order=3):
    if order==2:return rare.running
    import inspect
    src=inspect.getsource(rare.running)
    old='return [b1,b2,b3,bt,bl]'
    assert src.count(old)==1
    ns=dict(rare.running.__globals__,correction=correction,order=order)
    exec(src.replace(old,old+'+correction(q,order)'),ns)
    return ns['run']
def fit(mt,al=.1180,mh=125.20,order=3):
    m,q=solver(order)(mt,al,mh)
    j=(m>1e10)&(m<1e17)
    return np.polyfit(np.log(m[j]/rare.M),q[4,j],2)[::-1]
if __name__=='__main__':
    for order in (2,3,4):
        fn=solver(order)
        z=fn(173.34,.1184,125.15,1.22e19)[1][:,-1]
        print(order,'reference at Planck g1,g2,g3,yt,lambda',*np.sqrt(z[:-1]),z[-1])
        for al,mh in ((.1184,125.15),(.118,125.20),(.1189,125.20)):
            print('min lambda=0, alpha_s, mh, mt',al,mh,brentq(lambda mt:fn(mt,al,mh)[1][4].min(),168,175))
    for mt in (172.10,172.52):
        print('mt',mt,'branch',rare.hill(mt),'3L',fit(mt),'3L+QCD4',fit(mt,order=4))
        for order in (3,4):
            mass=brentq(lambda m:fit(m,order=order)[0]-rare.hill(mt)[0],168,175)
            print('match constant coefficient only',order,mass)
