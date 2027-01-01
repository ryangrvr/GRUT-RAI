"""Around a star: matter in its lowest state is calculated, then the space is forgotten and read back from the relations alone.   python weave_star.py"""
import numpy as np
from scipy.linalg import svd
from scipy.special import eval_legendre
from scipy.optimize import brentq
from concurrent.futures import ThreadPoolExecutor
def world(M,r0=6.,r1=15.,N=420,J=230,d=1.0,tau=1.0,ang=.1):
    f=lambda r:1-2*M/r;tor=lambda r:r+2*M*np.log(r/(2*M)-1) if M else r;xs=np.linspace(tor(r0),tor(r1),2*N+1);h=xs[2]-xs[0]
    R=np.array([brentq(lambda r:tor(r)-x,r0-1e-6,r1+1e-6) for x in xs]);g=R[1::2];q=R[0:-1:2]                                         # two halves on places that alternate
    i=np.argmin(abs(g-10.));k=int(round((d/np.sqrt(f(10.)))/h));e=np.zeros(5);ct=np.cos(ang)
    def one(K):
        rb=q;W=lambda r:K*np.sqrt(f(r))/r;A=np.zeros((N,N));ii=np.arange(N);A[ii,ii]=1/h+W(rb)/2;A[ii[1:],ii[:-1]]=-1/h+W(rb[1:])/2          # (d/dx + W) from g-places to q-places
        U,s,Vt=svd(A,lapack_driver='gesdd');sg=U@Vt;ex=np.exp(-s*tau);G=(Vt[:,i]**2*ex).sum();H1=(U[i]**2*ex).sum();H2=(U[i+1]**2*ex).sum();H=(H1+H2)/2
        a=sg[i+k,i];b=sg[i,i+k-1]                                              # both halves from the same place to the same place
        return np.array([2*K*a,2*K*b,2*K*(G+H),2*K*(G*eval_legendre(K,ct)+H*eval_legendre(K-1,ct)),0])
    with ThreadPoolExecutor(2) as p:e=sum(p.map(one,range(1,J)))
    n=lambda a,b:(1/(a*b*(f(a)*f(b))**.25))/h/(4*np.pi)
    Sr=(abs(e[0])*n(g[i],q[i+k])+abs(e[1])*n(q[i],g[i+k-1]))/2;T=e[2]*n(g[i],g[i])/2;C=e[3]*n(g[i],g[i])/2;D=[(np.pi**2*Sr)**(-1/3),0,(np.pi**2*T)**(-1/3)]
    from scipy.integrate import quad;L=lambda a,b:quad(lambda r:1/np.sqrt(f(r)),a,b)[0];tr=(L(g[i],q[i+k])+L(q[i],g[i+k-1]))/2
    t=D[2];x=brentq(lambda x:t/(np.pi**2*(t*t+x*x)**2)-C,1e-6,20);return g[i],D[0],tr,t/tau,np.sqrt(f(g[i])),x,g[i]*2*np.sin(ang/2)
import sys
for M in(0.,1.):
    v=world(M);print('2. star %.0f, at %.2f: towards the star %.4f (space %.4f), clock %.4f (space %.4f), across %.4f (space %.4f)'%((M,)+v),flush=True)
