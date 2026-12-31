"""Why sixteen? The same with 8, 16, 32 and 64 parts.   python further.py [parts]"""
import io,contextlib,sys
from collections import Counter
import numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    import charges as c
    from islands import table
n=int(sys.argv[1]);S=table(n);r=np.random.default_rng(1);k=np.arange(n)
def Lm(i):m=np.zeros((n,n));m[i^k,k]=S[i];return m
X=[];
def big(l):return np.block([[np.zeros((n,n)),-l.T],[l,np.zeros((n,n))]])
L=[Lm(i) for i in range(n)];ok=[i for i in range(8,n) if all(abs(L[a].T@L[i]+L[i].T@L[a]).max()<1e-9 for a in range(8))]
def span(S_):A=np.array([m.ravel() for m in S_]);w,U=np.linalg.eigh(A@A.T);q=w>1e-9*w[-1];return [v.reshape(S_[0].shape) for v in (U[:,q]/np.sqrt(w[q])).T@A]
def close(S_):
    S_=span(S_)
    while True:
        T=S_+[a@b-b@a for i,a in enumerate(S_) for b in S_[:i]];T=span(T) if len(T)<900 else span(S_+[sum(q*m for q,m in zip(r.normal(size=len(T)-len(S_)),T[len(S_):])) for _ in range(250)])
        if len(T)==len(S_):return T
        S_=T
def null(R):w,v=np.linalg.eigh(R.T@R);return v[:,w<1e-8*max(1,w[-1])].T
comb=lambda G,R:[sum(p*m for p,m in zip(v,G)) for v in null(R)];keep=lambda G,e:comb(G,np.array([m@e for m in G]).T)
best=[]
for i in ok:
    if all(abs(L[a].T@L[i]+L[i].T@L[a]).max()<1e-9 for a in best):best.append(i)
ch=list(range(8))+best;X={i:big(L[i]) for i in ch};print('%d parts, %d states: outer changes that never give nothing with the inner ones: %s; that go together: %s; changes in all %d'%(n,2*n,ok,best,len(ch)))
# the ten, written with inner changes two by two, so that they can be carried to any size
A8m=[np.block([[np.zeros((8,8)),-table(8)[0][0]*0+0*np.eye(8)],[np.zeros((8,8)),np.zeros((8,8))]])];s8=table(8);k8=np.arange(8)
def l8(i):m=np.zeros((8,8));m[i^k8,k8]=s8[i];return m
Y=[np.block([[np.zeros((8,8)),-l8(i).T],[l8(i),np.zeros((8,8))]]) for i in range(8)];pr=[(a,b) for a in range(8) for b in range(a)];B=np.array([(Y[a]@Y[b]).ravel() for a,b in pr]).T
def lift(t):m=np.block([[t[1],np.zeros((8,8))],[np.zeros((8,8)),t[2]]]);s,_,_,_=np.linalg.lstsq(B,m.ravel(),rcond=None);assert abs(B@s-m.ravel()).max()<1e-9;return sum(p*X[a]@X[b] for p,(a,b) in zip(s,pr))
ten=[lift(t) for t in c.g];Qe=lift([sum(p*t[j] for p,t in zip(np.linalg.lstsq(c.W.T,c.q,rcond=None)[0]@c.ce,c.g)) for j in range(3)])
J=np.linalg.multi_dot([X[i] for i in range(2,8)]);sg=[0,1]+best;G=close(ten+[X[i] for i in sg]);col=close([a@b-b@a for a in ten for b in ten]);print('   carriers that keep the sign: %d'%len(G))
neu=null(np.vstack([Qe]+col));C2=-sum(m@m for m in col)
# the unchanged state: look for the one that leaves most
gs=[m for m in comb(G,np.array([np.concatenate([(m@q-q@m).ravel() for q in col]) for m in G]).T)];cnt=Counter();bst=(0,None)
def tryit(e):
    global bst
    e=e/np.linalg.norm(e);N=len(keep(G,e));cnt[N]+=1
    if N>bst[0]:bst=(N,e)
for _ in range(60):tryit(r.normal(size=len(neu))@neu)
prods=[np.linalg.multi_dot([X[i] for i in z]) for z in ([a,b,d] for i_,a in enumerate(sg) for j_,b in enumerate(sg[i_+1:]) for d in sg[i_+j_+2:])]
prods=[p if (p@p)[0,0]>0 else J@p for p in prods]
for p in prods:
    for s in(1,-1):
        for v in neu:
            e=(np.eye(2*n)+s*p)@v
            if np.linalg.norm(e)>1e-6:tryit(e)
if len(sg)>3:                                                   # larger sizes: look also at states that lie in several halves at once
    al=prods+([np.linalg.multi_dot([X[i] for i in sg])] if len(sg)%2 else []);al=[p if (p@p)[0,0]>0 else J@p for p in al]
    for _ in range(120):
        e=r.normal(size=len(neu))@neu
        for q in r.choice(len(al),3):
            f=e+r.choice([1,-1])*al[q]@e
            if np.linalg.norm(f)>1e-6:e=f/np.linalg.norm(f)
        tryit(e)
print('   an unchanged state leaves:',dict(cnt));N=keep(G,bst[1]);sub=close([a@b-b@a for a in N for b in N]);weak=comb(sub,np.array([np.concatenate([(m@q-q@m).ravel() for q in col]) for m in sub]).T);print('   the most: %d = color %d + %d others among themselves + %d single'%(len(N),len(col),len(weak),len(N)-len(sub)))
if weak:
    w2=-sum(m@m for m in weak);M=w2*1.7+C2*3.1+(-J@Qe)*.77;ev,U=np.linalg.eigh((M+M.T)/2);T=Counter()
    for q in U.T:T[('moves' if q@w2@q>1e-6 else 'stays','triple' if q@C2@q>1e-6 else 'single',round(float(q@(-J@Qe)@q),2)+0.)]+=1
    print('   matter:',{a:b//2 for a,b in sorted(T.items())})
# what commutes with every change?  (each X is a turn with X X = -1, so one can average over them one after the other)
def mean(m):
    for x in X.values():m=(m-x@m@x)/2
    return m
A=np.array([mean(r.normal(size=(2*n,2*n))).ravel() for _ in range(12)]);d=int(np.linalg.matrix_rank(A,tol=1e-6));print('   what commutes with every change: %d numbers -> %s'%(d,{1:'no i at all',2:'exactly one i',4:'endlessly many i, none preferred'}.get(d,'endlessly many i')))
if d==2:
    m=mean(r.normal(size=(2*n,2*n)));m-=np.trace(m)/(2*n)*np.eye(2*n);m/=np.sqrt(-(m@m)[0,0]);q=-m@J;P=None
    if weak:
        ev,U=np.linalg.eigh(w2);mv=U[:,ev>1e-6];st=U[:,ev<1e-6];a,b=mv.T@q@mv,st.T@q@st;print('   this one i against our sign: on the half that moves %+.0f, on the half that stays %+.0f (the same number everywhere there: %s)'%(a[0,0],b[0,0],np.allclose(a,a[0,0]*np.eye(len(a))) and np.allclose(b,b[0,0]*np.eye(len(b)))))
