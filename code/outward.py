"""Time as what has been stated.   python outward.py
A difference has two sides. A single fact about it is a P with P x P = P (line 2). It is written with the numbers that every loop gives back
unchanged; in our structure these are the ones with two parts, 1 and the sign u (FORCES.md). Facts last, so they only add: X = sum of facts."""
import json
import numpy as np
r=np.random.default_rng(5);out={}
def fact():v=r.normal(size=2)+1j*r.normal(size=2);v/=np.linalg.norm(v);return np.outer(v,v.conj())
det=lambda X:np.linalg.det(X).real
tau=lambda X:np.sqrt(max(det(X),0));s=[np.eye(2),np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])];co=lambda X:np.array([np.trace(X@m).real/2 for m in s])
X=sum(fact() for _ in range(7));t,x=co(X)[0],co(X)[1:];print('a sum of facts has four numbers (t; x,y,z), and det = t^2-x^2-y^2-z^2:',np.isclose(det(X),t*t-x@x))
P,Q=fact(),fact();print('one fact alone: time %.0e.  the same twice: %.0e.  two facts: time^2 %.4f = how different they are, 1-overlap %.4f'%(tau(P),tau(P+P),det(P+Q),1-np.trace(P@Q).real))
F=[fact() for _ in range(40)];print('40 facts: time^2 %.4f = sum of all differences, two by two %.4f'%(det(sum(F)),sum(1-np.trace(a@b).real for i,a in enumerate(F) for b in F[:i])))
bad=0;eq=0
for _ in range(20000):
    k=r.integers(1,6);X=sum(fact()*r.random() for _ in range(k));N=fact()*r.random();bad+=det(X+N)<det(X)-1e-12
print('20000 times one more fact: time went back',bad,'times');out['back']=int(bad)
b=0
for _ in range(20000):
    X,Y=(sum(fact()*r.random() for _ in range(3)) for _ in range(2));b+=tau(X+Y)<tau(X)+tau(Y)-1e-12
print('straight on against with a bend: the straight one had less time',b,'times')
G=r.normal(size=(2,2))+1j*r.normal(size=(2,2));G/=np.sqrt(np.linalg.det(G)+0j);X=sum(F[:9]);Y=G@X@G.conj().T;print('two observers: time since the origin %.4f and %.4f; time on their own clocks for the same event %.3f and %.3f; both still inside: %s'%(tau(X),tau(Y),co(X)[0],co(Y)[0],bool(co(Y)[0]>np.linalg.norm(co(Y)[1:]))))
print('if a fact could be taken away again: back in time?',det(X-F[0])<det(X))
# ---- how many directions, for each of the four kinds of numbers --------------------------------------------------------
for n,k in((1,'one part'),(2,'two parts, 1 and the sign'),(4,'four parts'),(8,'eight parts')):print('facts written with %-26s: 1 of time and %d of space'%(k,n+1))
n=2;c=[]
for d in(1,2,4,8):                                            # count of independent sums of facts, by rank
    V=[]
    for _ in range(80):v=r.normal(size=(2,d));v/=np.linalg.norm(v);a,b_=v;conj=np.r_[b_[:1],-b_[1:]];from signed_tables import A8;D=A8[:d,:d,:d];V.append(np.r_[a@a,b_@b_,np.einsum('i,j,ijk',a,conj,D)])
    c.append(int(np.linalg.matrix_rank(np.array(V))))
print('counted:',c);out['directions']=c;json.dump(out,open('outward.json','w'),indent=1)
