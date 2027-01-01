"""Can anything happen after the overload?   python arrow.py
A small closed world: one thing with 4 kinds at each of 3 places' worth of room (each place a yes-or-no question), any law. How much do the parts come to know of each other?"""
import json
import numpy as np
from scipy.linalg import expm
r=np.random.default_rng(3);K,R=4,2;dims=[K,R]*3;D=int(np.prod(dims))
def law():a=r.normal(size=(D,D))+1j*r.normal(size=(D,D));a=(a+a.conj().T)/2;return a/np.linalg.norm(a,2)*3
def part(rho,keep):
    t=rho.reshape(dims*2);n=len(dims);k=list(range(n))
    for j in sorted(set(k)-set(keep),reverse=True):t=np.trace(t,axis1=j,axis2=j+t.ndim//2)
    d=int(np.prod([dims[j] for j in keep]));return t.reshape(d,d)
def S(p):w=np.linalg.eigvalsh(p);w=w[w>1e-12];return float(-(w*np.log2(w)).sum())
def know(rho):A,B,C=(0,1),(2,3),(4,5);return (S(part(rho,A))+S(part(rho,B+C))-S(rho)+S(part(rho,B))+S(part(rho,A+C))-S(rho)+S(part(rho,C))+S(part(rho,A+B))-S(rho))/3
mix=np.eye(K)/K;half=np.eye(R)/R;empty=np.diag([1.,0]);kron=lambda L:np.linalg.multi_dot([np.eye(1)]) if not L else (L[0] if len(L)==1 else np.kron(L[0],kron(L[1:])))
begin={'everything is an overload, kinds and room':kron([mix,half]*3),'the kinds are an overload, the room is empty':kron([mix,empty]*3)};out={}
for nm,q in begin.items():
    H=[law() for _ in range(6)];T=(-2,-1,-.5,0,.5,1,2);v=[np.mean([know(expm(-1j*h*t)@q@expm(1j*h*t)) for h in H]) for t in T];out[nm]=v
    g=law();p,V=np.linalg.eigh(q);G=V.conj().T@g@V;P,Q=np.meshgrid(p,p);F=float((2*(P-Q)**2/(P+Q+1e-300)*abs(G)**2).sum())
    a=r.normal(size=(K,K));a=a+a.T;tw=sum(np.kron(np.kron(np.eye(int(np.prod(dims[:j]))),a),np.eye(int(np.prod(dims[j+1:])))) for j in(0,2,4));G=V.conj().T@tw@V;F2=float((2*(P-Q)**2/(P+Q+1e-300)*abs(G)**2).sum())
    print('%-46s what the parts know of each other, in bits, at times %s: %s | can one tell that a law has acted: %.3f, that a force has only turned the kinds: %.1e'%(nm,T,np.round(v,3).tolist(),F,F2))
json.dump(out,open('arrow.json','w'),indent=1)
