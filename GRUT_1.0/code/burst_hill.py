"""Does the hill of the Higgs relation hold up to the beginning? All strengths from today upwards, two loops.   python burst_hill.py"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
def run(mt,al=.1180,mh=125.20,top=3e18):                            # start values at mt: Buttazzo et al. 2013
    d=(al-.1184)/.0007;L=.12604+.00206*(mh-125.15)-.00004*(mt-173.34);yt=.93690+.00556*(mt-173.34)-.00042*d;g3=1.1666+.00314*d-.00046*(mt-173.34);g2=.64779+.00004*(mt-173.34);gY=.35830+.00011*(mt-173.34)
    a1,a2,a3,t,l=5/3*gY**2,g2**2,g3**2,yt**2,L;k=1/(16*np.pi**2)
    def f(s,q):                                                      # d/d ln mu^2
        a1,a2,a3,t,l=q
        b1=a1*a1*k*(41/10)+a1*a1*k*k*(44*a3/5+27*a2/10+199*a1/50-17*t/10);b2=a2*a2*k*(-19/6)+a2*a2*k*k*(12*a3+35*a2/6+9*a1/10-3*t/2);b3=a3*a3*k*(-7)+a3*a3*k*k*(-26*a3+9*a2/2+11*a1/10-2*t)
        bt=t*k*(9*t/2-8*a3-9*a2/4-17*a1/20)+t*k*k*(-108*a3**2-23*a2**2/4+1187*a1**2/600+9*a3*a2+19*a3*a1/15-9*a2*a1/20+t*(36*a3+225*a2/16+393*a1/80)+6*l*(l-2*t)-12*t*t)
        bl=k*(l*(12*l+6*t-9*a2/2-9*a1/10)-3*t*t+9*a2**2/16+27*a1**2/400+9*a2*a1/40)+k*k*(l*l*(-156*l-72*t+54*a2+54*a1/5)+l*t*(40*a3+45*a2/4+17*a1/4-3*t/2)+l*(-73*a2**2/16+1887*a1**2/400+117*a2*a1/40)+t*t*(15*t-16*a3-4*a1/5)+t*(-9*a2**2/8-171*a1**2/200+63*a2*a1/20)+305*a2**3/32-3411*a1**3/4000-289*a2**2*a1/160-1677*a2*a1**2/800)
        return [b1,b2,b3,bt,bl]
    s=solve_ivp(f,(np.log(mt**2),np.log(top**2)),[a1,a2,a3,t,l],rtol=1e-9,atol=1e-12,dense_output=True,max_step=.5);x=np.linspace(np.log(mt**2),np.log(top**2),1500);return np.exp(x/2),s.sol(x)
low=lambda mt,al=.1180,mh=125.20:run(mt,al,mh)[1][4].min()
mu,q=run(172.52);i=np.argmin(q[4]);j=np.argmax(q[4]<0);print('5. with what is measured (quark 172.52, strong force 0.1180): the hill is lowest at %.0e GeV: %.4f; it tips over above %.0e GeV'%(mu[i],q[4][i],mu[j]))
c=brentq(low,168,175);da=brentq(lambda m:low(m,.1189),168,175)-c;dh=brentq(lambda m:low(m,.118,125.31),168,175)-c;c2=brentq(lambda m:low(m,.1184,125.15),168,175);print('   it holds if the heaviest quark weighs less than %.2f (the same inputs as Buttazzo et al. give %.2f, they have 171.53 with three loops)'%(c,c2))
sh=171.53-c2;C=c+sh;e=np.sqrt(.33**2+.5**2+da**2+dh**2+.2**2);print('   with their third loop: %.2f. Measured 172.52 +- 0.33, and 0.5 for what "mass" means here; strong force moves the limit by %.2f, Higgs by %.2f: together %.1f sigma too heavy'%(C,abs(da),abs(dh),(172.52-C)/e))
print('   the strong force that would be needed for 172.52: %.4f (measured 0.1180 +- 0.0009)'%brentq(lambda a:low(172.52-sh,a),.1165,.128));mu,q=run(C-sh-.3);print('   just below the limit: lam at 1e17 GeV %.4f'%np.interp(np.log(1e17),np.log(mu),q[4]))
