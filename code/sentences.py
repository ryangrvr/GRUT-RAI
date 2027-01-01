"""Assumption 6 says: one state stays exactly the same, under as many carriers as possible. How many equally simple sentences are there, and which forces does each leave?   python sentences.py
A sentence = (who may act) x (what stays the same) x (how many). All with the tables of the fourth look, 32 plain numbers."""
import io,contextlib,itertools as it,numpy as np
with contextlib.redirect_stdout(io.StringIO()):import second as s
r=np.random.default_rng(2);Jm,G45=s.Jm,s.G45;com=lambda a,b:abs(a@b-b@a).max()<1e-8
# who may act: all 45 ; those that keep the sign in change, before and after (A4, A5: ours) ; of states only ; those that keep the difference inside / outside ; both
sgn=s.comb(G45,np.array([(m@Jm-Jm@m).ravel() for m in G45]).T);ins=s.comb(G45,np.array([(m@s.par-s.par@m).ravel() for m in G45]).T);both=s.comb(sgn,np.array([(m@s.par-s.par@m).ravel() for m in sgn]).T)
our=s.close(s.ten+[s.X[i] for i in(0,1,8)]);W=[('all 45',G45),('keep the sign in all three facts (ours)',our),('keep the sign of states only',sgn),('keep inside and outside apart',ins),('keep the sign of states, and inside and outside',both)]
def name(G):                                                        # the kind of a closed set: number, and its simple pieces with their sizes, and how many single charges
    if not len(G):return 'nothing'
    f=np.array([[[0.]*1]]);B=np.array([m.ravel() for m in s.span(G)]);n=len(B);M=[b.reshape(32,32) for b in B];ad=np.array([[((a@b-b@a).ravel()@B.T) for b in M] for a in M]);K=np.einsum('aij,bji->ab',ad.transpose(0,2,1),ad.transpose(0,2,1));cen=n-np.linalg.matrix_rank(ad.reshape(n,-1),tol=1e-7)
    # split into pieces: a random thing that commutes with all turnings of the set
    A=np.vstack([np.kron(np.eye(n),x.T)-np.kron(x,np.eye(n)) for x in(ad.transpose(0,2,1)[i] for i in range(n))]) if n<=24 else None
    if A is None:
        sz=[n-cen] if n-cen in(45,24,28,36) else ['?']
    else:
        w,v=np.linalg.eigh(A.T@A);Z=v[:,w<1e-7]@r.normal(size=(w<1e-7).sum());Z=Z.reshape(n,n);Z=(Z+Z.T)/2;e=np.linalg.eigvalsh(Z);g=[1]
        for a,b in zip(e[:-1],e[1:]):
            if b-a<1e-6:g[-1]+=1
            else:g.append(1)
        sz=sorted([x for x in g if x>1],reverse=True)
    nm={45:'so(10)',24:'su(5)',8:'su(3)',3:'su(2)',15:'su(4)',21:'so(7)',10:'so(5)',36:'so(9)',28:'so(8)',14:'g2',6:'2 x su(2)'};return '%d: %s'%(n,' + '.join([nm.get(x,str(x)) for x in sz]+(['%d charge%s'%(cen,'' if cen==1 else 's')] if cen else [])))
def fix(G,v,ray):                                                    # carriers that leave a state alone, exactly or up to the common i
    M=np.array([m@v for m in G]).T
    if ray:u=Jm@v;M=M-np.outer(u,u@M)-0*M
    return s.comb(G,M)
def states(G,n=260):                                                # states to try: at random, and those that few or many leave alone: joint extreme states
    out=[x/np.linalg.norm(x) for x in r.normal(size=(40,32))]
    for _ in range(n):
        H=sum(z*m for z,m in zip(r.normal(size=len(G)),G));
        # extreme states: fixed by one random closed part
        w,v=np.linalg.eigh(H@H);out.append(v[:,0] if _%2 else v[:,-1])
    c=-sum(k@k for k in s.span(s.col));w,v=np.linalg.eigh(c);z=v[:,w<1e-6];
    for _ in range(60):x=z@r.normal(size=z.shape[1]);out.append(x/np.linalg.norm(x))
    for p in s.P:
        for _ in range(40):x=p@z@r.normal(size=z.shape[1]);out.append(x/np.linalg.norm(x))
    for _ in range(40):x=s.P[_%2]@r.normal(size=32);out.append(x/np.linalg.norm(x))
    return out
rows=[]
for nm,G in W:
    base=name(G);rows.append((nm,'nothing is asked to stay','-',base))
    X=states(G)
    for ray,what in((False,'one state, exactly'),(True,'one state, up to its phase')):
        n=[(len(fix(G,x,ray)),i) for i,x in enumerate(X)];hi=max(n);lo=min(n)
        rows.append((nm,what,'as many as possible',name(fix(G,X[hi[1]],ray))));rows.append((nm,what,'as few as possible',name(fix(G,X[lo[1]],ray))))
    best=(0,None)
    for _ in range(200):
        x,y=[X[i] for i in r.integers(40,len(X),2)];y=y-x*(x@y)
        if np.linalg.norm(y)<.3:continue
        H=s.comb(G,np.vstack([np.array([m@x for m in G]).T,np.array([m@y for m in G]).T]));best=max(best,(len(H),_),key=lambda z:z[0]);
        if best[1]==_:keepit=H
    rows.append((nm,'two different states, exactly','as many as possible',name(keepit)))
sm='12: su(3) + su(2) + 1 charge';print('%-48s | %-30s | %-20s | %s'%('who may act','what stays','how many','what is left'))
for x in rows:print('%-48s | %-30s | %-20s | %s%s'%(*x,'   <- our world' if x[3]==sm else ''))
print('sentences: %d ; that leave the forces of our world: %d'%(len(rows),sum(x[3]==sm for x in rows)));print('different outcomes: %d'%len({x[3] for x in rows}))
