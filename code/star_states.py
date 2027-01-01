"""Can the states that are there say by themselves how facts are to be compared from place to place?   python star_states.py"""
import numpy as np
from scipy.optimize import least_squares
r=np.random.default_rng(5);h=np.diag([1,1,-1,-1.]);e2=np.array([[0,1],[-1,0.]]);O=np.zeros((2,2));J=np.block([[e2,O],[O,e2]]);B=[z*np.eye(16)[k].reshape(4,4) for k in range(16) for z in(1,1j)]
R=np.array([np.concatenate([x for c in(b.conj().T@h+h@b,b@J-J@b.conj()) for x in(c.real.ravel(),c.imag.ravel())]) for b in B]).T;u,s,v=np.linalg.svd(R);T=np.array([sum(x*b for x,b in zip(q,B)) for q in v[(s>1e-9).sum():]]);print('turnings that keep inside against outside and the size:',len(T))
re=lambda P,A,Q:np.einsum('ik,aij,jk->a',P.conj(),np.einsum('ij,ajk->aik',h,A),Q).real if A.ndim==3 else None
def left(Z,D):                                                    # Z: states at a place, D[m]: how they change in direction m, chosen so that comparing begins at zero
    K=np.array([[np.trace(Z.conj().T@h@a@b@Z).real for b in T] for a in T]);K=(K+K.T)/2;Q=np.array([[np.linalg.solve(K,-(re(D[m],T,D[n])-re(D[n],T,D[m]))) for n in range(4)] for m in range(4)]);return Q
cr=lambda *q:r.normal(size=q)+1j*r.normal(size=q);n=3
g=[sum(r.normal()*t for t in T) for _ in range(4)];Z=cr(4,n)
# one and the same set of states, only turned from place to place: comparing gives everything back
from scipy.linalg import expm
def fit(Z,dZ):K=np.array([[np.trace(Z.conj().T@h@a@b@Z).real for b in T] for a in T]);return np.linalg.solve((K+K.T)/2,-re(Z,T,dZ))
fr=lambda x:expm(x[0]*g[0]+x[1]*g[1]+x[0]*x[1]*g[2]);d=1e-4
def A(F,x,m):q=np.array(x,float);p=q.copy();p[m]+=d;q[m]-=d;return sum(a*t for a,t in zip(fit(F(x),(F(p)-F(q))/2/d),T))
def loop(F):x=np.array([.3,.2]);k=1e-3;a0,a1=A(F,x,0),A(F,x,1);return np.linalg.norm((A(F,x+[k,0],1)-A(F,x-[k,0],1))/2/k-(A(F,x+[0,k],0)-A(F,x-[0,k],0))/2/k+a0@a1-a1@a0)
W=[cr(4,n) for _ in range(3)];print('6. left over after a circle, if the states are everywhere the same and only turned: %.0e; if they differ from place to place: %.2f'%(loop(lambda x:fr(x)@Z),loop(lambda x:Z+x[0]*W[0]+x[1]*W[1]+x[0]*x[1]*W[2])))
# can states be found whose own comparing is that of a star? -------------------------------------------------------------------------------------------------------
Mb=[np.kron(np.array([[0,1],[1,0]]),np.eye(2))]
def basis():                                                      # turnings with the place F0 = (1,1): those that keep it (6) and the 4 steps
    F0=np.vstack([np.eye(2),1j*np.eye(2)])/2**.5;keep=[];N=np.array([np.r_[(q:=(np.eye(4)-F0@F0.conj().T)@t@F0).real.ravel(),q.imag.ravel()] for t in T]).T;u,s,v=np.linalg.svd(N);k=(s>1e-9).sum();return v[k:],v[:k]
kp,st=basis();print('   of the ten, %d keep a place and %d are steps to the next'%(len(kp),len(st)))
target=np.zeros((4,4,10));q=r.normal(size=(6,6));C=r.normal(size=(3,3))+1j*r.normal(size=(3,3));C=(C+C.T)/2;C-=np.trace(C)/3*np.eye(3);kc=r.normal(size=(6,6));pairs=[(a,b) for b in range(4) for a in range(b)]
for (a,b),row in zip(pairs,kc):target[a,b]=row@kp;target[b,a]=-target[a,b]
for n in range(1,7):
    best=9.
    for tr in range(3):
        Z=cr(4,n)
        def res(p):D=(p[:16*n]+1j*p[16*n:]).reshape(4,4,n);L=left(Z,D);return np.concatenate([np.array([re(Z,T,D[m]) for m in range(4)]).ravel(),np.array([L[a,b]-target[a,b] for a,b in pairs]).ravel()])
        try:best=min(best,np.linalg.norm(least_squares(res,r.normal(size=32*n),max_nfev=60).fun))
        except np.linalg.LinAlgError:pass
    print('   with %d states at a place: any left-over of a circle can be made, missing by %.0e'%(n,best),flush=True)
    if best<1e-6:break
