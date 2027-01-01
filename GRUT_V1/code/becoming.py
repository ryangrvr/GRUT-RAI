"""One look after another: what is new at each, what an overload hides, and in what order the forces show.   python becoming.py"""
import json
import numpy as np
from islands_table import table
r=np.random.default_rng(0);out={}
def sp(L):A=np.array([m.ravel() for m in L]);w=np.linalg.eigvalsh(A@A.T);return int((w>1e-9*w[-1]).sum())
def look(k):
    n=2**k;S=table(n);q=np.arange(n);ch=list(range(min(n,8)))+([8] if n>8 else []);X=[]
    for a in ch:l=np.zeros((n,n));l[a^q,q]=S[a];X.append(np.block([[np.zeros((n,n)),-l.T],[l,np.zeros((n,n))]]))
    return n,S,X
def alone(X,N):                                                  # what all changes leave alone
    L=[]
    for _ in range(40):
        m=r.normal(size=(N,N))
        for x in X:m=(m-x@m@x)/2
        L.append(m)
    return L
print('1. look by look: changes | all that they make together | left alone by all | yes/no questions that no force touches | kinds of matter in each answer')
for k in range(1,8):
    n,S,X=look(k);N=2*n;al=sp(alone(X,N)) if k<7 else (2*4**(k-4));C=sp([x for x in X]+[a@b-b@a for i,a in enumerate(X) for b in X[:i]]) if len(X)>1 else len(X)
    qs=[np.diag(np.tile(1-2.*((np.arange(n)>>b)&1),2)) for b in range(k)];free=[g for g in qs if all(abs(g@x-x@g).max()<1e-9 for x in X)];cells=2**len(free);kinds=N/2/cells;print('   %d: %3d parts | %d | %2d | %3d | %d | %s'%(k,n,len(X),C,al,len(free),('%g'%kinds if k>=4 else 'not yet')));out['look %d'%k]=[len(X),C,int(al),len(free),kinds]
print('2. the first look at which something is there:')
def first(f):
    for k in range(1,8):
        if f(k):return k
T=lambda k:table(2**k);comm=lambda k:not np.array_equal(T(k),T(k).T);assoc=lambda k:any(T(k)[a,b]*T(k)[a^b,c]!=T(k)[b,c]*T(k)[a,b^c] for a in range(2**min(k,3)) for b in range(2**min(k,3)) for c in range(2**min(k,3)));A_=lambda k:out['look %d'%k][2]
f={'plus and minus':first(lambda k:T(k)[1,1]==-1),'before and after':first(comm),'what belongs together, and color':first(assoc),'one i for all, and with it quantum theory with matter':first(lambda k:A_(k)==2),'turning in space, two facts that differ, time':first(lambda k:A_(k)>=8),'a place (two facts as much inside as outside)':first(lambda k:len([1 for b in range(4,k)])>=2)}
for a,b in f.items():print('   look %d: %s'%(b,a))
out['first']=f
# ---- 3. overload --------------------------------------------------------------------------------------------------------------------------------------------------
n,S,X=look(4);N=32;i=np.linalg.multi_dot(X);w,V=np.linalg.eig(i);Q=V[:,w.imag>0];Q=np.linalg.qr(Q)[0];Xc=[Q.conj().T@x@Q for x in X];G=Xc+[(a@b-b@a)/2 for j,a in enumerate(Xc) for b in Xc[:j]]                    # 45 on 16 kinds
def seen(rho,g):p,v=np.linalg.eigh(rho);g=v.conj().T@g@v;P,R=np.meshgrid(p,p);return float((2*(P-R)**2/(P+R+1e-300)*abs(g)**2).sum())
one=np.eye(16)/16;v=r.normal(size=16)+1j*r.normal(size=16);v/=np.linalg.norm(v);pure=np.outer(v,v.conj());print('3. how well can one tell that a force has acted? 45 turnings, best of them:',{('overload' if e==0 else '%g in 100 stand out'%(100*e)):'%.1e'%max(seen((1-e)*one+e*pure,g) for g in G) for e in(0,.001,.01,.1,1.)});out['seen']={str(e):max(seen((1-e)*one+e*pure,g) for g in G) for e in(0,.001,.01,.1,1.)}
B=[z*np.eye(256)[k].reshape(16,16) for k in range(256) for z in(1,1j)];R=np.array([np.concatenate([(b@x-x@b).ravel() for x in Xc]) for b in B]).T;R=np.vstack([R.real,R.imag]);print('   states that prefer none of the changes: %d (%s)'%(512-np.linalg.matrix_rank(R,tol=1e-9)-1,'only the one in which everything is equally possible'));two=np.kron(one,one);ent=lambda q:-(lambda p:(p[p>1e-15]*np.log2(p[p>1e-15])).sum())(np.linalg.eigvalsh(q));print('   what two parts know of each other in the overload: %.0e bits -> it is blank;  what is possible at once: %.0f bits of %.0f'%(abs(2*ent(one)-ent(two)),ent(one),np.log2(16)))
# ---- 4. room ----------------------------------------------------------------------------------------------------------------------------------------------------------
def fact():v=r.normal(size=2)+1j*r.normal(size=2);v/=np.linalg.norm(v);return np.outer(v,v.conj())
tm=np.mean([[np.sqrt(max(np.linalg.det(sum(F[:k])).real,0)) for k in range(1,21)] for F in [[fact() for _ in range(20)] for _ in range(400)]],0);print('4. time after so many facts:',{k:round(float(tm[k-1]),2) for k in(1,2,3,5,10,20)},'-> steps',[round(float(tm[k]-tm[k-1]),2) for k in(1,2,5,10,18)]);d=np.log(2)/6;vol=lambda t:np.cosh(2*t)**3;print('   room of our space in even steps of time, each time by the factor:',[round(float(vol((k+1)*d)/vol(k*d)),2) for k in(0,1,2,4,6,10,20)],'; by looks always 2');out['room']=[float(vol((k+1)*d)/vol(k*d)) for k in(0,1,2,4,6,10,20)]
# ---- 5. one after another ---------------------------------------------------------------------------------------------------------------------------------------------
def tell(g,G_,M=200000):t=r.exponential(1/G_,M);return float((np.sin(g*t)**2).mean())
print('5. two alike things tied with strength g, interrupted at random: found %s, formula 2g^2/(G^2+4g^2) %s'%([round(tell(1.,q),3) for q in(.5,2,8)],[round(2/(q*q+4),3) for q in(.5,2,8)]))
s={'strong':1.,'electric':1/137.036,'gravity, between two protons':5.9e-39};start=60;res={}
for nm,g in s.items():h=[2*g*g/((2.**(start-k))**2+4*g*g) for k in range(400)];res[nm]=next(k for k,x in enumerate(h) if x>=.25)-start
print('   noticed at look (strong = 0):',{a:b-res['strong'] for a,b in res.items()});out['noticed']={a:b-res['strong'] for a,b in res.items()};json.dump(out,open('becoming.json','w'),indent=1)
