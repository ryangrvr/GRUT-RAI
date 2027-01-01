"""Question 3 of v1.1/HEAT.md: the ways over the gap once more, with the heat of Version 1, every edge calculated by itself, and counts without rounding.   python crossing_heat.py [k ...]   (needs gcc)"""
import sys,os,ctypes,subprocess,io,contextlib,numpy as np
from scipy.optimize import brentq
with contextlib.redirect_stdout(io.StringIO()):
    import yardstick_burst as y
    import shake_numbers as sn
HERE=os.path.dirname(os.path.abspath(__file__));SO=os.path.join(os.environ.get('TMPDIR','/tmp'),'crossing_fast_%d.so'%os.getuid());subprocess.run(['gcc','-O3','-shared','-fPIC','-o',SO,HERE+'/crossing_fast.c','-lm'],check=True);C=ctypes.CDLL(SO);C.burst.restype=ctypes.c_double;C.burst.argtypes=[ctypes.c_double]*3+[ctypes.POINTER(ctypes.c_int)]
K=np.sqrt(2/3);ln2=np.log(2);hub=14.4e9;m_,l_=.314,.686;XC=brentq(lambda x:x-(27/4*m_**2*l_)**(1/3),.1,3);XM=.0015
def go(b,e,tol=1e-12):q=ctypes.c_int();N=C.burst(b,e,tol,ctypes.byref(q));return N,q.value
def edge(e):                                                            # the last place at which a world still falls back
    lo,hi=-2.5*e,-e
    for _ in range(60):
        mi=(lo+hi)/2
        if go(mi,e)[0]>3:hi=mi
        else:lo=mi
    return hi
def four(e,k,be,T=None):                                               # questions: the first that never falls back, the first that is not curved ; and the same at the upper end
    B=y.burst(e,T or sn.world(e,k)['heat']);H,qs=B['H']/y.M,B['q'];u=3*H*H/(np.sinh(K*qs)-e)**2;n=lambda b:24*np.pi**2/(u*(b-e)**2)/ln2
    f=lambda b,x:2*(np.log(hub)-(go(b,e)[0]-B['N'])-np.log(np.sqrt(3/(u*(b-e)**2))*H/.05*3.2616e6))-np.log(x)
    lo=[np.exp(brentq(lambda l:f(be+np.exp(l),x),np.log(1e-9*e),np.log(.5*e),xtol=1e-11)) for x in(XC,XM)];hi=[brentq(f,0,.3*e,args=(x,),xtol=1e-12) for x in(XC,XM)];return n(be+lo[0]),n(be+lo[1]),n(hi[1])
def first(rule,n):
    if rule=='a':return np.ceil(n)
    if rule=='b':m=np.ceil((-1+np.sqrt(1+4*n))/2);return m*(m+1)
    if rule=='c':
        m=np.floor(np.cbrt(3*n))-3
        while m*(m+1)*(m+2)/3<n:m+=1
        return m*(m+1)*(m+2)/3
    f=float(rule);m=6.
    while m<n:m*=f
    return m
if __name__=='__main__':
    print('third way, the edge: b = %.6f at e = 75, %.6f at e = 115 ; the two others: -132.4547 to -132.4584, and -203.1218'%(edge(75.),edge(115.)))
    es=np.linspace(75,140,400);be=[edge(e) for e in es]
    for name,k,T in [('the heat I had used at first, 1e15 GeV',1.3,1e15)]+[('k = %.2f'%k,k,None) for k in([float(a) for a in sys.argv[1:]] or [1.13,1.3,1.6])]:
        R=[four(e,k,b,T) for e,b in zip(es,be)];print('\n%s: heat %s GeV. Lasts from %.2e to %.2e questions ; strip that is curved today: %.1e to %.1e of it'%(name,'1e15' if T else '%.1e to %.1e'%(sn.world(75.,k)['heat'],sn.world(140.,k)['heat']),R[0][0],R[-1][0],R[0][1]/R[0][0]-1,R[-1][1]/R[-1][0]-1))
        print('   not curved, of 400: '+', '.join('%s %d'%(nm,sum(lo<=first(r,n0)<=hi for n0,lo,hi in R)) for r,nm in(('a','one more'),('b','like an edge'),('c','like a room'),('2','twice'),('3','three times'),('4','four'),('5','five'),('6','six'),('7','seven'),('8','eight'))))
        q=np.arange(1,1001.);bad=0
        for n0,lo,hi in R:m=q*2.**np.ceil(np.log2(n0/q)-1e-15);bad+=int(((m<lo)|(m>hi)).sum())
        print('   twice, from every beginning between 1 and 1000: fails in %d of 400000'%bad)
