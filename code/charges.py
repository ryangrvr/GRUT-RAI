"""A change acts on a state and gives another state:  after = change . before.   python charges.py
Small transports: S for changes, T for states before, T1 for states after, with T1(a x) = S(a) x + a T(x) for all octonions a, x.
Nothing about charges is put in. u = e1 is the common sign: multiplication by u from the left."""
import json,itertools
import numpy as np
from signed_tables import A8 as M
n=8;out={}
I=[(i,j) for i in range(n) for j in range(i)];K=len(I)
def skew(p):m=np.zeros((n,n));[m.__setitem__((i,j),v) or m.__setitem__((j,i),-v) for (i,j),v in zip(I,p)];return m
B=np.array([skew(e) for e in np.eye(K)])
L=np.einsum('jik->ikj' if False else 'ijk->ikj',M)             # L[a][k,j]: e_a e_j = sum_k L[a][k,j] e_k
def null(R):u,s,v=np.linalg.svd(R,full_matrices=True);r=(s>1e-9).sum();return v[r:]
# unknown (S,T,T1), 28 numbers each
def portable():
    R=np.zeros((n**3,3*K));q=0
    s=-np.einsum('zca,cjk->zajk',B,M)                            # - S(e_a) e_j
    t=-np.einsum('zcj,ack->zajk',B,M)                            # - e_a T(e_j)
    o=np.einsum('zkc,ajc->zajk',B,M)                             # + T1(e_a e_j)
    return np.concatenate([s.reshape(K,-1),t.reshape(K,-1),o.reshape(K,-1)]).T
J=L[1]
def commute(slot):R=np.array([(b@J-J@b).ravel() for b in B]).T;Z=np.zeros((R.shape[0],3*K));Z[:,slot*K:(slot+1)*K]=R;return Z
def same(a,b):Z=np.zeros((K,3*K));Z[:,a*K:(a+1)*K]=np.eye(K);Z[:,b*K:(b+1)*K]=-np.eye(K);return Z
def unchanged(slot,e):R=np.array([b[:,e] for b in B]).T;Z=np.zeros((n,3*K));Z[:,slot*K:(slot+1)*K]=R;return Z
P=portable();size=lambda *c:len(null(np.concatenate((P,)+c)))
print('how many independent small transports are left:')
for nm,c in(('only: after = change . before is portable',()),('before and after carried alike',(same(1,2),)),('  and the same sign for states and changes (the review)',(same(1,2),commute(0),commute(1),unchanged(0,1))),('one rule for all three (changes of changes too)',(same(0,1),same(1,2),unchanged(0,1))),('before and after may differ, one sign for all three',(commute(0),commute(1),commute(2))),('  and one state that always comes back unchanged',(commute(0),commute(1),commute(2),unchanged(2,0)))):out[nm.strip()]=size(*c);print('   %3d  %s'%(size(*c),nm))
G=null(np.concatenate((P,commute(0),commute(1),commute(2))));g=[[skew(v[k*K:(k+1)*K]) for k in range(3)] for v in G]
plane=max(abs(m[2:,:2]).max() for t in g for m in t);print('the plane of the sign and the six others never mix, in any slot: %.0e'%plane)
br=np.array([[np.concatenate([[(a[k]@b[k]-b[k]@a[k])[i,j] for i,j in I] for k in range(3)]) for b in g] for a in g]);ad=np.einsum('abz,cz->cab',br,G)
ce=null(ad.transpose(0,2,1).reshape(-1,len(G)));print('of these, charges (they commute with everything):',len(ce),'; colour:',len(G)-len(ce))
def weights(v):                                                # eigenvalues of J^-1 X on the plane and on the three others, per slot
    t=[sum(c*x[k] for c,x in zip(v,g)) for k in range(3)];r=[]
    for m in t:q=-J@m;assert np.allclose(q[:2,:2],q[0,0]*np.eye(2)) and np.allclose(q[2:,2:],q[2,2]*np.eye(6));r+=[q[0,0],q[2,2]]
    return np.array(r)
W=np.array([weights(v) for v in ce]);nm=['change, single','change, triple','before, single','before, triple','after, single','after, triple']
def solve(c):A=np.array([W[:,nm.index(k)] for k in c]);return np.linalg.solve(A,np.array(list(c.values())))@W
from fractions import Fraction as F
show=lambda w:'  '.join('%s %s'%(k,F(float(x)).limit_denominator(60)) for k,x in zip(nm,w))
a=solve({'before, single':-.5,'after, single':.5});b=solve({'before, single':-1.,'after, single':-1.})
print('first charge :',show(a));print('second charge:',show(b))
q=solve({'after, single':0.,'before, single':-1.});print('the one that leaves a state unchanged:',show(q));out['charges']={k:str(F(float(x)).limit_denominator(60)) for k,x in zip(nm,q)}
print('= first + second/2:',np.allclose(q,a+b/2),'; sum over all states, three for each triple: %.0e (for the first %.0e, for the second %.0e)'%tuple(abs(x[2]+3*x[3]+x[4]+3*x[5]) for x in(q,a,b)))
json.dump(out,open('charges.json','w'),indent=1)
