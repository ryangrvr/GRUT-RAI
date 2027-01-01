"""Main review of the joined theory, steps 1 to 6, from the doubling rule alone and with no line of the builder's code.   python from_the_looks.py
Breaks if: not 15; not 10; the ten are those of a shrinking space (so(3,2)) and not of a growing one (so(4,1)); not 6 and 4; not one time and three directions; or the twelve inner carriers do not keep the tenth change."""
import os
for v_ in('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS'):os.environ.setdefault(v_,'2')
import numpy as np
rg=np.random.default_rng(11)
def conj(a):b=-a;b=b.copy();b[0]=a[0];return b
def mul(a,b):                                                                # (a,b)(c,d) = (ac - d* b, da + b c*), written out afresh
    n=len(a)
    if n==1:return a*b
    h=n//2;p,q,r,s=a[:h],a[h:],b[:h],b[h:];return np.concatenate([mul(p,r)-mul(conj(s),q),mul(s,p)+mul(q,conj(r))])
n=64;E=np.eye(n);L={a:np.array([mul(E[a],E[k]) for k in range(n)]).T for a in list(range(9))+[16]}
Z=np.zeros((n,n));X={a:np.block([[Z,-l.T],[l,Z]]) for a,l in L.items()};N=2*n;I=np.eye(N)                    # before -> after = change x before, and back
nine=[X[a] for a in range(9)];ten=X[16];anti=lambda a,b:abs(a@b+b@a).max()
print('nine changes: squares -1 and any two in either order opposite: %s'%(max(abs(x@x+I).max() for x in nine)<1e-12 and max(anti(nine[a],nine[b]) for a in range(9) for b in range(a))<1e-12))
i_=np.linalg.multi_dot(nine);print('one after the other they give an i: %s ; the tenth turns every one of the nine round: %s, and the i: %s ; tenth squared = %+d'%(abs(i_@i_+I).max()<1e-12 and max(abs(i_@x-x@i_).max() for x in nine)<1e-12,max(anti(ten,x) for x in nine)<1e-12,anti(ten,i_)<1e-12,round((ten@ten)[0,0])))
eta=np.diag(np.tile([1-2*((k>>5)&1) for k in range(n)],2).astype(float));print('inside minus outside goes along with all ten: %s'%(max(abs(eta@x-x@eta).max() for x in nine+[ten])<1e-12))
def com(m):
    for x in nine:m=(m-x@m@x)/2
    return m
def basis(L_,tol=1e-9):A=np.array([m.ravel() for m in L_]);u,s,v=np.linalg.svd(A@A.T);k=s>tol*s[0];return [(u[:,j]@A).reshape(N,N)/np.sqrt(s[j]) for j in np.where(k)[0]]
A=basis([com(rg.normal(size=(N,N))) for _ in range(40)]);print('\nwhat goes along with the nine: %d (four by four, with i: 32)'%len(A))
def sub(B,conds):R=np.array([np.concatenate([c(b).ravel() for c in conds]) for b in B]).T;w,v=np.linalg.eigh(R.T@R);return [sum(x*b for x,b in zip(q,B)) for q in v[:,w<1e-9*max(1,w[-1])].T]
G=sub(A,[lambda b:b.T@eta+eta@b,lambda b:np.array([np.trace(b@i_)])]);T=sub(G,[lambda b:b@ten-ten@b]);print('1. of these keep "inside minus outside", without the i itself: %d'%len(G));print('2. of these keep the tenth change as well: %d'%len(T))
kil=lambda B:np.linalg.eigvalsh(np.array([[np.trace(a@b) for b in B] for a in B]));k=kil(T);print('   turning kinds %d, running kinds %d: %s'%((k<-1e-9).sum(),(k>1e-9).sum(),'so(4,1), a space that grows' if (k<-1e-9).sum()==6 else 'so(3,2), a space that shrinks' if (k<-1e-9).sum()==4 else '?'))
# places: 4-wide complex halves on which eta vanishes, made afresh: V = span of (u + g u), from a random element of the 15 run on a first place
from scipy.linalg import expm
S0=sub(A,[lambda b:b@eta+eta@b,lambda b:b-b.T]);res=set();first=None
for s in range(12):
    m=sum(x*b for x,b in zip(rg.normal(size=len(S0)),S0));w,v=np.linalg.eigh(m);P=(I+v@np.diag(np.sign(w))@v.T)/2
    st=lambda B:sub(B,[lambda b:(I-P)@b@P]);a,b=len(st(G)),len(st(T));M=st(T);Gm=np.array([[np.trace(x@y) for y in M] for x in M])
    R=[t-sum(c*x for c,x in zip(np.linalg.solve(Gm,[np.trace(x@t) for x in M]),M)) for t in T];Q=basis(R,1e-8);e=np.linalg.eigvalsh(np.array([[np.trace(x@y) for y in Q] for x in Q]));res.add((len(G)-a,b,len(T)-b,(e<0).sum(),(e>0).sum(),(kil(M)<0).sum(),(kil(M)>0).sum()))
print('4. twelve places at random: (steps of the 15, of the ten leave the place, steps of the ten, steps of the one sign, of the other, turnings, speeds):',[tuple(int(x) for x in r) for r in res])
# 5-6: two steps there and back give a turning, and the sign decides: growing or shrinking space
e,U=np.linalg.eigh(np.array([[np.trace(x@y) for y in Q] for x in Q]));p=[sum(U[j,i]*Q[j] for j in range(4))/np.sqrt(abs(e[i])) for i in range(4)];odd=[i for i in range(4) if (e[i]>0)==((e>0).sum()==1)][0];sp_=[i for i in range(4) if i!=odd]
K=lambda a,b:a@b-b@a;rot=K(p[sp_[0]],p[sp_[1]]);boo=K(p[odd],p[sp_[0]]);print('5. two sideways steps there and back: %s ; a step in time and one sideways: %s'%('a turning' if np.trace(rot@rot)<0 else 'a speed','a speed' if np.trace(boo@boo)>0 else 'a turning'))
back=K(rot,p[sp_[0]]);c=np.vdot(back,p[sp_[1]])/np.vdot(p[sp_[1]],p[sp_[1]]);print('   the sign of the bend: [[P1,P2],P1] = %+.3f P2 -> %s'%(c,'like on a ball (growing space)' if c>0 else 'like on a saddle'))
inner=[nine[a]@nine[b] for a in range(9) for b in range(a)]+[i_@x for x in nine];print('inner changes: %d ; they keep the tenth change: %s ; they go along with all of the 15: %s'%(len(inner),max(abs(m@ten-ten@m).max() for m in inner)<1e-12,max(abs(m@g-g@m).max() for m in inner for g in G)<1e-9))
