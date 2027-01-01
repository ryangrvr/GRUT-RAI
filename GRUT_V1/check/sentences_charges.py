"""The three hits of sentences.py: do they also give the right charges?   python sentences_charges.py"""
import contextlib,io
from sentences import *
from collections import Counter
def finger(C):                                                                # how the sixteen states fall: (weak pair or single, size of y, how many)
    M=[sum(c*m for c,m in zip(v,so)) for v in C];P=np.linalg.pinv(np.array([real(m) for m in M]).T);n=len(M);ad=[np.array([P@real(a@b-b@a) for b in M]).T for a in M]
    y=null(np.array([a.ravel() for a in ad]).T)[0];Y=-1j*sum(c*m for c,m in zip(y,M))                         # the one that commutes with all
    # the weak part: split the algebra without y by its own commuting maps, and take the part of three
    K=np.array([[np.trace(a@b) for b in ad] for a in ad]);w,v=np.linalg.eigh(K);ss=v[:,abs(w)>1e-8];d=ss.shape[1];a2=[ss.T@a@ss for a in ad];A=np.vstack([np.kron(np.eye(d),a)-np.kron(a.T,np.eye(d)) for a in a2]);H=null(A,1e-7);assert len(H)==2
    T=sum(x*h for x,h in zip((.7,-1.3),H)).reshape(d,d).T;T=(T+T.T)/2;e,u=np.linalg.eigh(T);small=min((np.where(abs(e-x)<1e-6)[0] for x in e),key=len);assert len(small)==3,(len(small),e.round(3))
    B=ss@u[:,small];S=[sum(c*m for c,m in zip(B[:,k],M)) for k in range(3)];assert max(np.linalg.matrix_rank(np.array([real(x) for x in S+[S[0]@S[1]-S[1]@S[0]]]),tol=1e-7),3)==3;cas=-sum(s@s for s in S)
    ev,U=np.linalg.eigh(cas/np.linalg.norm(cas)+np.pi*Y/np.linalg.norm(Y));r=Counter()
    for k in range(16):q=U[:,k];r[(bool((q.conj()@cas@q).real>1e-6),round(float(abs((q.conj()@Y@q).real)),3))]+=1
    top=max(y for _,y in r) or 1;return sorted((('pair' if p else 'single'),round(y/top,3),c) for (p,y),c in r.items())
def first(m,obj):
    C=base(m);M=[sum(c*x for c,x in zip(v,so)) for v in C];N=[sum(c*x for c,x in zip(v,V10)) for v in C];best=None
    for i in range(10 if obj=='tie' else 16):
        v=np.eye(10 if obj=='tie' else 16)[i];A=np.array([x@v for x in N]).T if obj=='tie' else np.array([np.r_[(x@v).real,(x@v).imag] for x in M]).T;q=null(A)@C
        if best is None or len(q)>len(best):best=q
    return best
ref=finger(first(3,'state'));print('ours, sign from 3 pairs, a state unchanged: (weak pair or single, size of y against the largest, how many)');print('  ',ref)
for m,o in((2,'state'),(3,'tie')):q=finger(first(m,o));print('sign from %d pairs, a %s unchanged: %s'%(m,o,'the same charges' if q==ref else 'OTHER charges: %s'%q))
