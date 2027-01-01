"""Does what the world remembers decide what can happen in it?   python remember.py"""
import io,contextlib,json
from itertools import product
import numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    import two_pairs as w
    from two_pairs import s,Xc,X,P,B,I,II,T12,T45,both,c,nu
out={};n2=np.linalg.norm;H=c(X[0]@X[1]@X[8]);H=H if n2(H-H.conj().T)<1e-9 else -1j*H;J=np.linalg.multi_dot([X[k] for k in range(2,8)]);D=lambda a:np.kron(a,I)+np.kron(I,a);com=lambda a,b:a@b-b@a;HH=np.kron(H,H);P6=(II+HH)@P/2;P4=(II-HH)@P/2
if abs(np.trace(P6)-6)>1e-6:P6,P4=P4,P6
# 1 -------------------------------------------------------------------------------------------------------------------------------------------------
G=[x for x in X]+[X[a]@X[b] for b in range(9) for a in range(b)];e=np.eye(32);V=lambda v:np.array([g@v for g in G]).T;null=lambda M:M.shape[1]-np.linalg.matrix_rank(M,tol=1e-8);v=(e[0]-e[25])/2**.5;i32=np.linalg.multi_dot(X)
def dims(v,Jx=J):
    A=V(v);C=np.array([com(g,Jx).ravel() for g in G]).T;return null(A),null(C),null(np.vstack([A,C]))
print('1. the sign is the product of the changes that came with looks 2 and 3 (%s), and it is complete with look 4, one look before time.'%(np.allclose(i32@np.linalg.inv(X[0]@X[1]@X[8]),J) or np.allclose(i32@np.linalg.inv(X[0]@X[1]@X[8]),-J)))
print('   turnings: all %d; that leave one state exactly as it is %d; that keep the sign %d; both %d'%(len(G),*dims(v)))
def hist(v):
    iv=i32@v;K=np.zeros((10,10))
    for a in range(9):
        K[a,9]=iv@X[a]@v;K[9,a]=-K[a,9]
        for b in range(9):
            if a!=b:K[a,b]=iv@X[a]@X[b]@v
    q=np.array([np.eye(10)[0],np.eye(10)[8],K[0],K[8]]);u,z,h=np.linalg.svd(q);r=int((z>1e-8).sum());p=h[:r].T@h[:r]
    L=np.zeros((10,10,45));k=0
    for a in range(9):L[a,9,k],L[9,a,k]=1,-1;k+=1
    for b in range(9):
        for a in range(b):L[a,b,k],L[b,a,k]=1,-1;k+=1
    A=V(v);C=np.array([com(L[:,:,q_],p).ravel() for q_ in range(45)]).T;return r,null(A),null(np.vstack([A,C]))
print('   from the older looks alone (plane, turnings that keep the state, and the plane as well): %s, tilted once %s, tilted otherwise %s'%(hist(v),hist((v+X[8]@X[1]@v)/2**.5),hist((v+X[1]@X[4]@v)/2**.5)))
# which sign? ---------------------------------------------------------------------------------------------------------------------------------------
nn=c(np.eye(32));nuc=np.linalg.eigh(sum(t.conj().T@t for t in T12))[1][:,0];nuc/=n2(nuc);two=np.kron(nuc,nuc)
print('   the six keep the product of the two signs (%.0f) and not their sum (%.0f). A neutrino that is its own opposite: product kept %s, sum kept %s. So our demand has to mean the sum'%(n2(com(HH,P6))**2,n2(com(D(H),P6))**2,np.allclose(HH@two,two),np.allclose(D(H)@two,0)))
# 2 -------------------------------------------------------------------------------------------------------------------------------------------------
def chance(th,n,g):
    z=[1.,np.cos(th/n)]
    for _ in range(n-1):z.append((1+g)*np.cos(th/n)*z[-1]-g*z[-2])
    return 3/128*(1-z[n])*100
print('2. chance for an imbalance, in 100, after n records (none / half / perfect):')
for n in(1,2,4,8,32):print('   %2d: %.4f / %.4f / %.4f'%(n,*(chance(np.pi,n,g) for g in(1,.5,0))))
T=np.kron(H,I);b,U=np.linalg.eigh(B);UU=np.kron(U,U);bb=(b[:,None]+b[None]).ravel();dd=abs(abs(bb[:,None]-bb[None])-1)<1e-6
def explicit(th,n):                                              # every way the records can come out, in the full matrices
    W=II+(np.exp(-1j*th/n)-1)*P;L=[II/16]
    for _ in range(n):
        N=[]
        for M in L:
            M=W@M;q=T@M@T;N+=[(M+q)/2,(M-q)/2]
        L=[m for m in N if n2(m)>1e-12]
    return 100*sum(float((abs(UU.conj().T@m@UU)**2)[dd].sum()) for m in L)
print('   checked in the full matrices: %s'%[(n,round(explicit(np.pi,n),4)) for n in(1,2,4)]);print('   for an encounter twice as long: none %.4f, four records %.4f (full matrices %.4f)'%(chance(2*np.pi,4,1),chance(2*np.pi,4,0),explicit(2*np.pi,4)))
bad=tot=0
for th in np.linspace(.05,2*np.pi,120):
    for n in range(1,12):tot+=1;bad+=chance(th,n+1,0)>chance(th,n,0)+1e-9
print('   one record more, perfect ones: of %d cases it is more likely afterwards in %d'%(tot,bad))
# 3 -------------------------------------------------------------------------------------------------------------------------------------------------
E0,MX=.938,100.;hb=6.582e-25;R0=(1/40)**2*E0**5/MX**4;need=1e34*3.156e7/(hb/R0);x=lambda g:np.linspace(max(0,E0-9*g),min(MX,E0+9*g),400001);fac=lambda g:float(np.trapezoid(x(g)**5*np.exp(-(x(g)-E0)**2/2/g/g),x(g))/g/np.sqrt(2*np.pi)/E0**5)
print('3. a proton, if the six acted like the weak force: lives %.0e s. It would have to live %.0e times longer. With records at a rate:'%(hb/R0,need))
for g in(.01,.1,.3,1,3,30,1e3,1.2e19):print('   one every %.0e s: falls apart %.3g times as fast'%(hb/g,fac(g)))
gn=need*MX**6/6/E0**5/np.sqrt(2*np.pi);print('   to hold it back enough: one every %.0e s. The shortest time there is: 5e-44 s'%(hb/gn));out['proton']=[hb/R0,need,hb/gn]
# 4 -------------------------------------------------------------------------------------------------------------------------------------------------
col=w.col;R=np.array([np.concatenate([com(t,k).ravel() for k in col]) for t in T12]).T;R=np.vstack([R.real,R.imag]);u,z,h=np.linalg.svd(R,full_matrices=True);z=np.r_[z,np.zeros(12-len(z))] if len(z)<12 else z;wk=[sum(p*t for p,t in zip(q,T12)) for q in h[z<1e-8*z[0]]]
der=np.array([com(a_,b_).ravel() for a_ in wk for b_ in wk]);u,z,h=np.linalg.svd(np.vstack([der.real.T,der.imag.T]).T,full_matrices=False);W3=[(q[:256]+1j*q[256:]).reshape(16,16) for q in h[z>1e-8*z[0]]]
def cas(L):
    A=np.array([m.ravel() for m in L]);q=sum(m.conj().T@m for m in L);return q/np.linalg.eigvalsh(q).max()
E_=(I+H)/2;F_=(I-H)/2;print('4. who can tell the signs apart without turning them (all twelve keep it: %s)? how strongly each force feels plus / minus:'%all(n2(com(H,t))<1e-8 for t in T12))
for nm,L in(('weak (%d carriers)'%len(W3),W3),('strong (%d)'%len(col),col)):q=cas(L);print('   %-20s %.2f / %.2f'%(nm,np.trace(q@E_).real/8,np.trace(q@F_).real/8))
# 5 -------------------------------------------------------------------------------------------------------------------------------------------------
m=json.load(open('map.json'))['events'];g=lambda k:next(e['looks'] for e in m if e['name'].startswith(k));print('5. writers come into play at doubling %.0f (strong), %.0f (electric), %.0f (weak). The six, if as strong as the strongest and felt by all matter: at most %.0f doublings sooner. The rule is rough to %.0f'%(g('strong'),g('electric'),g('weak'),3*np.log2((1.5/(4/3))**2*90/72),1.5*np.log2(10)))
# 6 -------------------------------------------------------------------------------------------------------------------------------------------------
K=np.array([[(t@nuc).conj()@(q@nuc) for q in T45] for t in T45]).real/4;ev=np.linalg.eigvalsh(K).round(6);sh=np.trace(K)/33;print('6. what further carriers would leave to the halves without force: %s; from the 33 together %.4f of theirs, of all %.4f = 1/%.0f'%({float(k):int((ev==k).sum()) for k in np.unique(ev)},sh,sh*33/45,45/33/sh));json.dump(out,open('remember.json','w'),indent=1)
