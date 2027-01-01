"""Which squares of the curvature of an independent Lorentz connection have a kinetic form without a negative direction? All Lorentz invariants, also those odd under mirror.   python squares.py"""
import numpy as np,itertools as it
eta=np.diag([-1.,1,1,1]);pr=list(it.combinations(range(4),2));n=6
def gen(a,b):                                                              # Lorentz generator on vectors
    m=np.zeros((4,4));m[a,b]=1;m[b,a]=-1;return eta@m if True else m
def onpairs(L):                                                            # on antisymmetric pairs
    M=np.zeros((n,n))
    for j,(a,b) in enumerate(pr):
        T=np.zeros((4,4));T[a,b]=1;T[b,a]=-1;D=L@T+T@L.T
        for i,(c,d) in enumerate(pr):M[i,j]=D[c,d]
    return M
Ls=[onpairs(gen(a,b)) for a,b in pr];G=[np.kron(l,np.eye(n))+np.kron(np.eye(n),l) for l in Ls]           # curvature: pair (place) x pair (turning), 36 numbers, upper indices
sym=[(i,j) for i in range(36) for j in range(i,36)];rows=[]
for g in G:                                                                # Q with g^T Q + Q g = 0
    A=np.zeros((36*36,len(sym)))
    for c,(i,j) in enumerate(sym):
        Q=np.zeros((36,36));Q[i,j]=Q[j,i]=1;A[:,c]=(g.T@Q+Q@g).ravel()
    rows.append(A)
A=np.vstack(rows);w,v=np.linalg.eigh(A.T@A);inv=v[:,w<1e-9].T;print('Lorentz invariant squares of the 36 numbers:',len(inv))
def mat(c):
    Q=np.zeros((36,36))
    for x,(i,j) in zip(c,sym):Q[i,j]=Q[j,i]=x
    return Q
inv=[mat(c) for c in inv];assert max(abs(g.T@q+q@g).max() for g in G for q in inv)<1e-9
el=[i*6+j for i,(a,b) in enumerate(pr) if a==0 for j in range(6)];print('numbers with a time derivative:',len(el))
K=[q[np.ix_(el,el)] for q in inv];rk=np.linalg.matrix_rank(np.array([k.ravel() for k in K]),tol=1e-9);print('independent kinetic forms:',rk,'(the others are total derivatives or have none)')
# split the 18 numbers by spin: place i x (boost j or turn j) -> spin 0, 1, 2
I3=np.eye(3);e=np.zeros((3,3,3))
for i,j,k in((0,1,2),(1,2,0),(2,0,1)):e[i,j,k]=1;e[i,k,j]=-1
turn=[pr.index((2,3)),pr.index((1,3)),pr.index((1,2))];sg=[1,-1,1];boost=[pr.index((0,j)) for j in(1,2,3)]
def vec(T,kind):
    x=np.zeros(18)
    for i in range(3):
        for j in range(3):x[i*6+(boost[j] if kind==0 else turn[j])]=T[i,j]*(1 if kind==0 else sg[j])
    return x/np.linalg.norm(x)
T={0:I3,1:e[2],2:np.diag([1.,-1,0])};blk=lambda k,J:np.array([[vec(T[J],a)@k@vec(T[J],b) for b in(0,1)] for a in(0,1)])
B={J:[blk(k,J) for k in K] for J in(0,1,2)};low=lambda b:np.array([b[0,0],b[1,1],2*b[0,1]])
A=np.array([np.concatenate([low(B[J][a]) for J in(0,1,2)]) for a in range(len(K))]);u,s_,v=np.linalg.svd(A);r=(s_>1e-9).sum();Z=v[r:];print('the 9 numbers of the three 2 x 2 forms (boost part, turning part, mixed; spin 0, 1, 2): %d independent, so %d relation(s) that hold for EVERY invariant square:'%(r,9-r))
for z in Z:
    z=z/z[np.argmax(abs(z))];print('   sum of  '+'  '.join('spin %d: (%+.3f boost %+.3f turn %+.3f mixed)'%((J,)+tuple(z[3*J:3*J+3])) for J in(0,1,2))+'  = 0')
# a certificate: a relation with positive weights. Then no square without negative directions can have a part of spin 1 or 2
Y=Z@Z.T;best=None
from itertools import product
rg=np.random.default_rng(0);ok=None
for _ in range(20000):
    z=rg.normal(size=len(Z))@Z;m=[np.array([[z[3*J],z[3*J+2]],[z[3*J+2],z[3*J+1]]]) for J in(0,1,2)];ev=[np.linalg.eigvalsh(q) for q in m]
    for sgn in(1,-1):
        q=[sgn*x for x in ev]
        if min(q[1].min(),q[2].min())>1e-6 and q[0].min()>-1e-9:
            if ok is None or min(q[1].min(),q[2].min())>ok[0]:ok=(min(q[1].min(),q[2].min()),sgn*z)
print('certificate with positive weights for spin 1 and 2 and none negative for spin 0:','found' if ok else 'not found')
if ok:z=ok[1]/abs(ok[1]).max();print('   weights:',z.round(3),' check on all invariants: %.0e'%abs(A@z).max())
sp0=[a for a in np.linalg.svd(A[:,3:].T)[2][np.linalg.matrix_rank(A[:,3:],tol=1e-9):]];print('squares whose part of spin 1 and 2 vanishes have %d kinetic forms: R^2, RX, X^2'%np.linalg.matrix_rank(np.array([c@A[:,:3] for c in sp0]),tol=1e-9))
