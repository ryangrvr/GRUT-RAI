"""Can the two halves be one? What compares the pairs of facts from place to place, from our own 64 parts, with the tenth change at each place.   python one_theory.py
Criteria: AFTER_V1.md, written down before. Three readings of 'what compares' are tried, and all three are shown."""
import json,itertools as it,numpy as np
from scipy.linalg import expm
from islands_table import table
r=np.random.default_rng(3);n=64;S=table(n);k=np.arange(n);X={}
for a in list(range(9))+[16]:l=np.zeros((n,n));l[a^k,k]=S[a];X[a]=np.block([[np.zeros((n,n)),-l.T],[l,np.zeros((n,n))]])
N=2*n;E=np.eye(N);nine=range(9);I10=X[16];eta=np.diag(np.tile(1-2.*((k>>5)&1),2));unit=np.linalg.multi_dot([X[c] for c in nine])
def span(L):A=np.array([m.ravel() for m in L]);w,U=np.linalg.eigh(A@A.T);q=w>1e-9*w[-1];return [v.reshape(N,N) for v in (U[:,q]/np.sqrt(w[q])).T@A]
def mean(m):
    for c in nine:m=(m-X[c]@m@X[c])/2
    return m
A=span([mean(r.normal(size=(N,N))) for _ in range(40)])
def sub(L,cond):
    R=np.array([np.concatenate([np.asarray(c).ravel() for c in cond(a)]) for a in L]).T;w,v=np.linalg.eigh(R.T@R);return [sum(x*a for x,a in zip(q,L)) for q in v[:,w<1e-8*max(1,w[-1])].T]
G=sub(A,lambda a:[a.T@eta+eta@a,[np.trace(a@unit)]])                                       # 15: leaves 'inside or outside' alone, without the turn of the i itself
T10=sub(G,lambda a:[a@I10-I10@a])                                                       # 10: leaves the tenth change alone as well
C=lambda a,b:a@b-b@a;B=np.array([g.ravel() for g in G]).T;co=lambda m:np.linalg.lstsq(B,m.ravel(),rcond=None)[0]
# ---- a place: a pair of facts as much inside as outside = a 4-wide (complex) half of the 128 numbers on which eta vanishes
W_=np.linalg.eigh(eta)[1]
def place(seed):                                                                     # from a turning of outside against inside that goes along with all nine changes: U in A, U eta = -eta U, U^2 = 1
    q=np.random.default_rng(seed);M=sub(A,lambda a:[a@eta+eta@a,a-a.T]);m=sum(x*a for x,a in zip(q.normal(size=len(M)),M));w,v=np.linalg.eigh(m);s=v@np.diag(np.sign(w))@v.T;return (E+s)/2
P=place(1);print('a place: %d of 128 numbers, as much inside as outside %.0e, goes along with the nine changes %.0e'%(round(np.trace(P)),abs(P@eta@P).max(),max(abs(C(P,X[c])).max() for c in nine)))
stay=lambda L:sub(L,lambda a:[(E-P)@a@P])                                                  # what leaves the place where it is
print('\n1. what moves and what stays, at one place')
for nm,L in(('all 15 that know directions and light',G),('the 10 that also keep the tenth change',T10)):s=stay(L);print('   %-42s: %2d in all, %2d leave the place, so %d steps'%(nm,len(L),len(s),len(L)-len(s)))
M=stay(T10);tM=[m-m.T for m in M];print('   the %d that leave place and tenth change alone: a closed set %s'%(len(M),max(np.linalg.norm(x-sum(np.vdot(x,o)*o for o in span(M))) for x in(C(a,b) for a in M for b in M))<1e-9))
# steps: the part of the 10 that is orthogonal to the turnings in the natural measure (trace)
K=lambda a,b:np.trace(a@b);Gm=np.array([[K(a,b) for b in M] for a in M]);st=[]
for t in T10:c=np.linalg.solve(Gm,[K(a,t) for a in M]);st.append(t-sum(x*a for x,a in zip(c,M)))
St=span(st);H=np.array([[K(a,b) for b in St] for a in St]);w=np.linalg.eigvalsh(H);print('   the %d steps: their measure has signs %s'%(len(St),['-+'[int(x>0)] for x in w]));
inM=lambda x:np.linalg.norm(x-sum(np.vdot(x,o)*o for o in span(M)))/max(np.linalg.norm(x),1e-30);inS=lambda x:np.linalg.norm(x-sum(np.vdot(x,o)*o for o in span(St)))/max(np.linalg.norm(x),1e-30)
print('   turning after step is a step: %.0e ; step after step, there and back, is a turning: %.0e'%(max(inS(C(a,b)) for a in M for b in St if np.linalg.norm(C(a,b))>1e-9),max(inM(C(a,b)) for a in St for b in St if np.linalg.norm(C(a,b))>1e-9)))
# ---- normal form: four steps p_a with measure (-+++) x const
w,U=np.linalg.eigh(H);p=[sum(U[j,i]*St[j] for j in range(4))/np.sqrt(abs(w[i])) for i in range(4)];sg=np.sign(w);tid=int(np.argmax([list(sg).count(x)==1 for x in sg]));order=[tid]+[i for i in range(4) if i!=tid];p=[p[i] for i in order];e4=sg[order];e4=e4*(-e4[0]);print('   one time and three directions: signs',e4.astype(int).tolist())
# ---- 2. the size of the tenth change
D=[x for x in stay(G)];Kb=[x for x in D if True]
dil=sub(stay(G),lambda a:[C(a,m) for m in M]);print('\n2. among the 15, what leaves the place and goes along with all turnings: %d -> the change of size'%len(dil));d=dil[0]
# its measure must not depend on the place: turned by s, a step that moves the place becomes exp(s) as long. (Before, the length of the matrix was used. That differs from place to place, and the numbers printed here meant nothing.)
d=d/np.sqrt(np.trace(d@d)/(N/4));mv=lambda a:(E-P)@a@P;d=d*np.sign(np.vdot(mv(C(d,p[1])),mv(p[1])));print('   it makes a step longer and leaves its direction: off by %.0e'%(max(np.linalg.norm(mv(C(d,a))-mv(a))/np.linalg.norm(mv(a)) for a in p)))
res=[]
for s in(-.8,0.,.5,1.1):
    g=expm(s*d);gi=expm(-s*d);I_=g@I10@gi;keep=sub(G,lambda a:[C(a,I_)]);m_=stay(keep);ps=[]
    for a in p:                                                                        # the same step of the place, made with the other tenth change: its part outside the turnings that moves the place equally
        R=np.array([((E-P)@x@P).ravel() for x in keep]).T;c=np.linalg.lstsq(R,((E-P)@a@P).ravel(),rcond=None)[0];y=sum(u*v for u,v in zip(c,keep));Gk=np.array([[K(u,v) for v in m_] for u in m_]);c=np.linalg.solve(Gk,[K(u,y) for u in m_]);ps.append(y-sum(u*v for u,v in zip(c,m_)))
    q=C(ps[1],ps[2]);q0=C(p[1],p[2]);res.append((s,len(keep),len(m_),np.vdot(q,q0)/np.vdot(q0,q0),inM(q)))
for s,a,b,f,z in res:print('   tenth change %.4f times as large: %d keep it, %d of them leave the place ; two steps there and back turn by %.4f x as much. 1/size^2 = %.4f, off by %.0e, and by nothing else %.0e'%(np.exp(s),a,b,f,np.exp(-2*s),abs(f*np.exp(2*s)-1),z))
print('   -> the place, the step and the turnings are the same for every size. Only how strongly empty space bends, 1/size^2, is different')
# ---- 3. what is left over after a small circle, if steps and turnings are ONE comparison
pr=list(it.combinations(range(4),2));m_=[C(p[a],p[b]) for a,b in pr];bas=p+m_;BB=np.array([x.ravel() for x in bas]).T;dec=lambda x:np.linalg.lstsq(BB,x.ravel(),rcond=None)[0];back=lambda x:np.linalg.norm(x.ravel()-BB@dec(x))/np.linalg.norm(x)
a0=r.normal(size=(4,10));da=r.normal(size=(4,4,10));mat=lambda c:sum(x*y for x,y in zip(c,bas));Am=[mat(c) for c in a0];F={};bad=0;e_=a0[:,:4];om=a0[:,4:]
rho=np.zeros((6,4,4))                                                                     # how a turning acts on the steps
for j,m in enumerate(m_):
    for b in range(4):rho[j][:,b]=dec(C(m,p[b]))[:4]
f6=np.zeros((6,6,6))
for i_ in range(6):
    for j in range(6):f6[:,i_,j]=dec(C(m_[i_],m_[j]))[4:]
d1=d2=d3=0
for u,v in pr:
    full=mat(da[u,v]-da[v,u])+C(Am[u],Am[v]);bad=max(bad,back(full));c=dec(full);tw=da[u,v,:4]-da[v,u,:4]+sum(om[u,j]*rho[j]@e_[v]-om[v,j]*rho[j]@e_[u] for j in range(6));cu=da[u,v,4:]-da[v,u,4:]+np.einsum('cij,i,j->c',f6,om[u],om[v]);ee=np.array([e_[u,a]*e_[v,b]-e_[u,b]*e_[v,a] for a,b in pr])
    d1=max(d1,abs(c[:4]-tw).max());d2=max(d2,abs(c[4:]-cu-ee).max());d3=max(d3,abs(ee).max())
print('\n3. one comparison, steps and turnings together. What is left over after a small circle is')
print('   in the steps   : just the twist of space (off by %.0e)'%d1);print('   in the turnings: just the turning of space, and step times step / size^2 (off by %.0e; that piece itself is %.1f)'%(d2,d3));print('   nothing else   : %.0e'%bad)
# ---- what the twist does if each place takes another size: e -> w e, turnings as they are
g4=np.diag(e4);ei=np.linalg.inv(e_);tor=lambda e,de,o:np.array([[de[u,v]-de[v,u]+sum(o[u,j]*rho[j]@e[v]-o[v,j]*rho[j]@e[u] for j in range(6)) for v in range(4)] for u in range(4)])
T0=tor(e_,da[:,:,:4],om);l=r.normal(size=4);T1=tor(e_,da[:,:,:4]+np.einsum('u,va->uva',l,e_),om);fr=lambda T:np.einsum('au,bv,uvc->cab',ei,ei,T);t0,t1=fr(T0),fr(T1);tr=lambda t:np.einsum('aab->b',t);lf=ei@l
eps=np.zeros((4,)*4)
for q in it.permutations(range(4)):eps[q]=np.linalg.det(np.eye(4)[list(q)])
ax=lambda t:np.einsum('dabc,abc->d',eps,np.einsum('ax,xbc->abc',g4,t));full_=lambda t:t-(np.einsum('ab,c->abc',np.eye(4),tr(t))-np.einsum('ac,b->abc',np.eye(4),tr(t)))/3
print('   another size at each place: lengthwise part of the twist / 3 changes by exactly the change of size %.0e ; sideways part %.0e, all the rest %.0e'%(abs((tr(t1)-tr(t0))/3+lf).max(),abs(ax(t1)-ax(t0)).max(),abs(full_(t1)-full_(t0)).max()))
# ---- 4. products of two left-overs that prefer no direction
L6=[x for x in rho];on2=lambda L:np.array([[ (lambda D:D[c,d])(L@Z+Z@L.T) for (a,b),Z in zz] for c,d in pr])
zz=[]
for a,b in pr:Z=np.zeros((4,4));Z[a,b]=1;Z[b,a]=-1;zz.append(((a,b),Z))
V2=[on2(L) for L in L6];low=[-L.T for L in L6];V2l=[on2(L) for L in low];tT=[np.kron(a,np.eye(4))+np.kron(np.eye(6),b) for a,b in zip(V2l,L6)];tR=[np.kron(a,np.eye(6))+np.kron(np.eye(6),b) for a,b in zip(V2l,V2)]
def inv(g1,g2,same):
    R=np.vstack([np.kron(a,np.eye(len(b)))+np.kron(np.eye(len(a)),b) for a,b in zip([g.T for g in g1],[g.T for g in g2])]);w,v=np.linalg.eigh(R.T@R);Q=v[:,w<1e-8].T
    if not same:return len(Q)
    m=len(g1[0]);return np.linalg.matrix_rank(np.array([(q.reshape(m,m)+q.reshape(m,m).T).ravel() for q in Q]),tol=1e-7) if len(Q) else 0
nTT,nTR,nRR=inv(tT,tT,1),inv(tT,tR,0),inv(tR,tR,1);print('\n4. products of two left-overs that prefer no direction: twist x twist %d, twist x turning %d, turning x turning %d'%(nTT,nTR,nRR))
print('   A law without a size has to have the fourth power of a length. Turning x turning has it. Twist x twist has only the second, so it needs 1/size^2, and nobody hands us a size.');print('   -> the twist by itself drops out, and the %d squares of the turning are left. Of these three have no form of motion with a negative direction (squares.py of the second check)'%nRR)
# ---- 5. the Higgs relation: the tie of one step between the two halves, there and back
Ga=[X[c] for c in range(9)];h=r.normal(size=4);Phi=sum(x*Ga[c] for x,c in zip(h,(0,1,2,3)));q=Phi@Phi;print('\n5. a tie made of one step, there and back: %s x (size of the relation)^2, and nothing else %.0e. It is a plain number and has the same power of a length as the turning'%('-1' if q[0,0]<0 else '+1',abs(q-q[0,0]*E).max()/abs(q[0,0])),'| (size)^2 = %.4f, there and back %.4f'%(h@h,abs(q[0,0])))
inner=[C(X[a],X[b])/2 for a,b in it.combinations(range(9),2)]+[unit@X[a] for a in range(9)];print('   products of a left-over of the %d inner changes and one of the places, added up over all parts: %.0e. (Electric x size is zero in this way. But the same rule would remove too much: joined.py of the second check. So its number is set to zero, assumption 16)'%(len(inner),max(abs(np.trace(a@b)) for a in inner for b in G)))
print('   inner changes and places do not disturb each other: %.0e'%max(abs(C(a,b)).max() for a in inner[:12] for b in G))
print('   (control: the size of an inner change %.1f, of its product with itself %.1f, and the tenth change does disturb places: %.1f)'%(np.linalg.norm(inner[0]),abs(np.trace(inner[0]@inner[0])),max(abs(C(I10,b)).max() for b in G)))
print('   what is left: 3 healthy squares of the turning + 2 products of turning and relation + 1 square of the relation = 6 numbers, the six of the two squares')
# ---- the reading that fails
ext=[x for x in G];Kx=sub(stay(G),lambda a:[[np.vdot(a,m)] for m in M]+[[np.vdot(a,d)]]);Kx=[x for x in Kx];bt=np.array([b.ravel() for b in bas]).T
print('\n6. if ALL 15 were to compare, and not only those that keep the tenth change: %d more kinds, %d numbers at each place'%(len(G)-10,4*(len(G)-10)))
scal=0
Kn=[];
for x in Kx:Kn.append(x)
al=np.array([b.ravel() for b in p+m_+[d/np.linalg.norm(d)]+Kn]).T;dc=lambda x:np.linalg.lstsq(al,x.ravel(),rcond=None)[0]
part=max(abs(dc(C(a,b))[4:10]).max() for a in p for b in Kn);print('   step times one of the four extra kinds gives a turning: %s. So the scalar turning R gets a piece that has no motion of its own. Changing it makes the first square zero, and with it all of gravity'%(part>1e-3))
json.dump(dict(steps=len(St),turnings=len(M),all15=len(G),keep10=len(T10)),open('one_theory.json','w'),indent=1)
