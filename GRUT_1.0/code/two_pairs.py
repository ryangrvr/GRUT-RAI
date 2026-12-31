"""Two self-references meet: can they shift matter against its opposite, does GRUT have what it takes, and what is left of the first beginning?   python two_pairs.py"""
import io,contextlib,json
from itertools import product
import numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    import second as s
out={};r=np.random.default_rng(4);X=s.X[:9];i=np.linalg.multi_dot(X);w,V=np.linalg.eig(i);Q=np.linalg.qr(V[:,w.imag>0])[0];c=lambda m:Q.conj().T@m@Q;Xc=[c(x) for x in X];I=np.eye(16);II=np.eye(256)
G=s.close(list(s.ten)+[X[k] for k in(0,1,8)]);cand=[np.eye(32)[p] for p in range(32)]+[np.eye(32)[p]+z*np.eye(32)[q] for p in range(32) for q in range(p) for z in(1,-1)];nu=max(cand,key=lambda e:len(s.keep(G,e)));T12=[c(g) for g in s.keep(G,nu)];col=[c(m) for m in s.close([a@b-b@a for a in s.ten for b in s.ten])]
def nul(L):N=sum(a.conj().T@a for a in L);u,v=np.linalg.eigh(N);return v[:,u<1e-9*max(1,u[-1])]
both=lambda a:np.kron(a,I)+np.kron(I,a)
# how much matter: a third for each colored thing, minus a third for its opposite --------------------------------------------------------------------
BL=-1j*c(s.op(s.c.b));cas=-sum(t@t/np.trace(t.conj().T@t).real for t in col);u,v=np.linalg.eigh(cas);colored=v[:,u>1e-6]@v[:,u>1e-6].conj().T;f=1/3/np.abs(np.linalg.eigvalsh(BL)[np.abs(np.linalg.eigvalsh(BL))>1e-9]).min();B=f*BL@colored;B=(B+B.conj().T)/2;b,U=np.linalg.eigh(B);print('0. amounts of matter of the sixteen kinds:',{round(float(k),3):int((abs(b-k)<1e-6).sum()) for k in np.unique(b.round(6))})
UU=np.kron(U,U);bb=(b[:,None]+b[None]).ravel()
def dist(M):m=UU.conj().T@M@UU;p=abs(m)**2/np.linalg.norm(m)**2;d=bb[:,None]-bb[None];return {k:float(p[abs(d-k)<1e-6].sum()) for k in(-1,0,1)}
part=lambda M:max(np.linalg.norm(q-I/16) for q in((lambda R:(np.einsum('abcb->ac',R.reshape(16,16,16,16)),np.einsum('abad->bd',R.reshape(16,16,16,16))))(M@M.conj().T/np.trace(M@M.conj().T))))
# 1 ---------------------------------------------------------------------------------------------------------------------------------------------------
C=sum(np.kron(x,x) for x in Xc)+sum(np.kron(Xc[a]@Xc[d],Xc[a]@Xc[d]) for d in range(9) for a in range(d));P=(C-3*II)@(C+5*II)/768;W=II-2*P;print('1. two pairs, "I-2P": prefers nothing (%.0e), each part undecided (%.0e), one state: yes. More opposite / equal / more matter:'%(max(np.linalg.norm(both(x)@W-W@both(x)) for x in Xc),part(W)),{k:round(x,5) for k,x in dist(W).items()},'| before:',dist(II));out['W']=dist(W)
sw=np.eye(256).reshape(16,16,16,16).transpose(1,0,2,3).reshape(256,256);P3=(II-sw)/2;P2=II-P-P3;top=0
for _ in range(60):h=r.uniform(0,2*np.pi,3);d=dist(np.exp(1j*h[0])*P+np.exp(1j*h[1])*P3+np.exp(1j*h[2])*P2);top=max(top,d[1]+d[-1]);assert abs(d[1]-d[-1])<1e-9 and abs(d[1]+d[-1]-3/64*np.sin((h[0]-h[2])/2)**2)<1e-9
print('   whatever two pairs do to each other without preferring anything: both signs always equally likely, together at most 3/64 = %.4f (found %.4f)'%(3/64,top))
# 2 ---------------------------------------------------------------------------------------------------------------------------------------------------
K=nul([np.kron(x.T,I)-np.kron(I,x.T) for x in Xc]);print('2. ways to read two things as one change: %d'%K.shape[1]);Sg=K[:,0].reshape(16,16);Sg/=np.sqrt(abs(np.trace(Sg@Sg.conj().T))/16)
ten=[I]+Xc;vs=np.array([(Sg@x).conj().ravel()/4 for x in ten]);vs=vs if np.allclose(vs.T@vs.conj(),P) else None   # the form is S X, and what is made of two things is its conjugate (made exact by the reviewer)
print('   the interaction P is "two things meet, become the one or one of the nine changes, and part again": %s'%(vs is not None))
pr=lambda k:sum(np.outer(vs[j],vs[j].conj()) for j in k);al=pr([0,1,2,9]);fo=pr(range(3,9));res={}
for nm,R in(('the one and the three changes that keep the sign (allowed)',al),('the six changes that turn the sign round (forbidden)',fo),('all ten',P)):
    M=II-2*R;d=dist(M);t12=max(np.linalg.norm(both(t)@M-M@both(t)) for t in T12);t9=max(np.linalg.norm(both(x)@M-M@both(x)) for x in Xc);res[nm]=d;print('   %-62s chance for more matter %.4f, for more opposite %.4f | respects the twelve: %s, the nine: %s'%(nm,d[1],d[-1],t12<1e-9,t9<1e-9))
Ex=sum(np.kron(t,t)/np.trace(t.conj().T@t).real for t in T12);h,z=np.linalg.eigh((Ex+Ex.conj().T)/2);M=z@np.diag(np.exp(1.7j*h))@z.conj().T;print('   the twelve carriers passed to and fro, any strength: chance %.0e'%(dist(M)[1]+dist(M)[-1]));out['parts']=res
# 3 ---------------------------------------------------------------------------------------------------------------------------------------------------
n=2e88;p=dist(W)[1]*2;print('3. needed: 6e-10 more matter, everywhere the same. If each of %.0e first pairs draws its own lot: %.0e, and it changes sign from place to place'%(n,np.sqrt(p/n)));out['lot']=float(np.sqrt(p/n))
# 4 ---------------------------------------------------------------------------------------------------------------------------------------------------
T45=[Xc[a]@Xc[d]/2 for d in range(9) for a in range(d)]+[x/2 for x in Xc];A=np.array(T45);nr=np.einsum('aij,aij->a',A.conj(),A).real;ad=lambda t:np.einsum('zij,bij->zb',A.conj(),np.einsum('ij,bjk->bik',t,A)-np.einsum('bij,jk->bik',A,t)).real/nr[:,None];D=[ad(t) for t in T45];h12=np.linalg.qr(np.array([[np.trace(a.conj().T@t).real/2 for a in T45] for t in T12]).T)[0];J=np.eye(45);Z=np.kron(h12,h12);N9=sum((lambda l:l.T@l)((np.kron(d,J)+np.kron(J,d))@Z) for d in D[-9:]);cnt=lambda N:int((np.linalg.eigvalsh(N)<1e-9*max(1,np.linalg.eigvalsh(N)[-1])).sum());own=[h12.T@ad(t)@h12 for t in T12];o=np.eye(12);N12=sum((lambda l:l.T@l)(np.kron(d,o)+np.kron(o,d)) for d in own);Pj=h12@h12.T/12**.5
print('4. a pair of carriers that prefers nothing: our twelve under all nine changes %d, our twelve among themselves %d. How far the twelve are from preferring nothing: %.2f (all 45: 0)'%(cnt(N9),cnt(N12),sum(np.linalg.norm(d@Pj-Pj@d)**2 for d in D)));out['light']=[cnt(N9),cnt(N12)]
# 5 ---------------------------------------------------------------------------------------------------------------------------------------------------
k0=4/7*106.75*(10.75/106.75)**(4/3);wave=4/7*2*(10.75/106.75)**(4/3);Nn=lambda x,y:3.044+k0*(1-x/4)/16/(1-(1-x/4)/16)+y*wave;print('5. gravity, from "does nothing" to "mixes everything". It takes at most a quarter from the halves without force, and makes waves:')
for x in(0,.25,.5,.75,1):print('   %3.0f in 100: without the waves %.3f, with them %.3f, off by %.1f sigma'%(100*x,Nn(x,0),Nn(x,x),(Nn(x,x)-2.99)/.07))
out['number']=[Nn(0,0),Nn(1,1)]
# 6 ---------------------------------------------------------------------------------------------------------------------------------------------------
dim=[6,2,3,3,1,1];S_=[sum(d*q for d,q in zip(dim,m)) for m in product((0,1),repeat=6) if any(m)];wi=[m for m in product((0,1),repeat=6) if any(m) and m[-1]];print('6. relations that give themselves back under the twelve: %d, without the halves that feel no force %d; with them their share is at least 1/%d. "is itself" on all kinds is one of them, and only that follows from our rule'%(len(S_),len(S_)-len(wi),max(sum(d*q for d,q in zip(dim,m)) for m in wi)))
six=nul([np.kron(t,I)+np.kron(I,t.conj()) for t in T12]);q=np.kron(B,I)-np.kron(I,B.conj());print('   more matter than opposite in one pair, for any mixture of the %d states under the twelve: %.0e'%(six.shape[1],np.linalg.norm(q@six)))
k=2*np.pi*np.fft.fftfreq(32);print('7. in the picture with the ring: speed from %.2f for the longest waves to %.2f for the shortest'%(np.cos(k[1]/2),np.cos(np.pi/2)));json.dump(out,open('two_pairs.json','w'),indent=1)
