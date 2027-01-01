"""One order, two stars: counts, the least one has to add, and which space our demands choose.   python order.py"""
import itertools as it,math
from collections import Counter
import numpy as np
from islands_table import table
# numbers (a + b*phi)/2, phi*phi = 1 + phi ; a four-part number is a tuple of 8 whole numbers ------------------------------------------------------------------
f=(1+5**.5)/2;SG=table(4)
def mul(p,q):                                                     # exact; None if the product is not whole in halves
    A=[0]*4;B=[0]*4
    for i in range(4):
        for j in range(4):
            s=SG[i][j];a,b,c,d=p[2*i],p[2*i+1],q[2*j],q[2*j+1];A[i^j]+=s*(a*c+b*d);B[i^j]+=s*(a*d+b*c+b*d)
    return None if any(x%2 for x in A+B) else tuple(x//2 for k in range(4) for x in(A[k],B[k]))
one=(2,0)+(0,)*6;neg=lambda q:tuple(-x for x in q);con=lambda q:q[:2]+neg(q[2:]);val=lambda q:np.array([(q[2*k]+q[2*k+1]*f)/2 for k in range(4)])
twelve=[(0,1)+sum((v[(k-c)%3] for k in range(3)),()) for s in(1,-1) for t in(1,-1) for c in range(3) for v in[((0,0),(-s,s),(t,0))]]
def grow(gen,lim=400):
    G=set(gen)|{one};new=set(G)
    while new:
        P={mul(a,b) for a in G for b in new}|{mul(b,a) for a in G for b in new}
        if None in P:return None
        new=P-G;G|=new
        if len(G)>lim:return None
    return G
shell=[{one}];seen={one}
while True:
    n={mul(a,b) for a in shell[-1] for b in twelve}-seen
    if not n:break
    shell.append(n);seen|=n
print('1. new at each step:',[len(s) for s in shell],'together',len(seen),'; all combinations stay inside:',all(mul(a,b) in seen for a in seen for b in seen),len(seen)**2)
pr=Counter(mul(a,b) for a in twelve for b in twelve);byang=Counter((round(math.degrees(math.acos(min(1,val(q)[0])))),n) for q,n in pr.items());print('   two of the twelve one after the other: (angle, ways): how many',dict(sorted(byang.items())));I=seen
# 3. the least one has to add ------------------------------------------------------------------------------------------------------------------------------------------------
R9=range(-6,7);co=[(a,b) for a in R9 for b in R9];sq=lambda a,b:(2*a*a+2*a*b+3*b*b);co=[(a,b) for a,b in co if sq(a,b)<=8]
nrm=lambda q:(sum(q[2*k]**2+q[2*k+1]**2 for k in range(4)),sum(2*q[2*k]*q[2*k+1]+q[2*k+1]**2 for k in range(4)))
def cand(gold):
    L=[(a,b) for a,b in co if gold or b==0];half={}
    for x in it.product(L,repeat=2):half.setdefault((sum(a*a+b*b for a,b in x),sum(2*a*b+b*b for a,b in x)),[]).append(x[0]+x[1])
    return {u+v for k,U in half.items() for u in U for v in half.get((4-k[0],-k[1]),[])}
def largest(gold):                                                # with a table of all products, so that it is quick
    C=sorted(cand(gold));ix={q:k for k,q in enumerate(C)};n=len(C);A=np.array([[[q[2*k],q[2*k+1]] for k in range(4)] for q in C]);re_=np.zeros((n,n,4),int);ph=np.zeros((n,n,4),int)
    for i in range(4):
        for j in range(4):
            s=int(SG[i][j]);a,b=A[:,i,0][:,None],A[:,i,1][:,None];c,d=A[:,j,0][None],A[:,j,1][None];re_[:,:,i^j]+=s*(a*c+b*d);ph[:,:,i^j]+=s*(a*d+b*c+b*d)
    odd=((re_%2)|(ph%2)).any(2);T=np.array([[-1 if odd[a,b] else ix.get(tuple(int(x)//2 for k in range(4) for x in(re_[a,b,k],ph[a,b,k])),-1) for b in range(n)] for a in range(n)])
    def close(G):
        G=np.array(sorted(G))
        while True:
            P=np.unique(T[np.ix_(G,G)])
            if P[0]<0:return None
            H=np.union1d(G,P)
            if len(H)==len(G):return frozenset(int(x) for x in G)
            G=H
    Q=close([ix[tuple(2 if j==2*k else 0 for j in range(8))] for k in range(4)]);best=set();todo=[Q];done=set()
    while todo:
        G=todo.pop()
        if G in done:continue
        done.add(G);up=False
        for q in set(range(n))-G:
            H=close(list(G)+[q])
            if H is not None:up=True;todo.append(H)
        if not up:best.add(G)
    return n,[frozenset(C[k] for k in b) for b in best]
sol={}
for a,b in it.product((-1,0,1),repeat=2):sol[a,b]=np.roots([1,-a,-b])
for gold in(0,1):
    rel=['xx=%+dx%+d'%k for k,v in sol.items() if (max(abs(v.real*2-np.round(v.real*2)))>1e-9)==bool(gold)];n,B=largest(gold);print('3. relations %s: whole things of size one that fit together, at most: %s'%(', '.join(rel),[len(b) for b in B]))
print('   the two of 120 are mirror images: common to both:',len(B[0]&B[1]) if len(B)==2 else None,'; one of them is the order of 1.:',any(set(b)==I for b in B))
comm=lambda G:{mul(mul(a,b),mul(con(a),con(b))) for a in G for b in G};H24=largest(0)[1][0];Q8=grow([(0,0,2,0,0,0,0,0),(0,0,0,0,2,0,0,0)]);print('   made of its own comparisons (go one way, the other, and both back): 8:',len(comm(Q8)),' 24:',len(comm(H24)),' 120:',len(comm(I)))
# 4. which space ------------------------------------------------------------------------------------------------------------------------------------------------------------------
Lm=lambda q:np.array([[SG[i^j][j]*q[i^j] for j in range(4)] for i in range(4)]);eta=np.diag([1.,1,1,1,-1]);gen=[]
for p in range(5):
    for q in range(p):K=np.zeros((5,5));K[p,q]=1;K[q,p]=-1;gen.append(K@eta)
def keep(els):
    rows=[]
    for q in els:g=np.eye(5);g[:4,:4]=Lm(q);rows.append(np.array([(g@K-K@g).ravel() for K in gen]).T)
    return 10-(np.linalg.matrix_rank(np.vstack(rows),tol=1e-9) if rows else 0)
cl=set()
for a in I:cl.add(frozenset(mul(mul(b,a),con(b)) for b in I))
print('4. of the ten changes that all observers share, there remain: ball %d, opposite points made one %d, this order %d; classes of this order: %d'%(keep([]),keep([np.array([-1.,0,0,0])]),keep([val(q) for q in twelve]),len(cl)))
# 5. what can live in it -----------------------------------------------------------------------------------------------------------------------------------------------------
z=lambda U,V:np.linalg.det(V-U)/(1-np.linalg.det(U))/(1-np.linalg.det(V));i2=1j*np.eye(2);print('5. my equation for the distance: to itself %.0f, to its copy on the other side %.0f'%(z(i2,i2).real,z(i2,-i2).real))
th=np.array([math.acos(max(-1,min(1,val(q)[0]))) for q in I]);inv=[]
for k in range(0,62):inv.append(round(sum((k+1)*math.cos(t)**k if min(t,math.pi-t)<1e-9 else math.sin((k+1)*t)/math.sin(t) for t in th)/120))
print('   waves that fit, by number of knots:',[k for k in range(62) if inv[k]],'how many of each:',[inv[k] for k in range(62) if inv[k]])
from mpmath import mp,mpf,exp,taylor
mp.dps=60;P=lambda x:(1+x**30)/((1-x**12)*(1-x**20))
def F(t):                                                         # matter with one turning: (states up) - (states down), weighted with exp(-t*energy)
    x=exp(-t);h=mpf(10)**-20;dP=(P(x*(1+h))-P(x*(1-h)))/(2*x*h);return exp(-3*t/2)*(dP-(x*dP+2*P(x)))
ts=[mpf(k)/200 for k in range(1,14)]
from mpmath import matrix,lu_solve
A=matrix(len(ts),len(ts));b=matrix(len(ts),1)
for i,t in enumerate(ts):
    b[i]=F(t)
    for j in range(len(ts)):A[i,j]=t**(j-3)
s=lu_solve(A,b);print('   matter that turns one way only: up minus down, all together: %.6f = %.3f/360'%(float(s[3]),float(s[3]*360)))
