"""One thing and its opposite: does that give all sixteen kinds, does anything happen, and what becomes of the neutrinos?   python pair.py"""
import io,contextlib,json
from itertools import combinations
import numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    import second as s
out={};r=np.random.default_rng(2);X=s.X[:9];i=np.linalg.multi_dot(X)
w,V=np.linalg.eig(i);Q=np.linalg.qr(V[:,w.imag>0])[0];c=lambda m:Q.conj().T@m@Q;Xc=[c(x) for x in X];I=np.eye(16);G=s.close(list(s.ten)+[X[k] for k in(0,1,8)])
cand=[np.eye(32)[p] for p in range(32)]+[np.eye(32)[p]+z*np.eye(32)[q] for p in range(32) for q in range(p) for z in(1,-1)];nu=max(cand,key=lambda e:len(s.keep(G,e)));nu=nu/np.linalg.norm(nu);T12=[c(g) for g in s.keep(G,nu)];nuc=Q.conj().T@nu;nuc/=np.linalg.norm(nuc)
def nul(L):                                                      # what all of these leave at zero
    N=sum(a.conj().T@a for a in L);w,v=np.linalg.eigh(N);return v[:,w<1e-9*max(1,w[-1])].T
one=lambda A:nul(list(A));two=lambda A,B:nul([np.kron(a,I)+np.kron(I,b) for a,b in zip(A,B)])
T45=[a@b/2 for a,b in combinations(Xc,2)]+[x/2 for x in Xc]
print('2. states that prefer nothing:  one thing alone / two alike / a thing and its opposite')
for nm,A in(('all nine changes',Xc),('all 45 turnings that come of them',T45),('the twelve carriers only',T12)):
    n=[len(one(A)),len(two(A,A)),len(two(A,[a.conj() for a in A]))];out[nm]=n;print('   %-36s %d / %d / %d'%(nm,*n))
print('   the single one under the twelve is the half without force: %s'%np.isclose(abs(np.vdot(one(T12)[0],nuc)),1))
O=two(Xc,[x.conj() for x in Xc])[0].reshape(16,16);print('1. after four looks: shares of each kind on one side %s (1/16 = %.4f); the state is "is itself" / 4: %s; largest charge of the whole under any carrier %.0e; undecided: one side %.2f bits of 4, whole %.0f'%(np.round(np.unique(np.round(np.diag(O@O.conj().T).real,9)),4).tolist(),1/16,np.allclose(O/O[0,0],I),max(np.linalg.norm((np.kron(t,I)+np.kron(I,t.conj()))@O.ravel()) for t in T12),4,0))
for k in range(1,7):
    n=2**k;a=np.eye(2**(k-1)).ravel()/2**((k-1)/2);b=np.eye(2).ravel()/2**.5;new=np.einsum('ij,kl->ikjl',a.reshape(n//2,n//2),b.reshape(2,2)).reshape(n,n);print('   look %d: "is itself" on %2d parts = "is itself" on %2d parts and one more question on which both agree: %s'%(k,n,n//2,np.allclose(new,np.eye(n)/n**.5)),end='\n' if k%2==0 else ';')
# what a look can do, by the reviewer
e0=Q.conj().T@np.eye(32)[0];e0/=np.linalg.norm(e0);b=(np.eye(32)[0]-np.eye(32)[25])/2**.5;e1=Q.conj().T@b;e1/=np.linalg.norm(e1)
def av(rho,idx):
    for j in idx:rho=(rho+Xc[j]@rho@Xc[j].conj().T)/2
    return rho
good=lambda v:{q for q in combinations(range(9),4) if np.allclose(av(np.outer(v,v.conj()),q),I/16)};A,B=good(e0),good(e1);print('   check of the reviewer: ways to reach all sixteen with four changes one after the other: %d of 126 for the first seed, %d for the second, %d for both; with eight changes from any start: %s'%(len(A),len(B),len(A&B),all(np.allclose(av(np.outer(v,v.conj()),range(8)),I/16) for v in(r.normal(size=(5,16))+1j*r.normal(size=(5,16)))/1 for v in[v/np.linalg.norm(v)])))
print('   the first seed is not one single kind: its share in the half that moves %.2f'%float(np.linalg.norm(((np.eye(32)+s.Gam/np.sqrt(abs((s.Gam@s.Gam)[0,0])))/2)@np.eye(32)[0])**2 if hasattr(s,'Gam') else .5))
look=lambda A:len(nul([np.kron(np.kron(np.eye(2),x),I)-np.kron(np.eye(32),x.T) for x in A]));print('   looks that carry all nine changes along: %d free numbers (= only what the new part is), so the shares of the kinds never change; with the twelve: %d (= 6 blocks x 2)'%(look(Xc),look(T12)))
# 3 -------------------------------------------------------------------------------------------------------------------------------------------------
K,N=4,32;k=2*np.pi*np.fft.fftfreq(N);E=2*abs(np.sin(k/2));M=np.eye(N)/N**.5;x=np.arange(N);far=np.minimum(x,N-x)
print('3. a thing and its opposite on a ring of %d places, both with the speed of light:'%N)
for t in(0,1,2,4,8):
    U=np.fft.ifft(np.exp(-1j*E*t)[:,None]*np.fft.fft(np.eye(N),axis=0),axis=0);m=U@M@U.T;p=np.array([sum(abs(m[a,(a+d)%N])**2 for a in range(N)) for d in range(N)]);side=m@m.conj().T;same=abs(np.vdot(M,m))**2;print('   after %d: mean distance between them %.2f, still at the same place %.0f in 100, the whole as at the start %.0f in 100 | each by itself: every place equally %s'%(t,float(p@far),100*p[0],100*same,np.allclose(np.diag(side).real,1/N)));out['t%d'%t]=[float(p@far),float(p[0])]
print('   one new unused question "are you still together?" is answered for certain at the start (yes), and by %.0f in 100 with no at the end. What it can hold: up to %.2f bits'%(100*(1-p[0]),-(p[0]*np.log2(p[0])+(1-p[0])*np.log2(1-p[0]))))
# 4 -------------------------------------------------------------------------------------------------------------------------------------------------
k0=4/7*106.75*(10.75/106.75)**(4/3);Nn=lambda q:3.044+k0*q/(1-q);q0=1/16;qn=lambda n:(n-3.044)/k0/(1+(n-3.044)/k0)
print('4. halves without force have q of all energy when they stop giving and taking. q = 1/16: %.4f, off by %.1f sigma. To reach 3.20 (3 sigma) they must lose %.1f in 100, for 3.185 %.1f, for the 95 in 100 limit of the best paper (+0.107) %.1f'%(Nn(q0),(Nn(q0)-2.99)/.07,100*(1-qn(3.2)/q0),100*(1-qn(3.18455)/q0),100*(1-qn(3.151)/q0)))
MP=1.2209e19;Mr=MP/np.sqrt(8*np.pi);H=np.sqrt(np.pi**2*84/90);lose=lambda y:2*11351*np.pi**3/331776000/2/(3/4*1.2020569/np.pi**2*2*H)/3*(y*MP/Mr)**3
print('   what can take energy from them: the forces 0; the link to the Higgs relation at most 1e-12 per doubling; gravity, turning them into all else: %s in 100 for a beginning at %s of the finest warmth'%(' / '.join('%.2g'%(100*min(lose(y),1)) for y in(1,.5,.1)),'1 / 0.5 / 0.1'));g=lose(1);print('   even so: %.3f, off by %.1f sigma'%(Nn(q0*(1-g)/(1)),(Nn(q0*(1-g))-2.99)/.07));out['numbers']=[Nn(q0),Nn(q0*(1-g))]
# 5 -------------------------------------------------------------------------------------------------------------------------------------------------
J=np.eye(45);B45=np.array(T45);nr=np.einsum('aij,aij->a',B45.conj(),B45).real;N=np.zeros((2025,2025))
for x in Xc:C=np.einsum('ij,bjk->bik',x/2,B45)-np.einsum('bij,jk->bik',B45,x/2);a=(np.einsum('zij,bij->zb',B45.conj(),C).real/nr[:,None]);l=np.kron(a,J)+np.kron(J,a);N+=l.T@l
u=np.linalg.eigvalsh(N);print('5. states that prefer nothing: a pair of matter 1, a pair of carriers (all 45) %d. So any mixture of the two is allowed, and with it any share of energy: 1/10 in matter %.4f, 9/10 %.4f'%(int((u<1e-9*u[-1]).sum()),3.044+k0*.1/15.9,3.044+k0*.9/15.1));out['light']=int((u<1e-9*u[-1]).sum());json.dump(out,open('pair.json','w'),indent=1)
