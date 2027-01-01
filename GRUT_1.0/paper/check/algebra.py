"""The algebra of sections 3 and 4 of the paper, from own code (nothing of the project is used).   python algebra.py"""
import numpy as np,itertools as it,functools as ft
rng=np.random.default_rng(0);mm=lambda l:ft.reduce(np.matmul,l)
def table(n):                                                                # Cayley-Dickson products e_i e_j = s_ij e_(i xor j): (a,b)(c,d) = (ac - d* b, d a + b c*)
    def mul(x,y):
        n=len(x)
        if n==1:return x*y
        h=n//2;a,b,c,d=x[:h],x[h:],y[:h],y[h:];cj=lambda v:np.r_[v[:1],-v[1:]];return np.r_[mul(a,c)-mul(cj(d),b),mul(d,a)+mul(b,cj(c))]
    return mul
def left(n):
    mul=table(n);E=np.eye(n);return [np.array([mul(E[a],E[j]) for j in range(n)]).T for a in range(n)]
print('A. doubling with a minus: smallest |xy|/(|x||y|) in 2000 draws:',{n:round(min(np.linalg.norm(table(n)(x,y))/np.linalg.norm(x)/np.linalg.norm(y) for x,y in(rng.normal(size=(2,n)) for _ in range(2000))),6) for n in(2,4,8)},'; sixteen: (e1+e10)(e4-e15) =',table(16)(np.eye(16)[1]+np.eye(16)[10],np.eye(16)[4]-np.eye(16)[15]).any())
def null(rows,tol=1e-8):
    w,v=np.linalg.eigh(rows.T@rows);return v[:,w<tol].T
# B. after = change x before on eight parts: triples (c,b,a) of rotations with a(c x) = c(c) x + c b(x)
n=8;Lm=left(n);sk=[(i,j) for i in range(n) for j in range(i)];S=[]
for i,j in sk:m=np.zeros((n,n));m[i,j]=1;m[j,i]=-1;S.append(m)
mul=table(n);E=np.eye(n);col=[]
for which in range(3):
    for m in S:
        T=np.zeros((n,n,n))
        for p in range(n):
            for q in range(n):T[p,q]=(m@mul(E[p],E[q]) if which==2 else -mul(m@E[p],E[q]) if which==0 else -mul(E[p],m@E[q]))
        col.append(T.ravel())
K=null(np.array(col).T);print('B. ways to carry change, before and after:',len(K),'(Spin(8))');tri=lambda v:[sum(x*m for x,m in zip(v[28*k:28*k+28],S)) for k in range(3)]
J=np.array([mul(E[1],E[j]) for j in range(n)]).T;R=np.array([mul(E[j],E[1]) for j in range(n)]).T
best=None
for signs in it.product((1,-1),(0,1),repeat=3):
    Js=[signs[2*k]*(J if signs[2*k+1]==0 else R) for k in range(3)];C=np.array([np.concatenate([(a@j-j@a).ravel() for a,j in zip(tri(v),Js)]) for v in K]).T;d=len(null(C));best=max(best or 0,d)
print('   one sign for all three: %d are left (SU(3) x U(1) x U(1))'%best)
# C. sixteen complex states: ten steps, the 45, the sign, the twelve
X,Y,Z,I=np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1.+0j,-1]),np.eye(2,dtype=complex);kr=lambda *q:ft.reduce(np.kron,q);G=[]
for k in range(5):G+=[kr(*([Z]*k+[s]+[I]*(4-k))) for s in(X,Y)]
W=np.real(np.diag((-1j)**5*mm(G)));hf=np.where(W>0)[0];sub=lambda m:m[np.ix_(hf,hf)];so=[sub(G[a]@G[b]/2) for a,b in it.combinations(range(10),2)]
nine=[sub(G[a]@G[9]) for a in range(9)];anti=all(np.allclose(p@q+q@p,-2*(i==j)*np.eye(16)) for i,p in enumerate(nine) for j,q in enumerate(nine));pr=mm(nine);print('C. nine changes on 16 states, anticommuting:',anti,'; one after the other they give i:',np.allclose(pr,pr[0,0]*np.eye(16)),np.round(pr[0,0],3))
real=lambda m:np.r_[m.real.ravel(),m.imag.ravel()];rank=lambda L:np.linalg.matrix_rank(np.array([real(m) for m in L]),tol=1e-8)
Jc=sum(sub(G[2*k]@G[2*k+1]) for k in range(3));keep=null(np.array([real(m@Jc-Jc@m) for m in so]).T);g15=[sum(x*m for x,m in zip(v,so)) for v in keep];print('   rotations among the nine and their i: %d ; those that keep the color sign: %d'%(rank(so),rank(g15)))
def stab(v):return [sum(x*m for x,m in zip(c,g15)) for c in null(np.array([np.r_[(m@v).real,(m@v).imag] for m in g15]).T)]
h=np.array([np.real(np.diag(-.5j*G[2*k]@G[2*k+1])) for k in range(5)]).T[hf];neu=[i for i,w in enumerate(h) if abs(w[0]-w[1])<1e-9 and abs(w[1]-w[2])<1e-9 and abs(w[3]+w[4])<1e-9]
mx=0
for t in range(4000):
    m=rng.integers(1,17);v=np.zeros(16,complex);idx=rng.choice(16,m,replace=False);v[idx]=rng.normal(size=m)+1j*rng.normal(size=m);mx=max(mx,len(stab(v)))
s=stab(np.eye(16)[neu[0]]);print('   most of the fifteen that leave one state alone, over 4000 states: %d ; at the neutral state: %d'%(max(mx,len(s)),len(s)))
# D. charges and quantum consistency
T3=(h[:,3]+h[:,4])/2;T3R=(h[:,3]-h[:,4])/2;BL=-2*h[:,:3].sum(1)/3;y=T3R+BL/2;y=y if abs(y[neu[0]])<1e-9 else -T3R+BL/2;Q=T3+y;Lh=abs(T3)>.1
from collections import Counter
c=Counter((('left' if l else 'right (opposite)'),round(float(yy),3),round(float(q),3)) for l,yy,q in zip(Lh,y,Q));print('D. (half, y, charge): how many',dict(sorted(c.items())));print('   sums that must vanish: y %.0e, y^3 %.0e, y over weak pairs %.0e, y over color %.0e'%(y.sum(),(y**3).sum(),y[Lh].sum(),y[np.abs(np.ptp(h[:,:3],axis=1))>.5].sum()))
# E. ties by an odd number of steps, and the Higgs kind among them
B=mm([g for g in G if np.allclose(g.imag,0)]);cnt={}
for k in(1,3,5):
    V=[(B@mm([G[i] for i in t]))[np.ix_(hf,hf)] for t in it.combinations(range(10),k)];cnt[k]=(np.linalg.matrix_rank(np.array([v.ravel() for v in V])),'the same if exchanged' if np.allclose(V[0],V[0].T) else 'turned round')
print('E. ties by 1, 3, 5 steps:',cnt)
A=(B@G[6])[np.ix_(hf,hf)];twelve=s;left9=null(np.array([real(m.T@A+A@m) for m in twelve]).T);print('   carriers that leave one direction of the one-step tie alone: %d of %d'%(len(left9),len(twelve)))
# F. is the neutral state of the right half the only one with twelve? one state of each kind
nm={};[nm.setdefault(('weak' if l else 'single',round(float(yy),2)),[]).append(i) for i,(l,yy) in enumerate(zip(Lh,y))]
print('F. how many of the fifteen leave a state of each kind alone:',{k:len(stab(np.eye(16)[v[0]])) for k,v in nm.items()})
