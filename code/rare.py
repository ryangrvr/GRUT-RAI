"""How unlikely is a place at which the Higgs relation falls over its hill? (Step 4 of v1.1/SAFE.md)   python rare.py      (needs gcc)
The unrest begins as chance does, wave by wave, and grows by the law. The most likely way to a lump of height nu x sigma at the time t* is the average of all worlds that have one there: F(r,t) = nu <F(r,t) F(0,t*)> / sigma. It is followed with the full law. nu_c is the least nu that runs away."""
import os,ctypes,subprocess,io,contextlib,numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
with contextlib.redirect_stdout(io.StringIO()):
    from shake import start,k6,Mp
    from burst_hill import run as running
HERE=os.path.dirname(os.path.abspath(__file__));SO=os.path.join(os.environ.get('TMPDIR','/tmp'),'lump_%d_%d.so'%(os.getuid(),os.getpid()));subprocess.run(['gcc','-O3','-march=native','-shared','-fPIC','-o',SO,HERE+'/lump.c','-lm'],check=True);C=ctypes.CDLL(SO);D=ctypes.POINTER(ctypes.c_double);C.lump.restype=ctypes.c_double
C.lump.argtypes=[ctypes.c_int]+[ctypes.c_double]*4+[D]*3+[ctypes.c_double]*6+[ctypes.c_int,D,ctypes.POINTER(ctypes.c_int),D,ctypes.c_int,ctypes.c_double]
M=3.3e13
def hill(mt,al=.1180):mu,q=running(mt-.57,al);u=np.log(mu/M);w=(mu>1e10)&(mu<1e17);return np.polyfit(u[w],q[4][w],2)[::-1]
class World:
    def __init__(s,k,mt=172.52,e=90.,T=150.,al=.1180):
        s.k,s.e=k,e;s.A,s.x0,s.X,s.V=start(e);s.sm=6*k*e/(1+e*e);s.c=hill(mt,al);A,x0=s.A,s.x0
        U=lambda x:A*(np.sinh(k6*(x+x0))-e)**2
        s.bg=solve_ivp(lambda t,q:[q[1],-3*np.sqrt((q[1]**2/2+U(q[0]))/3)*q[1]-2*A*(np.sinh(k6*(q[0]+x0))-e)*k6*np.cosh(k6*(q[0]+x0)),np.sqrt((q[1]**2/2+U(q[0]))/3)],(0,T),[s.X,s.V,0.],rtol=1e-10,atol=1e-13,dense_output=True).sol
        s.y=lambda t:np.cosh(k6*(s.bg(t)[0]+x0))/np.cosh(k6*x0);s.cm=lambda t:.5*s.sm*(e-np.sinh(k6*(s.bg(t)[0]+x0)))*s.y(t)
        s.K=np.concatenate([np.linspace(.02,4,200),np.linspace(4.04,12,200)]);s.ts=np.linspace(0,min(T,60),1201);K=s.K;n=len(K);om=np.sqrt(K**2+s.cm(0)/s.y(0));y0=s.y(0)
        def f(t,q):
            x,_,N=s.bg(t);a=np.exp(N);y=np.cosh(k6*(x+x0))/np.cosh(k6*x0);c=.5*s.sm*(e-np.sinh(k6*(x+x0)))*y;F=q.reshape(4,n);return np.concatenate([F[2]/(a**3*y),F[3]/(a**3*y),-(a*y*K*K+a**3*c)*F[0],-(a*y*K*K+a**3*c)*F[1]])
        q=solve_ivp(f,(0,s.ts[-1]),np.concatenate([1/np.sqrt(2*om*y0),0*om,0*om,-np.sqrt(om*y0/2)]),t_eval=s.ts,rtol=1e-8,atol=1e-10,method='DOP853').y.reshape(4,n,-1);s.F=q[0]+1j*q[1];s.P=q[2]+1j*q[3];s.w=np.gradient(K)*K*K/(2*np.pi**2)
    def many(s,i):                                                       # how many pieces are in each wave at the time i (empty space: 0)
        t=s.ts[i];a=np.exp(s.bg(t)[2]);y=s.y(t);om=np.sqrt(s.K**2/a**2+1e-3+np.maximum(s.cm(t)/y,0));return np.maximum((abs(s.P[:,i])**2/(a**3*y)/om+abs(s.F[:,i])**2*a**3*y*om)/2-.5,0)
    def sigma(s,i,W):return np.sqrt((s.w*W**2*abs(s.F[:,i])**2).sum())
    def path(s,i,kmax,r,soft=True):                                       # form of the most likely lump at the start, for nu = 1 ; waves that count: lifted ones, up to kmax
        n=s.many(i);W=(n/(n+1.) if soft else (n>1)*1.)*(s.K<=kmax);S=s.sigma(i,W);g=s.w*W/S;sc=np.sinc(np.outer(r,s.K)/np.pi);F=sc@(g*(s.F[:,0]*s.F[:,i].conj()).real);V=sc@(g*(s.P[:,0]*s.F[:,i].conj()).real)/s.y(0);k2=(s.w*W**2*abs(s.F[:,i])**2*s.K**2).sum()/S**2;return F,V,S*np.sqrt(s.y(s.ts[i])),k2
    def go(s,F,V,dr,T=80.,t0=0.,loss=.0125,warm=0.,bottom=0.,stop=1000.,mark=10.,cfl=.4,nrow=400,wt=None):
        x,v,N=s.bg(t0);bg=np.array([s.A,s.e,s.sm,s.x0,*s.c,x,v,np.exp(N)]);F=np.ascontiguousarray(F,float).copy();V=np.ascontiguousarray(V,float).copy();rows=np.zeros((nrow,5));g=ctypes.c_int();p=lambda a:a.ctypes.data_as(D)
        t=C.lump(len(F),dr,cfl,t0,T,p(bg),p(F),p(V),loss,.21,warm,bottom,stop,mark,nrow,p(rows),ctypes.byref(g),p(np.ascontiguousarray(wt if wt is not None else [0.],float)),len(wt) if wt is not None else 0,.25);return t,rows[:g.value],F,V
    def warmth(s):                                                       # the largest weight (squared, x size^2) that warmth can give: ALL energy of the lifted waves of all four parts becomes warm top quarks at once ; y^2/4 + (3 g^2 + gy^2)/16 = 0.12
        b=0
        for i in range(40,len(s.ts),20):
            t=s.ts[i];a=np.exp(s.bg(t)[2]);om=np.sqrt(s.K**2/a**2+1e-3+np.maximum(s.cm(t)/s.y(t),0));r=4*(s.w*s.many(i)*om).sum()/a**3*a**4;b=max(b,r)
        return .12*np.sqrt(30*b/np.pi**2/10.5)
    def lost(s,T=150.):                                                  # the same weight from what is really lost into top quarks, from the moment it is lost, warm at once. A pair has to be light enough for it
        tt=np.arange(0,T,.25);E=0;o=[];c=3*.21/16/np.pi
        for t in tt:
            i=min(int(round(t/s.ts[-1]*(len(s.ts)-1))),len(s.ts)-1);a=np.exp(s.bg(t)[2]);ai=np.exp(s.bg(s.ts[i])[2]);w0=np.sqrt(abs(s.cm(t)/s.y(t)));om=np.sqrt(s.K**2/ai**2+1e-3+np.maximum(s.cm(s.ts[i])/s.y(s.ts[i]),0));n=s.many(i);r=4*(s.w*n*om).sum()*ai;h=s.sigma(i,1.*(n>.5))*np.sqrt(s.y(s.ts[i]))
            E+=.25*c*w0*(2*np.sqrt(.21/2)*h<w0)*r;o.append(.12*np.sqrt(30*E/np.pi**2/10.5))
        return np.array(o)
    def nu(s,i,kmax,dr=.04,R=24.,hi=60.,soft=True,**kw):
        r=(np.arange(int(R/dr))+.5)*dr;F,V,S,k2=s.path(i,kmax,r,soft);f=lambda q:s.go(q*F,q*V,dr,**kw)[0]>0
        if not f(hi):return np.inf,S,k2,-1
        lo=0.
        while hi-lo>.02:
            m=(lo+hi)/2
            if f(m):hi=m
            else:lo=m
        return hi,S,k2,s.go(hi*F,hi*V,dr,**kw)[0]
BOX=16.**3;ALL=1.6e74*BOX
def count(nu,k2,vol):return vol*(k2/3)**1.5*nu**5*np.exp(-nu**2/2)/(2*(2*np.pi)**1.5)          # places higher than nu for four equal parts of chance (the number of hills of such a field)
def least(w,kmaxs=(1.5,2.,3.,4.,6.),every=40,**kw):
    b=(np.inf,)
    for i in range(20,len(w.ts),every):
        for km in kmaxs:
            n,S,k2,t=w.nu(i,km,hi=min(b[0]-.01,60.),**kw)             # a way that is not better than the best so far is dropped after one run
            if n<b[0]:b=(n,w.ts[i],km,S,k2,t)
    return b
if __name__=='__main__':
    import time
    for k in(1.13,1.3,1.5,1.7):
        T=time.time();w=World(k);print('k %.2f  sigma(h) of the lifted waves at t = 2,5,10,20,40,60:'%k,[round(w.path(int(t/60*1200),12.,np.array([.1]))[2],3) for t in(2,5,10,20,40,60)]);b=least(w,every=100,kmaxs=(2.,4.));print('   least nu %.2f at t* = %.1f, waves to %.1f, sigma %.3f, runs away at %.1f ; expected in a box %.1e, in all %.1e   (%.0f s)'%(*b[:4],b[5],count(b[0],b[4],BOX),count(b[0],b[4],ALL),time.time()-T),flush=True)
