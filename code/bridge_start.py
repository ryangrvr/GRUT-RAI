"""Question 2 of BRIDGE.md: a closed world that begins at its smallest and at rest, as the sixth look gives it. Where must the swing begin, how much can such a world hold, and does it go over into a burst?   python bridge_start.py
The law is that of Version 1: hill (b - e)^2, b = sinh(sqrt(2/3) q), plus the small constant of today. Units: M = 1. The course does not depend on the height of the hill, because a closed world at rest at its smallest has the size sqrt(3/U)."""
import io,contextlib,numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
with contextlib.redirect_stdout(io.StringIO()):import yardstick_burst as y
k=np.sqrt(2/3);ln2=np.log(2)
def go(b0,e):                                                          # -> steps of the burst (growth of the size by e-times e while it speeds up), and how it ends
    q0=np.arcsinh(b0)/k;U0=(b0-e)**2;U=lambda q:(np.sinh(k*q)-e)**2/U0;dU=lambda q:2*(np.sinh(k*q)-e)*k*np.cosh(k*q)/U0
    def f(t,v):q,p,n,H=v;return [p,-3*H*p-dU(q),H,(U(q)-p*p)/3-H*H]      # size'' / size = (U - p^2)/3
    back=lambda t,v:v[3]+1e-9 if t>.05 else 1.;back.terminal=True;back.direction=-1
    done=lambda t,v:U(v[0])-v[1]**2 if t>1e-9 else 1.;done.direction=-1;over=lambda t,v:U(v[0])-v[1]**2 if v[2]>3 else 1.;over.terminal=True;over.direction=-1;again=lambda t,v:U(v[0])-v[1]**2 if t>1e-9 else 1.;again.direction=1
    s=solve_ivp(f,(0,4e3),[q0,0,0,0],method='LSODA',rtol=1e-8,atol=1e-10,events=(back,done,over,again),max_step=5.);down=[x[2] for x in s.y_events[1]];up_=[0.]+[x[2] for x in s.y_events[3]]                     # where speeding up ends, and where it begins again: some worlds pause, and then go into the long burst after all
    down=down if len(down)>=len(up_) else down+[s.y[2,-1]];N=max(b_-a_ for a_,b_ in zip(up_,down));chk=abs(3*(s.y[3]**2+np.exp(-2*s.y[2])/3*1)-(s.y[1]**2/2+U(s.y[0]))).max()/1.      # first law: 3 H^2 + 3/size^2 = all that is there (size^2 = 3 at the start)
    return N,('falls back' if len(s.t_events[0]) else 'lasts'),chk
bits=lambda Uh:24*np.pi**2/Uh/ln2                                       # Gibbons and Hawking: at most 24 pi^2 M^4/U, in yes-or-no questions
def other(b0,e):                                                        # the same by another way: the size itself instead of its logarithm, another solver, no stop where a world turns back
    q0=np.arcsinh(b0)/k;U0=(b0-e)**2;U=lambda q:(np.sinh(k*q)-e)**2/U0;dU=lambda q:2*(np.sinh(k*q)-e)*k*np.cosh(k*q)/U0
    f=lambda t,v:[v[1],-3*v[3]/v[2]*v[1]-dU(v[0]),v[3],v[2]*(U(v[0])-v[1]**2)/3];nothing=lambda t,v:v[2]-.02;nothing.terminal=True;big=lambda t,v:v[2]-np.exp(25);big.terminal=True
    return solve_ivp(f,(0,400),[q0,0,np.sqrt(3),0],method='DOP853',rtol=1e-11,atol=1e-13,events=(nothing,big)).y[2,-1]>1e9
if __name__=='__main__':
    print('at rest, as now (a = 8.5e118): %.1e questions'%(384*np.pi**2*8.5e118/ln2))
    for e in(75.,100.,140.):
        B=y.burst(e,1e15) or y.burst(e,1e14);H,qs=B['H']/y.M,B['q'];u=3*H*H/(np.sinh(k*qs)-e)**2;h=lambda b:u*(b-e)**2
        print('\nmixed piece e = %g: slant %.4f, ripples %.4f, seen part of the burst %.1f steps. Hill at b = 0: %.1e, so %.1e questions'%(e,B['ns'],B['r'],B['N'],h(0),bits(h(0))))
        bs=-np.logspace(6,-1,29)*1.;R=[(b,)+go(b,e) for b in bs]+[(b,)+go(b,e) for b in np.linspace(0,.999*e,16)];up=[(b,)+go(b,e) for b in e*np.array([1.01,1.1,1.5,2,3,5,10,100,1e3])]
        print('   first law kept to %.0e'%max(x[3] for x in R+up))
        for b,N,w,_ in R[::3]:print('   begins at b %9.3g : %.1e questions, burst %6.1f steps, %s'%(b,bits(h(b)),N,w))
        print('   beyond the lowest place (b > e): longest burst %.1f steps, %d of %d fall back'%(max(x[1] for x in up),sum(x[2]=='falls back' for x in up),len(up)))
        g=lambda lb,n:go(-10**lb,e)[0]-n;good=[b for b,N,w,_ in R if N>=60 and b<0];lo=min(good);i=[x[0] for x in R].index(lo);a_,b_=np.log10(-R[i-1][0]),np.log10(-lo);edge=-10**brentq(lambda l:g(l,60),b_,a_,xtol=1e-5)
        top=max(R,key=lambda x:x[1]);import scipy.optimize as so;m=so.minimize_scalar(lambda l:-go(-10**l,e)[0],bounds=(np.log10(-top[0])-.4,np.log10(-top[0])+.4),method='bounded',options=dict(xatol=1e-4));bm=-10**m.x;Nm=-m.fun;last=brentq(lambda b:go(b,e)[0]-60,0,.999*e)
        print('   a burst of at least 60 steps: only if it begins between b = %.1f and %.1f (%.2f e and %.2f e). The least a world must be able to hold for that: %.2e questions'%(edge,last,edge/e,last/e,bits(h(edge))))
        # the owner's picture: one question more each time. All the small ones fall back. How long is the burst of the first that lasts?
        cr=-10**brentq(lambda l:go(-10**l,e)[0]-3,np.log10(-edge)-1e-2,np.log10(-edge)+.05,xtol=1e-13);nc=bits(h(cr));dl=10.**-np.arange(2,8);Nd=[go(cr+(e-cr)*x/2,e)[0] for x in dl];print('   just inside the edge (%.2e questions): a world that can hold 1e-2, 1e-3 ... 1e-7 more than that has a burst of %s steps. There is no jump'%(nc,np.round(Nd,1).tolist()))
        lo,hi=-2.5*e,-e
        for _ in range(40):
            mi=(lo+hi)/2
            if other(mi,e):hi=mi
            else:lo=mi
        print('   the same edge by another way: b = %.6f, here %.6f. Still a world that falls back just outside: %s'%(hi,cr,[not other(cr*(1+x),e) for x in(1e-1,1e-2,1e-3,1e-5)]))
        size=lambda b,N:np.exp(N-B['N'])*np.sqrt(3/h(b))*H/.05*3.2616e6                                    # radius today in light years: the pattern of 0.05 per Mpc left the horizon B[N] steps before the end
        hub=14.4e9                                                          # light years: how far light comes in the time set by today's growth ; curvature share = (hub / radius)^2
        def need(x):                                                     # the world whose curvature share today is x
            fn=lambda b:np.log(size(b,go(b,e)[0])/(hub/np.sqrt(x)));return brentq(fn,cr*(1-1e-7),-1.2*e,xtol=1e-9)
        m_,l_=.314,.686;xc=brentq(lambda x:x-(27/4*m_**2*l_)**(1/3),.1,3);b1,b2=need(xc),need(.0015);print('   the owner\'s picture, one question more each time: the first world that never falls back has a curvature share of %.2f today (burst %.1f steps). Measured: less than 0.0015. For that it takes %.1f steps, and %.1e questions more'%(xc,go(b1,e)[0],go(b2,e)[0],bits(h(b2))-bits(h(b1))))
        print('   the longest burst there can be: %.0f steps, begins at b = %.1f (%.2f e). The whole would then have a radius of 10^%.0f light years. %.2f e'%(Nm,bm,bm/e,np.log10(size(bm,Nm)),Nm/e))
        sl=min((2*k*np.sqrt(1+b*b)/(e-b),b) for b in np.linspace(edge,last,4000));print('   does it roll or does it jump? least steepness %.4f against a chance jump of %.0e per step: %.0e. So it rolls everywhere, and the burst cannot go on for ever anywhere'%(sl[0],H/2/np.pi,H/2/np.pi/sl[0]))
