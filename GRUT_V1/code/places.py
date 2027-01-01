"""Places from the sixth look.   python places.py"""
import json
import numpy as np
from scipy.linalg import expm
from islands_table import table
r=np.random.default_rng(0);out={};n=64;S=table(n);k=np.arange(n);X={}
for a in list(range(9))+[16,32]:l=np.zeros((n,n));l[a^k,k]=S[a];X[a]=np.block([[np.zeros((n,n)),-l.T],[l,np.zeros((n,n))]])
N=2*n;E=np.eye(N);nine=range(9);com=lambda a,b:abs(a@b-b@a).max()<1e-8;ant=lambda a,b:abs(a@b+b@a).max()<1e-8
def span(L):A=np.array([m.ravel() for m in L]);w,U=np.linalg.eigh(A@A.T);q=w>1e-9*w[-1];return [v.reshape(N,N) for v in (U[:,q]/np.sqrt(w[q])).T@A]
def mean(m):
    for c in nine:m=(m-X[c]@m@X[c])/2
    return m
A=span([mean(r.normal(size=(N,N))) for _ in range(40)]);i=np.linalg.multi_dot([X[c] for c in nine]);eta=np.diag(np.tile(1-2.*((k>>5)&1),2))
print('1. the sixth look: left alone by the nine changes %d numbers. "inside or outside" of this look: is among them %s, goes with the i %s, plus on %d and minus on %d of four'%(len(A),all(com(eta,X[c]) for c in nine),com(eta,i),(np.diag(eta)>0).sum()//32,(np.diag(eta)<0).sum()//32))
def sub(cond):                                                   # those a in A with cond(a)=0
    R=np.array([np.concatenate([np.asarray(c).ravel() for c in cond(a)]) for a in A]).T;w,v=np.linalg.eigh(R.T@R);return [sum(x*a for x,a in zip(q,A)) for q in v[:,w<1e-8*max(1,w[-1])].T]
def kind(L):                                                       # commutator part, and how many are true turnings / changes of speed
    T=span([m for m in (a@b-b@a for a in L for b in L) if abs(m).max()>1e-9]);sk=[m-m.T for m in T if abs(m-m.T).max()>1e-9];sy=[m+m.T for m in T if abs(m+m.T).max()>1e-9];return len(T),len(span(sk)) if sk else 0,len(span(sy)) if sy else 0
G=sub(lambda a:[a.T@eta+eta@a]);t=kind(G);print('   what leaves this difference alone: %d, of them %d that turn (%d) or change speed (%d) -> places need 15 = 7 + 8'%(len(G),*t));out['group']=[len(G),*t]
for c,nm in((16,'the tenth change'),(32,'the eleventh change')):
    L=sub(lambda a:[a.T@eta+eta@a,a@X[c]-X[c]@a]);t=kind(L);print('5. with %-20s in addition: %d left; turns %d, speeds %d'%(nm,t[0],t[1],t[2]),'->',{(10,6,4):'space and time that GROWS, closed, with one size (de Sitter)',(10,4,6):'space and time of the opposite curvature (anti de Sitter)'}.get(t,'neither'));out[nm]=list(t)
L=sub(lambda a:[a.T@eta+eta@a,a@X[16]-X[16]@a,a@X[32]-X[32]@a]);print('   with both: %d'%len(L));print('   all nine changes, and so all carriers, leave all this alone:',all(com(a,X[c]) for a in G for c in nine));out['both']=len(L)
# ---- places: pairs of facts that are as much inside as outside -------------------------------------------------------------------------------------------------------
h=np.diag([1,1,-1,-1.]);cr=lambda *s:r.normal(size=s)+1j*r.normal(size=s);I2=np.eye(2);pau=[I2,np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1.,-1])]
herm=lambda x:sum(a*p for a,p in zip(x,pau));cay=lambda H:(I2+1j*H)@np.linalg.inv(I2-1j*H);iv=lambda x:x[0]**2-(x[1:]**2).sum()
P=lambda U:np.vstack([I2,U]);U=cay(herm(r.normal(size=4)));print('2. a pair of facts that is as much inside as outside is a turning of the outside against the inside: %.0e; it has %d numbers'%(abs(P(U).conj().T@h@P(U)).max(),4))
four=lambda U,V:np.linalg.det(np.hstack([P(U),P(V)]));e=0
for _ in range(300):x,y=r.normal(size=(2,4));f=four(cay(herm(x)),cay(herm(y)));g=-4*iv(x-y)/np.linalg.det(I2-1j*herm(x))/np.linalg.det(I2-1j*herm(y));e=max(e,abs(f-g))
print('   four facts of two places = -4 (t^2-x^2-y^2-z^2) between them, times a factor for each place: %.0e'%e)
g0=[];Z=cr(4,4);Z=Z-h@Z.conj().T@h;g_=expm(.3*(Z-np.trace(Z)/4*np.eye(4)))
def move(U):Q=g_@P(U);return Q[2:]@np.linalg.inv(Q[:2])
xs=[r.normal(size=4) for _ in range(9)];Us=[cay(herm(x)) for x in xs];cx=lambda W,a,b,c,d:four(W[a],W[b])*four(W[c],W[d])/four(W[a],W[c])/four(W[b],W[d]);Vs=[move(U) for U in Us];print('   for every observer the same (four places against each other): %.0e; a place stays a place: %.0e'%(max(abs(cx(Us,a,b,c,d)-cx(Vs,a,b,c,d)) for a,b,c,d in((0,1,2,3),(2,5,7,8),(1,4,6,3))),max(abs(P(V).conj().T@h@P(V)).max() for V in Vs)))
# ---- 3. the reviewer's tests: only the numbers between places are given, never the places -----------------------------------------------------------------------------------
def web(m,seed):
    q=np.random.default_rng(seed);W=[cay(herm(x)) for x in q.normal(size=(m,4))];f=np.array([[four(a,b) if a is not b else 0 for b in W] for a in W]);d=np.array([np.linalg.det(w) for w in W]);s=np.sqrt(d.astype(complex));return (f/np.outer(s,s)).real,abs((f/np.outer(s,s)).imag).max()
for m in(5,8,16,40):F,im=web(m,m);w=np.linalg.eigvalsh(F);print('3. %2d places: true numbers %s; directions: plus %d, minus %d, rest %d'%(m,im<1e-9,(w>1e-8).sum(),(w<-1e-8).sum(),(abs(w)<=1e-8).sum()))
F,_=web(9,77);hid=[(6,7),(6,8),(7,8)];K=F.copy();a=list(range(6));Bi=np.linalg.inv(K[np.ix_(a,a)]);pr=[K[p,a]@Bi@K[a,q] for p,q in hid];print('   three relations kept secret, foretold from the others: true %s, foretold %s'%(np.round([F[p,q] for p,q in hid],6).tolist(),np.round(pr,6).tolist()));out['hidden']=float(max(abs(F[p,q]-x) for (p,q),x in zip(hid,pr)))
T=F.copy();T[1,4]*=1.05;T[4,1]=T[1,4];w=np.linalg.eigvalsh(T);print('   one relation changed by 5 percent: noticed %s (numbers too many: %d)'%((abs(w)>1e-8).sum()>6,(abs(w)>1e-8).sum()-6))
json.dump(out,open('places.json','w'),indent=1)
