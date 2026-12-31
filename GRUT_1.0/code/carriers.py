"""Which law is left for the carriers, if matter is to be found exactly once whatever they do?   python carriers.py"""
import itertools,json
import numpy as np
r=np.random.default_rng(0);out={};eta=np.diag([1.,-1,-1,-1]);eps=np.zeros((4,)*4)
for p in itertools.permutations(range(4)):eps[p]=np.linalg.det(np.eye(4)[list(p)])
# ---- 1. each charge is kept -------------------------------------------------------------------------------------------------------------------------------------
pau=[np.eye(2),np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1.,-1])];n=5;cr=lambda *s:r.normal(size=s)+1j*r.normal(size=s);H=lambda:(lambda a:a+a.conj().T)(cr(n,n));e=0
for _ in range(50):
    A=[H() for _ in range(4)];T=H();psi=cr(2*n);d=[cr(2*n) for _ in range(4)];K=1j*sum(np.kron(p,a) for p,a in zip(pau,A));d[0]=K@psi-sum(np.kron(pau[m],np.eye(n))@d[m] for m in(1,2,3))
    div=sum((d[m].conj()@np.kron(pau[m],T)@psi+psi.conj()@np.kron(pau[m],T)@d[m]) for m in range(4));tw=sum(psi.conj()@np.kron(pau[m],1j*(T@A[m]-A[m]@T))@psi for m in range(4));e=max(e,abs(div-tw)/abs(div))
print('1. what goes in and out of a place of each charge is exactly what the carriers turn it into, for any state: %.0e'%e)
# ---- light has no count ------------------------------------------------------------------------------------------------------------------------------------------------
g=[-.5j*q for q in pau[1:]]+[.5*q for q in pau[1:]]
def ways(k,vec):                                                # invariant maps  (spin k/2 state) x (its opposite) -> four numbers
    sy=[np.zeros((2,)*k) for _ in range(k+1)]
    for ix in itertools.product((0,1),repeat=k):sy[sum(ix)][ix]=1
    Q=np.array([s.ravel()/np.linalg.norm(s) for s in sy]).T;R=[]
    for q in g:
        G=sum(np.kron(np.kron(np.eye(2**a),q),np.eye(2**(k-1-a))) for a in range(k));G=Q.T@G@Q;L=np.array([[np.trace(pau[a]@(q@pau[b]+pau[b]@q.conj().T)).real/2 for b in range(4)] for a in range(4)]);m=k+1;V=L if vec else np.zeros((1,1));R.append(np.kron(np.kron(G,np.eye(m)),np.eye(len(V)))+np.kron(np.kron(np.eye(m),G.conj()),np.eye(len(V)))+np.kron(np.eye(m*m),V))
    return int((np.linalg.svd(np.vstack(R),compute_uv=False)<1e-9).sum())
print('   ways to read from a state at a place how much of it is there and where it goes: matter %d, light %d'%(ways(1,True),ways(2,True)));out['count']=[ways(1,True),ways(2,True)]
# ---- 2. all laws E(A) with at most two changes from place to place, whose balance vanishes for every A:  d.E + f A E = 0 ----------------------------------------------------
def laws(f):
    N=len(f);D=len(f);terms=[('m',a,b) for a in range(N) for b in range(N)]+[('l%d'%s,a,b) for s in(0,1) for a in range(N) for b in range(N)]+[('q%d'%s,a,b,c) for s in range(4) for a in range(N) for b in range(N) for c in range(N)]
    tri=[(b,c,d) for b in range(N) for c in range(b,N) for d in range(c,N)];terms+=[('c%d'%s,a,b,c,d) for s in range(3) for a in range(N) for b in range(N) for c in range(N) for d in range(c,N)]+[('e',a,b,c,d) for a in range(N) for b,c,d in itertools.combinations(range(N),3)]
    def jet():
        A=r.normal(size=(N,4));dA=r.normal(size=(N,4,4));d2=r.normal(size=(N,4,4,4));d2=d2+d2.transpose(0,2,1,3);d3=r.normal(size=(N,4,4,4,4));d3=sum(d3.transpose((0,)+tuple(1+np.array(p))+(4,)) for p in itertools.permutations(range(3)));return A,dA,d2,d3    # dA[a,m,n]=d_m A_n (lower)
    up=np.diag(eta)
    def val(j):                                                 # E^m_a and d_m E^m_a for each term, coefficients one
        A,dA,d2,d3=j;Au=A*up;sq=np.einsum('m,ammn->an',up,d2);dv=np.einsum('m,amm->a',up,dA);gdv=np.einsum('m,anmm->an',up,d2);d_sq=np.einsum('m,n,ammnn->a',up,up,d3);E=[];Dv=[]
        dAu=dA*up;dd=np.einsum('m,anmm->an',up,d2)
        for t in terms:
            x=np.zeros((N,4));y=np.zeros(N);k,a=t[0],t[1]
            if k=='m':x[a]=Au[t[2]];y[a]=dv[t[2]]
            elif k=='l0':x[a]=sq[t[2]]*up;y[a]=d_sq[t[2]]
            elif k=='l1':x[a]=gdv[t[2]]*up;y[a]=d_sq[t[2]]
            elif k[0]=='q':
                b,c=t[2],t[3];s=int(k[1])
                if s==0:x[a]=Au[b]*dv[c];y[a]=dv[b]*dv[c]+Au[b]@dd[c]
                if s==1:x[a]=up*np.einsum('n,mn->m',Au[b],dA[c]);y[a]=np.einsum('m,mn,mn->',up,dAu[b],dA[c])+np.einsum('n,m,mmn->',Au[b],up,d2[c])
                if s==2:x[a]=up*np.einsum('n,nm->m',Au[b],dA[c]);y[a]=np.einsum('m,mn,nm->',up,dAu[b],dA[c])+np.einsum('n,m,mnm->',Au[b],up,d2[c])
                if s==3:x[a]=np.einsum('mnrs,n,rs->m',eps,A[b],dA[c]);y[a]=np.einsum('mnrs,mn,rs->',eps,dA[b],dA[c])
            elif k[0]=='c':
                b,c,d=t[2:];cd=Au[c]@A[d]
                s=int(k[1])
                if s==0:x[a]=Au[b]*cd;y[a]=dv[b]*cd+np.einsum('m,mn,n->',Au[b],dA[c],Au[d])+np.einsum('m,mn,n->',Au[b],dA[d],Au[c])
                else:continue
            else:b,c,d=t[2:];x[a]=np.einsum('mnrs,n,r,s->m',eps,A[b],A[c],A[d]);y[a]=np.einsum('mnrs,mn,r,s->',eps,dA[b],A[c],A[d])+np.einsum('mnrs,n,mr,s->',eps,A[b],dA[c],A[d])+np.einsum('mnrs,n,r,ms->',eps,A[b],A[c],dA[d])
            E.append(x);Dv.append(y+np.einsum('abc,bm,cm->a',f,A,x))
        return np.array(E),np.array(Dv)
    terms=[t for t in terms if t[0] not in('c1','c2')];q=len(terms);M=[];Ev=[]
    for _ in range(q//N+25):E,Dv=val(jet());M.append(Dv.T);Ev.append(E.reshape(q,-1).T)
    M=np.vstack(M);w,v=np.linalg.eigh(M.T@M);sol=v[:,w<1e-9*w[-1]];Ev=np.vstack(Ev);first=np.linalg.matrix_rank(Ev@sol,tol=1e-6)
    # renaming the inner numbers at each place by L:  A -> A + dL + [A,L] ;  the law has to turn along:  E -> E + [E,L]
    sym=lambda d3:sum(d3.transpose((0,)+tuple(1+np.array(p))) for p in itertools.permutations(range(3)))
    br=lambda x,y:np.einsum('abc,b...,c...->a...',f,x,y);C=[]
    for _ in range(sol.shape[1]*3//N+12):
        A,dA,d2,d3=jet();L0=r.normal(size=N);L1=r.normal(size=(N,4));L2=r.normal(size=(N,4,4));L2=L2+L2.transpose(0,2,1);L3=sym(r.normal(size=(N,4,4,4)));fb=lambda x,y,s:np.einsum('abc,'+s,f,x,y)
        a0=L1+fb(A,L0,'bn,c->an');a1=L2.transpose(0,1,2)+fb(dA,L0,'bmn,c->amn')+fb(A,L1,'bn,cm->amn');a2=L3+fb(d2,L0,'bkmn,c->akmn')+fb(dA,L1,'bmn,ck->akmn')+fb(dA,L1,'bkn,cm->akmn')+fb(A,L2,'bn,ckm->akmn')
        F=lambda e:val((A+e*a0,dA+e*a1,d2+e*a2,d3))[0];dE=(8*(F(1.)-F(-1.))-(F(2.)-F(-2.)))/12;E0=F(0.);tw=np.einsum('abc,qbm,c->qam',f,E0,L0);C.append((dE-tw).reshape(q,-1).T@sol)
    C=np.vstack(C);w,v=np.linalg.eigh(C.T@C);s2=sol@v[:,w<1e-9*max(w[-1],1)];return q,first,int(np.linalg.matrix_rank(Ev@s2,tol=1e-6)),s2,terms
su2=np.zeros((3,3,3))
for p in itertools.permutations(range(3)):su2[p]=np.linalg.det(np.eye(3)[list(p)])
two=np.zeros((4,4,4));two[:3,:3,:3]=su2;print('2. laws that go with matter, of all with at most two changes:')
for nm,f in(('one carrier, like light',np.zeros((1,1,1))),('three that turn each other, like the weak force',su2),('these three and one more',two),('three that do not turn each other',np.zeros((3,3,3)))):
    q,s,k,sol,terms=laws(f);print('   %-48s pieces to build from %4d; charges kept: %2d laws; and renaming does not matter: %d'%(nm,q,s,k));out[nm]=[q,int(s),int(k)]
    if nm.startswith('one'):print('      it is:',{t[0]:round(float(x),3) for t,x in zip(terms,sol[:,0]/abs(sol[:,0]).max()) if abs(x)>1e-9},'(m = weight of its own: not there)')
    if nm.startswith('three that turn'):print('      a weight of its own is in it: %s;  the carriers act on each other: %s'%(any(abs(sol[i]).max()>1e-6 for i,t in enumerate(terms) if t[0]=='m'),any(abs(sol[i]).max()>1e-6 for i,t in enumerate(terms) if t[0][0]=='q')))
# ---- 3a. waves, 4. two charges ----------------------------------------------------------------------------------------------------------------------------------------------
K=lambda k:(k@eta@k)*eta-np.outer(eta@k,eta@k);nul=lambda M:int((np.linalg.svd(M,compute_uv=False)<1e-9).sum());kz=np.array([1.,0,0,1]);print('3. waves with the speed of light for each carrier: %d (besides %d that are only another name)'%(nul(K(kz))-nul(K(np.array([1.3,.2,.5,-.4]))),nul(K(np.array([1.3,.2,.5,-.4])))));out['waves']=nul(K(kz))-1
k=np.array([1.,0,0,0]);t=np.array([0,1.,0,0]);w1=t@K(k)@t                                # L = (z/2) A K A - A j
for z in(1,-1):
    en=z*w1;E2=[]
    for q_ in(1.,2.):K00=(z*K(np.array([0,q_,0,0])))[0,0];A0=1/K00;E2.append(A0)              # energy of two charges +1,+1: + A0
    print('4. strength with sign %+d: a wave has %s energy; two like charges %s; strength of the pull at twice the wave number %.3f (1/4: falls off with the square of the distance)'%(z,'positive' if en>0 else 'negative','push each other away' if E2[0]>0 else 'pull each other',E2[1]/E2[0]));out['sign %d'%z]=[bool(en>0),bool(E2[0]>0)]
json.dump(out,open('carriers.json','w'),indent=1)
