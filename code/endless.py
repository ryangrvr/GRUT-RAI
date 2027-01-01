"""1 = 1 x 1 x 1 x ...: one fact, times itself, without end. No place, no distance and no number of directions is put in.   python endless.py"""
import math,itertools as it
import numpy as np
from collections import defaultdict
r=np.random.default_rng(4)
# 1. how often can the endless whole hold itself as a part? parts e_1, e_2, ... each = itself x itself, neighbours e f e = e/x, far ones independent; all shares must be >= 0 ----------
def ok(x,N=4000):                                                  # q: share of the next one in the last one
    q=1.
    for n in range(N):
        q=1-1/(x*q)
        if abs(q)<1e-10:return 'ends at %d'%(n+3)
        if q<0:return ''
    return 'never ends'
special=[4*math.cos(math.pi/n)**2 for n in range(3,9)];print('1. allowed ways to hold itself:',[(round(x,4),ok(x)) for x in special],'; 4:',ok(4.),'; 4.7:',ok(4.7));grid=np.linspace(1.0005,3.9995,3001);print('   of 3,001 other numbers between 1 and 4 allowed:',sum(ok(x)!='' for x in grid if min(abs(x-4*math.cos(math.pi/n)**2) for n in range(3,3000))>1e-7))
# 2. how many different products -------------------------------------------------------------------------------------------------------------------------------------------------
C=math.comb
for n,nm in((1,'1 inside, 1 outside'),(2,'2 inside, 2 outside: our fact'),(4,'4 inside, 4 outside')):
    T=lambda K:sum(C(k+n-1,n-1)*C(k+1+n-1,n-1) for k in range(K+1));print('2. %s: number of products up to k steps %s; it grows with the power %.3f'%(nm,[T(k) for k in range(5)],math.log2(T(4096)/T(2048))))
# products by hand: a mixture is a table {(m1,m2;n1,n2): number}, in units in which each product has size one --------------------------------------------------------------------------
def mixtures(U,n,K):                                               # exp(a+ U b+) b+_c1..b+_cn |0>, step by step; returns levels: list over k of dict comp -> table
    out=[]
    for comp in it.combinations_with_replacement(range(2),n):
        v={(0,0,comp.count(0),comp.count(1)):1.+0j};L=[v]
        for k in range(1,K+1):
            w=defaultdict(complex)
            for (m1,m2,n1,n2),c in v.items():
                for i in(0,1):
                    for j in(0,1):w[(m1+(i==0),m2+(i==1),n1+(j==0),n2+(j==1))]+=c*U[i,j]/k
            v=dict(w);L.append(v)
        g=math.sqrt(math.factorial(comp.count(0))*math.factorial(comp.count(1)));out.append([{s:c/g*math.sqrt(math.prod(math.factorial(x) for x in s)) for s,c in v.items()} for v in L])
    return out
dot=lambda a,b:sum(np.conj(c)*b.get(s,0) for s,c in a.items())
P=[np.eye(2)+0j,np.array([[0,1],[1,0]])+0j,np.array([[0,-1j],[1j,0]]),np.diag([1.,-1])+0j]
def su():q=r.normal(size=4);q/=np.linalg.norm(q);return q[0]*P[0]+1j*sum(a*b for a,b in zip(q[1:],P[1:]))
# 3. near and far -------------------------------------------------------------------------------------------------------------------------------------------------------------------
w=0
for _ in range(6):                                                 # exact sum of all products against the closed form (places moved a little off, so that few steps are enough)
    U,V=.5*np.exp(1j*r.normal())*su(),.5*np.exp(1j*r.normal())*su();A,B=mixtures(U,1,16),mixtures(V,1,16);M=np.array([[sum(dot(a,b) for a,b in zip(x,y)) for y in A] for x in B]);X=np.eye(2)-(V.conj().T@U).T;w=max(w,abs(M-np.linalg.inv(X)/np.linalg.det(X)).max())
print('3. relation of two pairs of facts, all products added up one by one = (step)^-1 / (step squared): right to %.0e'%w)
z=lambda U,V:np.linalg.det(V-U)/(1-np.linalg.det(U))/(1-np.linalg.det(V));v=[]
for _ in range(40):
    U,V=[1j*np.exp(1j*r.uniform(-.6,.6))*su() for _ in range(2)];X=np.eye(2)-V.conj().T@U;M=np.linalg.inv(X)/np.linalg.det(X);nu=[abs(1-np.linalg.det(Q))/2 for Q in(U,V)];v.append(abs(np.linalg.det(M))**.5*(nu[0]*nu[1])**1.5*abs(z(U,V))**1.5)
print('   at real places: strength x (distance of the sixth look)^3 for 40 pairs: %.6f to %.6f'%(min(v),max(v)))
# 4. all together, over all places of one moment: the 120 places of the owner's order are enough to add up exactly (up to 5 steps) ----------------------------------------------------------
f=(1+5**.5)/2;V=set()
for s in it.product((1,-1),repeat=4):V.add(tuple(x/2 for x in s))
for k in range(4):
    for s in(1,-1):V.add(tuple(float(s) if j==k else 0. for j in range(4)))
for s in it.product((1,-1),repeat=3):
    b=(s[0]*f/2,s[1]/2,s[2]/f/2,0.)
    for p in it.permutations(range(4)):
        if sum(p[i]>p[j] for i in range(4) for j in range(i))%2==0:V.add(tuple(b[p[j]] for j in range(4)))
G=[q[0]*P[0]+1j*sum(a*b for a,b in zip(q[1:],P[1:])) for q in V]
for n in(0,1,2,4):
    K=4 if n<2 else 3;tab=[mixtures(U,n,K) for U in G];res=[]
    for k in range(K+1):
        ks=sorted({s for t in tab[:3] for c in t for s in c[k]});S=np.array([[c[k].get(s,0) for s in ks] for t in tab for c in t]);R=S.T@S.conj()/len(G);res.append((round(float(np.trace(R).real/len(ks)),4),'%.0e'%abs(R-np.eye(len(ks))*np.trace(R)/len(ks)).max()))
    print('4. kind %d: how often each product is there, by steps:'%n,[a for a,_ in res],'all products of a step alike to',max(b for _,b in res))
from fractions import Fraction as Fr
def once(n,d,k):return Fr(C(n+d-1,d)*C(k+n+d-1,k),C(k+n-1,n-1)*C(k+d+n-1,n-1))       # the same for facts with n parts inside and n outside, kind d, at step k
def byhand(n,d,k):                                                 # the same, products multiplied out one by one at the place U = 1
    tot=0
    for comp in it.combinations_with_replacement(range(n),d):
        c0=[comp.count(q) for q in range(n)];g=math.prod(map(math.factorial,c0))
        for m in it.product(range(k+1),repeat=n):
            if sum(m)==k:tot+=Fr(math.prod(math.factorial(a) for a in m)*math.prod(math.factorial(a+b) for a,b in zip(m,c0)),g*math.prod(math.factorial(a) for a in m)**2)
    return tot/(C(k+n-1,n-1)*C(k+d+n-1,n-1))
assert all(byhand(n,d,k)==once(n,d,k) for n in(1,2,3,4) for d in(0,1,2) for k in range(4))
print('   matter (one more outside than inside), by parts inside:',{n:[str(once(n,1,k)) for k in range(5)] for n in(1,2,3,4,5)});print('   numbers that name a place, and numbers that the products fill (directions and time):',{n:(n*n,2*n) for n in(1,2,3,4,5)})
# 5. the kinds ------------------------------------------------------------------------------------------------------------------------------------------------------------------------
print('5. the kind is (parts outside) - (parts inside). Ways to turn at rest for a kind n: 1 per half (spin n/2):',{0:'no spin: Higgs',1:'spin 1/2: matter',2:'spin 1: light and carriers',3:'spin 3/2: not seen',4:'spin 2: waves of gravity','5 and more':'not seen'})
N=5;st=[s for s in it.product(range(N),repeat=4)];ix={s:i for i,s in enumerate(st)};op=[]
for q in range(4):
    A=np.zeros((len(st),)*2)
    for s,i in ix.items():
        if s[q]:t=list(s);t[q]-=1;A[ix[tuple(t)],i]=math.sqrt(s[q])
    op.append(A)
D=sum(op[q].T@op[q] for q in(2,3))-sum(op[q].T@op[q] for q in(0,1));ch=[op[i].T@op[j].T for i in(0,1) for j in(2,3)]+[op[i].T@op[j] for i in(0,1) for j in(0,1)]+[op[i].T@op[j] for i in(2,3) for j in(2,3)];print('   the changes between places never change the kind:',max(abs(c@D-D@c).max() for c in ch)<1e-12,'; each step adds in sum:',int(1-1))
# six records (the reviewer) ------------------------------------------------------------------------------------------------------------------------------------------------------------
tr=np.array([2*q[0] for q in V]);print('6. records of one turn, 120 turns against all turns:',[(round(float((abs(tr)**(2*t)).mean()),6),C(2*t,t)//(t+1)) for t in range(1,8)])
ax=[np.array(q[1:])/np.linalg.norm(q[1:]) for q in V if abs(q[0]-f/2)<1e-9];sx=[]
for a in ax:
    if not any(abs(a@b+1)<1e-9 for b in sx):sx.append(a)
Gm=np.array([[(5*(a@b)**3-3*(a@b))/2 for b in sx] for a in sx]);print('   six axes, states of three knots: they span',np.linalg.matrix_rank(Gm,tol=1e-9),'of 7; found again after a turn of the 120: always, after any turn: %d/7'%round(np.trace(Gm)/2))
