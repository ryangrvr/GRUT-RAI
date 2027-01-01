"""Steps there and back, records and looks, and a test with six records that needs nothing from outside.   python records.py"""
import itertools as it,math
import numpy as np
from fractions import Fraction as Fr
from collections import defaultdict
# 4. steps there and back: X_ij = c a+_i b+_j + (back) ; numbers exact. A state: {(a1,a2,b1,b2): number} in products that are not yet of size one ---------------------------------
def up(v,i,j):
    o=defaultdict(Fr)
    for s,c in v.items():t=list(s);t[i]+=1;t[2+j]+=1;o[tuple(t)]+=c
    return o
def back(v,i,j):                                                  # eps eps a_k b_l, with 1/(n(n+1)) on level n
    k,l=1-i,1-j;sg=(1 if i<k else -1)*(1 if j<l else -1);o=defaultdict(Fr)
    for s,c in v.items():
        n=s[0]+s[1]
        if s[k] and s[2+l]:t=list(s);t[k]-=1;t[2+l]-=1;o[tuple(t)]+=c*sg*s[k]*s[2+l]*Fr(1,n*(n+1))
    return o
def add(*L):
    o=defaultdict(Fr)
    for f,v in L:
        for s,c in v.items():o[s]+=f*c
    return {s:c for s,c in o.items() if c}
X=lambda v,i,j,bk=1:add((1,up(v,i,j)),(bk,back(v,i,j)));st=[(a,n-a,b,n-b) for n in range(7) for a in range(n+1) for b in range(n+1)];pr=list(it.product((0,1),repeat=2));bad=0;d1=d0=0
for s in st:
    v={s:Fr(1)}
    for p,q in it.combinations(pr,2):bad+=X(X(v,*q),*p)!=X(X(v,*p),*q)
    det=lambda bk:add((1,X(X(v,1,1,bk),0,0,bk)),(-1,X(X(v,1,0,bk),0,1,bk)));d1+=det(1)=={s:1};d0+=det(0)=={}
print('4. two and two: steps there and back, %d states: pairs that disturb each other: %d; x^2+y^2+z^2+w^2 = 1 on %d of %d; steps there alone give 0 on %d'%(len(st),bad,d1,len(st),d0))
def sort(n):                                                       # is a step back of the same sort as a step there? compare how both turn: n and its mirror image are the same only if a fixed matrix links them
    r=np.random.default_rng(1);rows=[]
    for _ in range(6):
        q,_=np.linalg.qr(r.normal(size=(n,n))+1j*r.normal(size=(n,n)));q=q/np.linalg.det(q)**(1/n);rows.append(np.kron(q,np.eye(n))-np.kron(np.eye(n),q.conj().T))        # q E = E q*
    return n*n-np.linalg.matrix_rank(np.vstack(rows),tol=1e-9)
print('   is the way back of the same sort as the way there (1 yes, 0 no), by parts on each side:',{n:int(sort(n)) for n in(2,3,4,5)})
# 5. records ---------------------------------------------------------------------------------------------------------------------------------------------------------------------
r=np.random.default_rng(2);x=r.normal(size=4)+1j*r.normal(size=4);x/=np.linalg.norm(x);y=x+.35*(r.normal(size=4)+1j*r.normal(size=4));y/=np.linalg.norm(y);a,b=x,y;look=[];rec=[];c,d=x,y
for k in range(6):look.append(abs(np.vdot(c,d)));rec.append(abs(np.vdot(a,b)));c,d=np.r_[c,0*c],np.r_[d,0*d];a,b=np.kron(a,x),np.kron(b,y)
print('5. how alike two things are after 0..5 looks:',np.round(look,3),' after 1..6 times itself:',np.round(rec,3))
f=(1+5**.5)/2;V=set()
for s in it.product((1,-1),repeat=4):V.add(tuple(t/2 for t in s))
for k in range(4):
    for s in(1,-1):V.add(tuple(float(s) if j==k else 0. for j in range(4)))
for s in it.product((1,-1),repeat=3):
    b_=(s[0]*f/2,s[1]/2,s[2]/f/2,0.)
    for p in it.permutations(range(4)):
        if sum(p[i]>p[j] for i in range(4) for j in range(i))%2==0:V.add(tuple(b_[p[j]] for j in range(4)))
V=np.array(sorted(V));t=2*np.pi*np.arange(120)/120;cur=np.array([np.cos(t),np.sin(t),np.cos(2*t),np.sin(2*t)]).T/2**.5;big=r.normal(size=(600,4));big/=np.linalg.norm(big,axis=1)[:,None]
def ranks(Q,m=7):
    B=1+4*Q@Q.T;C=B.copy();o=[]
    for _ in range(m):w=np.linalg.eigvalsh(C/abs(C).max());o.append(int((w>1e-10*w[-1]).sum()));C=C*B
    return o
print('   different things that can be told apart by 1..7 records: ball',ranks(big),' the 120',ranks(V),' a closed line',ranks(cur))
# 6. six facts with spin 3 and six that stay at home, tied so that they are together nothing; one set goes round; how much do they turn together afterwards? ----------------------------------
def Jm(j):m=np.arange(j,-j-1,-1);Z=np.diag(m).astype(complex);Pp=np.diag(np.sqrt(j*(j+1)-m[1:]*(m[1:]+1)),1).astype(complex);return (Pp+Pp.T)/2,(Pp-Pp.T)/2j,Z
j=3;J=Jm(j);n=7;I=np.eye(n);T=[np.kron(a,I)+np.kron(I,a) for a in J];J2=sum(a@a for a in T);w,E=np.linalg.eigh(J2);tot=np.round((-1+np.sqrt(1+4*w))/2).astype(int);om=E[:,tot==0][:,0]
def D(q):
    w0=np.clip(q[0],-1,1);a=2*np.arccos(w0);ax=q[1:]/max(1e-15,np.linalg.norm(q[1:]));G=sum(x*y for x,y in zip(ax,J));l,U=np.linalg.eigh(G);return (U*np.exp(-1j*a*l))@U.conj().T
def dist(Q):
    p=np.zeros(7)
    for q in Q:v=E.conj().T@(np.kron(D(q),I)@om);p+=np.bincount(tot,abs(v)**2,7)
    return p/len(Q)
pf=dist(V);pc=np.array([(2*k+1)/49 for k in range(7)]);print('6. together they turn with 0..6: 120 turnings',np.round(pf,4),' all turnings',np.round(pc,4));tv=abs(pf-pc).sum()/2;KL=(pf*np.log(np.where(pf>0,pf/pc,1))).sum();print('   difference %.3f; sure to 1 in 1000 after about %d rounds; nothing at all is measured against axes from outside'%(tv,math.ceil(math.log(1000)/KL)))
for s in(1,2,2.5):
    n=int(2*s+1);print('   with %d records nothing can be told: '%(2*s),end='');J_=Jm(s);J,n0=J_,n;I=np.eye(n);T=[np.kron(a,I)+np.kron(I,a) for a in J];w,E=np.linalg.eigh(sum(a@a for a in T));tot=np.round((-1+np.sqrt(1+4*abs(w)))/2).astype(int);om=E[:,tot==0][:,0];p=dist(V);print('largest difference %.0e'%abs(p[:n]-np.array([(2*k+1)/n**2 for k in range(n)])).max())
ang=sorted({round(2*np.degrees(np.arccos(min(1,abs(q[0])))),3) for q in V});print('   turnings in the 120, in degrees:',ang,'; measured for a gyroscope that is carried around the earth for a year: %.5f'%(6.6018/3600))
