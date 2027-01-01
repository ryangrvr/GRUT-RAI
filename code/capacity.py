"""Unused capacity: is it needed, is it enough, what does recognizing take, where does it come from, can an overload go on, does it fix the first energy?   python capacity.py"""
import json
import numpy as np
from check_textbook_numbers import mul,conj
r=np.random.default_rng(5);out={}
def U(D):q,t=np.linalg.qr(r.normal(size=(D,D))+1j*r.normal(size=(D,D)));return q*(np.diag(t)/abs(np.diag(t)))
def H(p):p=np.asarray(p).real;p=p[p>1e-13];return float(-(p*np.log2(p)).sum())
def S(m):return H(np.linalg.eigvalsh(m))
def part(m,dims,k):
    n=len(dims);a=int(np.prod(dims[:k]));b=dims[k];c=int(np.prod(dims[k+1:]));return np.einsum('aibaic->bc',m.reshape(a,b,c,a,b,c).transpose(0,2,1,3,5,4)) if 0 else np.einsum('abcadc->bd',m.reshape(a,b,c,a,b,c))
def know(m,dims):return sum(S(part(m,dims,k)) for k in range(len(dims)))-S(m)
kr=lambda L:L[0] if len(L)==1 else np.kron(L[0],kr(L[1:]))
# 1 -------------------------------------------------------------------------------------------------------------------------------------------------
worst=-9;best=0
for _ in range(1500):
    dims=[int(r.integers(2,5)) for _ in range(int(r.integers(2,4)))];P=[r.dirichlet(np.ones(d)*r.choice([.1,.5,3])) for d in dims];q=kr([np.diag(p) for p in P]);C=np.log2(np.prod(dims))-S(q);u=U(len(q));I=know(u@q@u.conj().T,dims);worst=max(worst,I-C);best=max(best,I/C if C>.05 else 0)
print('1. needed? 1500 worlds with laws at random: most that relations exceed the unused capacity: %.3f bits (never above 0); most that was used: %.0f in 100'%(worst,100*best));out['bound']=worst
# 2 -------------------------------------------------------------------------------------------------------------------------------------------------
def ghz(n):                                                      # a complete set of states in which each single part is wholly undecided
    D=2**n;B=[]
    for a in range(D//2):
        for s in(1,-1):v=np.zeros(D);v[a]=1;v[D-1-a]=s;B.append(v/2**.5)
    return np.array(B).T
for n in(2,3,5):
    e=0
    for _ in range(50):l=r.dirichlet(np.ones(2**n)*r.choice([.05,.5,5]));B=ghz(n);e=max(e,abs(know(B@np.diag(l)@B.T,[2]*n)-(n-H(l))))
    print('2. enough? %d parts, 50 amounts at random: relations made = unused capacity, off by at most %.0e bits'%(n,e))
h=lambda p:H([p,1-p]);X=np.array([[0,1.],[1,0]]);XX=np.kron(X,X)
for p in(0,.1,.25,.5):q=np.kron(np.diag([1-p,p]),np.diag([1-p,p]));u=np.cos(np.pi/4)*np.eye(4)-1j*np.sin(np.pi/4)*XX;print('   the reviewer\'s world, room filled to %2.0f in 100: unused %.5f bits, relations later %.5f'%(100*p,2-S(q),know(u@q@u.conj().T,[2,2])))
# 3 -------------------------------------------------------------------------------------------------------------------------------------------------
print('3. recognizing: one yes or no written into a register of 2 or 4 states. How often is the answer right when asked again?')
for nm,s in(('2 states, unused',[1,0]),('2 states, filled to 25 in 100',[.75,.25]),('2 states, undecided',[.5,.5]),('4 states, half of it unused, the rest undecided',[.5,.5,0,0]),('4 states, a little in each',[.7,.1,.1,.1])):
    s=np.sort(s)[::-1];R=len(s);ok=float(s[:R//2].sum());print('   %-50s unused %.2f bits: right %.0f in 100'%(nm,np.log2(R)-H(s),100*ok))     # best law: the answer moves the filled states into the other half
# 4 -------------------------------------------------------------------------------------------------------------------------------------------------
for n in(1,2,4,8,16,32):
    e=0
    for _ in range(50):a,b=r.normal(size=(2,n));z=np.zeros(n);e=max(e,abs(mul(np.r_[a,z],np.r_[b,z])-np.r_[np.atleast_1d(mul(a,b)),z]).max(),abs(conj(np.r_[a,z])-np.r_[conj(a) if n>1 else a,z]).max())
    q=np.eye(n)/n;C0=np.log2(n)-S(q);V=np.r_[np.eye(n),np.zeros((n,n))];q2=V@q@V.T;print('4. look from %2d to %2d parts: all products and mirror images stay (%.0e); a complete overload before (unused %.0f) has unused %.0f bit after'%(n,2*n,e,C0,np.log2(2*n)-S(q2)))
# 5 -------------------------------------------------------------------------------------------------------------------------------------------------
K,N=16,4;v=np.zeros(K**N,complex);v[0]=1
def gate(v,i,j,u):
    t=np.moveaxis(v.reshape([K]*N),(i,j),(0,1));s=t.shape;return np.moveaxis((u@t.reshape(K*K,-1)).reshape(s),(0,1),(i,j)).ravel()
G=np.zeros((K,K),complex);G=r.normal(size=(K,K))+1j*r.normal(size=(K,K));G=G+G.conj().T;G-=np.trace(G)/K*np.eye(K);G/=np.linalg.norm(G,2)
def see(v):
    t=v.reshape(K,-1);q=t@t.conj().T;p,w=np.linalg.eigh(q);g=w.conj().T@G@w;P,Q=np.meshgrid(p,p);F1=float((2*(P-Q)**2/(P+Q+1e-300)*abs(g)**2).sum());x=v.reshape([K]*N);y=sum(np.moveaxis(np.tensordot(G,x,(1,k)),0,k) for k in range(N)).ravel();Fw=4*float((abs(y)**2).sum()-abs(np.vdot(v,y))**2);return S(q)/np.log2(K),F1,Fw
row=[see(v)]
for step in range(6):
    for i in range(N):
        for j in range(i):v=gate(v,i,j,U(K*K))
    row.append(see(v))
print('5. a whole that is one single state, 4 things of 16 kinds each. After 0,1,2,6 rounds: how undecided one thing is by itself %s | can one tell at one thing that a force has acted %s | in the whole %s'%(tuple([round(row[k][q],4) for k in(0,1,2,6)] for q in range(3))));w=gate(v,0,1,U(K*K));print('   and the whole goes on: after one more step it is the same to %.0f in 100'%(100*abs(np.vdot(v,w))**2));out['inside']=row
# 6 -------------------------------------------------------------------------------------------------------------------------------------------------
N_=lambda f:3.044+4/7*106.75*(10.75/106.75)**(4/3)*f/(16-f);rows=[('all that comes with places begins unused: matter alone',1.),('the same, with the Higgs relation filled',84/88),('one warmth for all',84/112),('half in matter',.5),('1 in 16 in matter',1/16),('1 in 256 in matter',1/256)]
print('6. all kinds of matter equally there, new room unused, world goes on. Still free is how much of the energy was in matter:')
for nm,f in rows:n=N_(f);print('   %-58s %.3f | off by %.1f sigma from 2.990+-0.070, %.1f from ours with helium 2.981+-0.085, %.1f with heavy hydrogen 3.002+-0.083'%(nm,n,(n-2.99)/.07,(n-2.981)/.085,(n-3.002)/.083))
out['numbers']={a:N_(f) for a,f in rows};lim=lambda s:2.99+.07*s;print('   largest share of matter within 3 sigma: %.2f, within 2 sigma: %.2f'%tuple(16*x/(1+x) for x in[(lim(s)-3.044)/(4/7*106.75*(10.75/106.75)**(4/3)) for s in(3,2)]));json.dump(out,open('capacity.json','w'),indent=1)
