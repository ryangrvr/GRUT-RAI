"""Attack on 'the two halves are one theory'. Criteria: JOINED.md, written down before.   python joined.py"""
import os
for v_ in('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS'):os.environ.setdefault(v_,'2')
import numpy as np,itertools as it,sympy as sp
et=np.diag([-1.,1,1,1]);pr=list(it.combinations(range(4),2));rg=np.random.default_rng(5)
# ---------------- 1. all Lorentz invariant products of two out of: turning R_mn^ab (36), change of size W_mn (6), a force B_mn (6)
def gen(a,b):m=np.zeros((4,4));m[a,b]=1;m[b,a]=-1;return et@m
def onp(L):
    M=np.zeros((6,6))
    for j,(a,b) in enumerate(pr):
        T=np.zeros((4,4));T[a,b]=1;T[b,a]=-1;D=L@T+T@L.T;M[:,j]=[D[c,d] for c,d in pr]
    return M
Ls=[onp(gen(a,b)) for a,b in pr];N=36+6+6;sym=[(i,j) for i in range(N) for j in range(i,N)]
G=[]
for l in Ls:g=np.zeros((N,N));g[:36,:36]=np.kron(l,np.eye(6))+np.kron(np.eye(6),l);g[36:42,36:42]=l;g[42:,42:]=l;G.append(g)
M=np.zeros((len(sym),)*2)
for g in G:
    A=np.zeros((N*N,len(sym)))
    for c,(i,j) in enumerate(sym):
        Q=np.zeros((N,N));Q[i,j]=Q[j,i]=1;A[:,c]=(g.T@Q+Q@g).ravel()
    M+=A.T@A
w,v=np.linalg.eigh(M);inv=[]
for c in v[:,w<1e-8].T:
    Q=np.zeros((N,N))
    for x,(i,j) in zip(c,sym):Q[i,j]=Q[j,i]=x
    inv.append(Q)
print('1. products of two that prefer no direction, out of turning, size and one force: %d'%len(inv))
# velocities: w_i^{ab} (18), w_0^{ab} (6, only W sees them), A_i of the force (3)
def left(x):                                                                # first 24: d/dt w_m^{ab}; last 3: d/dt A_i
    w_=np.zeros((4,4,4))
    for m in range(4):
        for j,(a,b) in enumerate(pr):w_[m,a,b]=x[6*m+j];w_[m,b,a]=-x[6*m+j]
    wl=np.einsum('mab,bc->mac',w_,et);T=np.einsum('bac->abc',wl)-np.einsum('cab->abc',wl);vv=np.einsum('aab->b',T);out=np.zeros(N)
    for i,(a,b) in enumerate(pr):
        if a==0:
            # contravariant place indices (upper 0b = -lower 0b)
            for j,(c,d) in enumerate(pr):out[i*6+j]=-w_[b,c,d]
            out[36+i]=-vv[b]/3;out[42+i]=-x[24+b-1]
    return out
V=np.array([left(e) for e in np.eye(27)]).T;K=np.array([V.T@q@V for q in inv])
S=K.reshape(len(K),-1);u,s,_=np.linalg.svd(S.T@S if 0 else S,full_matrices=False);r=(s>1e-9*s[0]).sum();basis=(u.T@S)[:r].reshape(r,27,27);print('   of these have a form of motion of their own: %d'%r)
# parts that are known to be healthy: R^2, RX, X^2, W^2, B^2, BW
def quad(f):I=np.eye(27);q=lambda x:f(left(x));d=[q(e) for e in I];return np.array([[(q(I[i]+I[j])-d[i]-d[j])/2 for j in range(27)] for i in range(27)])
eps=np.zeros((4,)*4)
for p in it.permutations(range(4)):eps[p]=np.linalg.det(np.eye(4)[list(p)])
def RX(o):
    Ru=np.zeros((4,)*4)
    for i,(a,b) in enumerate(pr):
        for j,(c,d) in enumerate(pr):
            x=o[i*6+j]
            for (p,q,s1) in((a,b,1),(b,a,-1)):
                for (m,n,s2) in((c,d,1),(d,c,-1)):Ru[p,q,m,n]=s1*s2*x
    return np.einsum('mnab,ma,nb->',Ru,et,et),np.einsum('mnab,mnab->',Ru,eps)
sq=lambda o,k:sum(o[k+i]**2*(1 if a==0 else -1) for i,(a,b) in enumerate(pr));pq=lambda o:sum(o[36+i]*o[42+i]*(1 if a==0 else -1) for i,(a,b) in enumerate(pr))
kn=[quad(f) for f in(lambda o:RX(o)[0]**2,lambda o:RX(o)[0]*RX(o)[1],lambda o:RX(o)[1]**2,lambda o:sq(o,36),lambda o:sq(o,42),pq)]
kn=np.array(kn);inside=lambda X,Bs:np.linalg.norm(X.ravel()-np.array([b.ravel() for b in Bs]).T@np.linalg.lstsq(np.array([b.ravel() for b in Bs]).T,X.ravel(),rcond=None)[0])/np.linalg.norm(X)
print('   the six known ones are among them: %.0e'%max(inside(k,basis) for k in kn),'; they are',np.linalg.matrix_rank(kn.reshape(6,-1)),'forms')
# certificate: on the numbers Z that the six never move, a strictly positive weight C with tr(C K) = 0 for EVERY invariant product. Then K >= 0 forces K = 0 on Z
rk=np.linalg.matrix_rank(np.vstack(list(kn)),tol=1e-9);Z=np.linalg.svd(np.vstack(list(kn)),full_matrices=True)[2][rk:].T;nz=Z.shape[1];print('   numbers of the 27 that the six never move: %d'%nz)
A_=np.array([(Z.T@b@Z).ravel() for b in basis]);_u,_s,_v=np.linalg.svd(A_,full_matrices=False);_v=_v[_s>1e-9*_s[0]];Pn=_v.T@_v;C=np.eye(nz)
for _ in range(4000):                                                       # between 'tr(C K) = 0 for all' and 'C at least 0.2 in every direction'
    C=C-(Pn@C.ravel()).reshape(nz,nz);e,U=np.linalg.eigh((C+C.T)/2)
    if e[0]>.15:break
    C=(U*np.maximum(e,.2))@U.T
C=C-(Pn@C.ravel()).reshape(nz,nz);e=np.linalg.eigvalsh((C+C.T)/2);print('   weights that add up to zero for every product, off by %.0e, and all of them positive: smallest %.3f, largest %.3f'%(abs(A_@C.ravel()).max(),e[0],e[-1]))
ra=np.linalg.matrix_rank(A_,tol=1e-9);ns=np.linalg.svd(A_.T)[2][ra:];F=np.array([np.tensordot(c,basis,1) for c in ns]);R_=np.array([(Z.T@f).ravel() for f in F]);rr=np.linalg.matrix_rank(R_,tol=1e-9)
print('   so no healthy law may move them among themselves: of 15 forms %d are left. A healthy form then has no mixed part with them either: %d are left, the known six'%(len(F),len(F)-rr))
nsf=np.linalg.svd(R_.T)[2][rr:];six=[np.tensordot(c,F,1) for c in nsf];print('   they are R^2, RX, X^2, size x size, force x force, force x size: %s'%(max(inside(k,six) for k in kn)<1e-8 and len(six)==6))
best=-9
for _ in range(4000):c=rg.normal(size=r);X=np.tensordot(c,basis,1);X/=np.linalg.norm(X);e=np.linalg.eigvalsh(X)[0];best=max(best,e if inside(X,kn)>.05 else -9)
print('   4000 random combinations with something beyond the six: the best still has a negative direction of %.1e of its size'%best)

# ---------------- 1b. a loophole: the sideways twist a_m does not change with the size. So (v/3 + c a) compares sizes just as well
def axial(x):
    w_=np.zeros((4,4,4))
    for m in range(4):
        for j,(a,b) in enumerate(pr):w_[m,a,b]=x[6*m+j];w_[m,b,a]=-x[6*m+j]
    wl=np.einsum('mab,bc->mac',w_,et);T=np.einsum('bac->abc',wl)-np.einsum('cab->abc',wl);return np.einsum('dabc,abc->d',eps,np.einsum('ax,xbc->abc',et,T)),np.einsum('aab->b',T)
def mixed(c):
    f=lambda x:sum((axial(x)[1][i]/3+c*axial(x)[0][i])**2 for i in(1,2,3));I=np.eye(27);d=[f(e) for e in I];return np.array([[(f(I[i]+I[j])-d[i]-d[j])/2 for j in range(27)] for i in range(27)])
for c in(0.,.2,1.):X=mixed(c);print('1b. size compared by v/3 + %.1f a: most negative direction %.0e, outside the six: %.2f'%(c,np.linalg.eigvalsh(X)[0],inside(X,kn)))
# ---------------- 2. the free size: does it demand anything?
s_,ka,Om=sp.symbols('s kappa Omega',positive=True);g=sp.zeros(6);g[0,1]=g[1,0]=1;E4=sp.diag(-1,1,1,1)
for a in range(4):g[2+a,2+a]=E4[a,a]
ge=lambda u,v:u*(g*v).T-v*(g*u).T;ba=[sp.eye(6)[:,j] for j in range(6)];X_,Y_,Ea=ba[0],ba[1],ba[2:];step=lambda a,s1:ge(Ea[a],Y_)-ka/(2*s1**2)*ge(Ea[a],X_)
L=sp.diag(Om,1/Om,1,1,1,1)                                                   # other name for the same place: X -> Om X
print('\n2. the same place named with another length, X -> Om X, turns (step e, size s) into (Om e, Om s), up to which the comparison is the same thing: %s'%all(sp.simplify(L*(step(a,s_))*L.inv()-Om*step(a,Om*s_))==sp.zeros(6) or sp.simplify(L.inv()*(step(a,s_))*L-Om*step(a,Om*s_))==sp.zeros(6) for a in range(4)))
print('   so every law made of e/s has this freedom for nothing. Examples of the right power that it allows: twist x twist / s^2, R / s^2, 1/s^4, and |H|^2 / s^2')
q=step(0,s_)*step(1,s_)-step(1,s_)*step(0,s_);R,x=sp.symbols('R s0',positive=True);print('   the left-over of the ten has the size in it: its scalar is R - 12 kappa/s^2, and times itself',sp.expand((R-12*ka/s_**2)**2),' : with a fixed strength of gravity in it')
# ---------------- 3. 'a product is taken over all parts'
sx=np.array([[0,1],[1,0]],complex);sy=np.array([[0,-1j],[1j,0]]);sz=np.diag([1.+0j,-1]);I2=np.eye(2)
import functools as ft
kr=lambda *q:ft.reduce(np.kron,q);ga=[kr(sy,p)*1j for p in(sx,sy,sz)];ga=[kr(sx,I2)]+ga                         # {g0,g0}=2, {gi,gi}=-2
Mab={(a,b):(ga[a]@ga[b]-ga[b]@ga[a])/4 for a,b in pr}
print('\n3. summed over the parts: one turning alone %.0e -> R x |H|^2 would be zero as well'%max(abs(np.trace(m)) for m in Mab.values()))
tt=np.array([[np.trace(Mab[p]@Mab[q]).real for q in pr] for p in pr]);print('   turning x turning summed over the parts pairs each turning only with itself: %s. That is R_mnab R^mnab alone, and not R^2, RX, X^2'%(abs(tt-np.diag(np.diag(tt))).max()<1e-12))
T3=[sp.Rational(1,2),-sp.Rational(1,2)]*4+[0]*8;Yy=[sp.Rational(1,6)]*6+[-sp.Rational(1,2)]*2+[-sp.Rational(2,3)]*3+[sp.Rational(1,3)]*3+[1,0]
t3=sum(x*x for x in T3);yy=sum(x*x for x in Yy);print('   force x force summed over the sixteen: weak %s, y %s. One number in front of both gives (g of y / g weak)^2 = %s, so sin^2 = %s, and the three strengths would be one number'%(t3,yy,t3/yy,sp.nsimplify((t3/yy)/(1+t3/yy))))
print('   electric x size: sum of y = %s, with the same rule'%sum(Yy))
gw,gY=3e-39,.36;print('   if electric x size stands in the law with a number of order one, the dark waves feel charge by about %.0e'%(gw*gY))
# is zero for electric x size a stable choice? the relation H feels both: |(d + W - i y B) H|^2
W,B,h1,h2,d1,d2=sp.symbols('W B h1 h2 d1 d2',real=True);H=h1+sp.I*h2;DH=(d1+sp.I*d2)+(W-sp.I*B)*H;ex=sp.expand(sp.re(sp.expand(DH*sp.conjugate(DH))));print('   |DH|^2 = ... a piece W x B: %s ; W goes with %s, which stays the same if thing and opposite are exchanged (h2 -> -h2); B goes with %s, which changes its sign'%(ex.coeff(W,1).coeff(B,1),sp.factor(ex.coeff(W,1).coeff(B,0)),sp.factor(ex.coeff(B,1).coeff(W,0))))
print('   so a loop of the relation cannot make electric x size, and matter does not feel W at all')
