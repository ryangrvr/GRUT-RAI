"""How special is the sentence 'keep one sign, and leave one state unchanged under as many changes as possible'? All equally simple ones, with what each gives.   python sentences.py
Start: the 45 turnings of the ten steps on sixteen states. A sign = one complex structure made of m of the five pairs of steps. Then something is left unchanged by as many as possible."""
import os
for v_ in('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS'):os.environ.setdefault(v_,'2')
import numpy as np,itertools as it,functools as ft
rng=np.random.default_rng(1);mm=lambda l:ft.reduce(np.matmul,l);X,Y,Z,I=np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1.+0j,-1]),np.eye(2,dtype=complex);kr=lambda *q:ft.reduce(np.kron,q);G=[]
for k in range(5):G+=[kr(*([Z]*k+[s]+[I]*(4-k))) for s in(X,Y)]
W=np.real(np.diag((-1j)**5*mm(G)));hf=np.where(W>0)[0];sub=lambda m:m[np.ix_(hf,hf)];so=[sub(G[a]@G[b]/2) for a,b in it.combinations(range(10),2)]
V10=[]                                                                       # the same 45 on the ten steps (for a tie by one step)
for a,b in it.combinations(range(10),2):m=np.zeros((10,10));m[a,b]=1;m[b,a]=-1;V10.append(m)
real=lambda m:np.r_[m.real.ravel(),m.imag.ravel()]
def null(A,tol=1e-8):w,v=np.linalg.eigh(A.T@A);return v[:,w<tol].T
F=np.array([real(m) for m in so]);Fi=np.linalg.pinv(F.T)
AD=np.zeros((45,45,45))                                                     # the 45 acting on themselves
for i,a_ in enumerate(so):AD[i]=(Fi@np.array([real(a_@b_-b_@a_) for b_ in so]).T)
Kill45=None;memo={}
def what(C):                                                                 # the name of a set of turnings (coefficients in the 45); sets that look alike are named once
    if len(C)==0:return '0'
    M=np.einsum('ij,jkl->ikl',C,AD);key=(len(C),)+tuple(np.round(np.sort(np.linalg.eigvalsh(np.einsum('ikl,jlk->ij',np.einsum('ikl,km,ln->imn',M,C.T,C.T),np.einsum('ikl,km,ln->imn',M,C.T,C.T)))),4))
    if key not in memo:memo[key]=name(C)
    return memo[key]
def name(C):
    n=len(C)
    M=[sum(c*m for c,m in zip(v,so)) for v in C];P=np.linalg.pinv(np.array([real(m) for m in M]).T);f=np.array([[P@real(a@b-b@a) for b in M] for a in M]);ad=[f[i].T for i in range(n)]
    cen=null(np.array([a.ravel() for a in ad]).T);z=len(cen);K=np.array([[np.trace(a@b) for b in ad] for a in ad])
    # commuting maps of the adjoint action: one for each simple part, plus z^2 (and cross terms vanish)
    A=np.vstack([np.kron(np.eye(n),a)-np.kron(a.T,np.eye(n)) for a in(sum(x*q for x,q in zip(rng.normal(size=n),ad)) for _ in range(3))]);H=null(A,1e-7);T=sum(x*h for x,h in zip(rng.normal(size=len(H)),H)).reshape(n,n).T;S=(T+T.T)/2
    w,v=np.linalg.eigh(K);ss=v[:,abs(w)>1e-8]                                 # the part that is not center
    if ss.shape[1]==0:return ' + '.join(['u(1)']*z)
    e=np.linalg.eigvals(np.linalg.pinv(ss)@T@ss);dims=[];used=np.zeros(len(e),bool)
    for i in range(len(e)):
        if not used[i]:q=abs(e-e[i])<1e-5;used|=q;dims.append(int(q.sum()))
    nm={3:'su(2)',8:'su(3)',10:'so(5)',15:'su(4)',21:'so(7)',24:'su(5)',28:'so(8)',36:'so(9)',45:'so(10)',6:'su(2)+su(2)',14:'g2'};return ' + '.join([nm.get(d,'simple(%d)'%d) for d in sorted(dims,reverse=True)]+['u(1)']*z)
def base(m):                                                                  # turnings that keep the sign made of the first m pairs
    if m==0:return np.eye(45)
    J=sum(sub(G[2*k]@G[2*k+1]) for k in range(m));return null(np.array([real(t@J-J@t) for t in so]).T)
def most(C,obj):                                                              # largest set that leaves something unchanged, over special and random choices
    M=[sum(c*x for c,x in zip(v,so)) for v in C];N=[sum(c*x for c,x in zip(v,V10)) for v in C];best={}
    def test(v):
        if obj=='tie':A=np.array([x@v for x in N]).T
        else:
            A=np.array([np.r_[(x@v).real,(x@v).imag] for x in M]).T
            if obj=='state up to a phase':u=np.r_[(1j*v).real,(1j*v).imag];u=u/np.linalg.norm(u);A=A-np.outer(u,u@A)
        return null(A)@C
    d=10 if obj=='tie' else 16;cand=[np.eye(d)[i] for i in range(d)]
    for i,j in it.combinations(range(d),2):cand+=[(np.eye(d)[i]+np.eye(d)[j])/2**.5]
    for _ in range(60):s=rng.integers(3,d+1);v=np.zeros(d);v[rng.choice(d,s,replace=False)]=rng.normal(size=s);cand.append(v/np.linalg.norm(v))
    top=0
    for v in cand:
        q=test(v.astype(complex) if obj!='tie' else v)
        if len(q)>top:top=len(q);best={}
        if len(q)==top:best.setdefault(what(q),0);best[what(q)]+=1
    return top,best
if __name__=='__main__':
    rows=[];sm='su(3) + su(2) + u(1)'
    for m in range(6):
        C=base(m);nm='no sign' if m==0 else 'sign from %d of 5 pairs%s'%(m,' (ours, from the third look)' if m==3 else '')
        rows.append((nm,'nothing',len(C),{what(C):1}))
        for o in('state','state up to a phase','tie'):t,b=most(C,o);rows.append((nm,o,t,b))
    for a,b,c,d in rows:print('%-46s %-20s %2d  %s'%(a,b,c,' | '.join(d))+('   <- the known forces' if sm in d else ''))
    hit=[r for r in rows if sm in r[3]];print('%d sentences, %d of them can give the known forces, %d of these give nothing else'%(len(rows),len(hit),sum(len(r[3])==1 for r in hit)))
