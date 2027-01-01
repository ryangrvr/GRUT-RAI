"""Which laws can be written if nothing is given from outside?   python gravity_law.py"""
import itertools,json
import numpy as np
from itertools import permutations
out={};eta=np.diag([1.,-1,-1,-1]);eps=np.zeros((4,)*4)
for p in permutations(range(4)):eps[p]=np.linalg.det(np.eye(4)[list(p)])
pr=list(itertools.combinations(range(4),2));gen=[]
for a,b in pr:m=np.zeros((4,4));m[a,b]=1;m[b,a]=-1;gen.append(m@eta)                        # turns and speeds on (t,x,y,z)
V=gen;L2=[np.array([[ (g@M+M@g.T)[c,d] for (c,d) in pr] for M in [np.outer(np.eye(4)[a],np.eye(4)[b])-np.outer(np.eye(4)[b],np.eye(4)[a]) for a,b in pr]]).T for g in gen]
def inv(*reps):                                                  # number of things in a product that all six leave alone
    d=[len(r[0]) for r in reps];R=[]
    for q in range(6):
        t=np.zeros((int(np.prod(d)),)*2)
        for z,r in enumerate(reps):t+=np.kron(np.kron(np.eye(int(np.prod(d[:z]))),r[q]),np.eye(int(np.prod(d[z+1:]))))
        R.append(t)
    w=np.linalg.svd(np.vstack(R),compute_uv=False);return int((w<1e-9).sum())
c={'step^4':1 if abs(sum(np.trace(g) for g in gen))<1e-9 else 0,'step^2 x turning':inv(L2,L2),'turning^2':inv(L2,L2),'(change of step)^2':inv(V,V),'change of step x step^2':inv(V,L2)}
print('laws without a measure from outside (each needs four directions in all):',c);out['terms']=c
# ---- small ripples of  step^2 x turning  around empty space -----------------------------------------------------------------------------------
om=[(a,b,m) for a,b in pr for m in range(4)]
def Om(z):o=np.zeros((4,4,4));a,b,m=om[z];o[a,b,m]=1;o[b,a,m]=-1;return o
O=[Om(z) for z in range(24)];D=np.zeros((24,24));dl=np.eye(4)
ee=np.einsum('abcd,mnrs,am,bn->cdrs',eps,eps,dl,dl)
for x in range(24):
    for y in range(24):D[x,y]=np.einsum('cdrs,cer,ef,fds->',ee,O[x],eta,O[y])
D=D+D.T;eb=2*np.einsum('abcd,mnrs,bn->acdmrs',eps,eps,dl);C=np.array([np.einsum('acdmrs,cds->amr',eb,o) for o in O])   # [w][a,m,r]
def ker(k):kl=k;B=np.array([(1j*np.einsum('amr,r->am',c_,kl)).ravel() for c_ in C]).T;return -B@np.linalg.inv(D)@B.conj().T        # 16 x 16 for the step; k with lower index
k=np.array([1.3,.4,-.7,.9]);kz=np.array([1.,0,0,1.]);nul=lambda M:int((np.linalg.svd(M,compute_uv=False)<1e-9).sum());g=nul(ker(k));print('ripples: without meaning (other names for the same) %d; at the speed of light %d more -> kinds of waves: %d'%(g,nul(ker(kz))-g,nul(ker(kz))-g));out['waves']=nul(ker(kz))-g
rot=np.zeros((4,4));rot[1,2]=-1;rot[2,1]=1;Rr=np.kron(rot,np.eye(4))+np.kron(np.eye(4),rot);u,s,v=np.linalg.svd(ker(kz));N0=v[s<1e-9].conj().T;ev=np.linalg.eigvals(np.linalg.pinv(N0)@Rr@N0);u2,s2,v2=np.linalg.svd(ker(kz*1.0+1e-7*np.array([0,.3,.2,.1])));print('   how often they turn once around the direction of travel: %d of them twice'%int(sum(abs(abs(ev.imag)-2)<1e-6)))
def static(q):M=ker(np.array([0,q,0,0]));s_=np.zeros(16);s_[0]=1;t=np.linalg.pinv(M,rcond=1e-10)@s_;t=t.reshape(4,4);return M,t
M,t=static(1.);M2,t2=static(2.);h=lambda t:np.array([[ (t[a,b]*eta[a,a]+t[b,a]*eta[b,b]) for b in range(4)] for a in range(4)]).real
# take the gauge in which the space part is the same in all directions: use h00 and the gauge-free combination
def pot(q):                                                     # solve for step = diag(A,B,B,B)
    M=ker(np.array([0,q,0,0]));a=np.zeros(16);a[0]=1;b=np.zeros(16);b[[5,10,15]]=1;s_=np.zeros(16);s_[0]=1;x=np.linalg.lstsq(np.array([M@a,M@b]).T,s_.astype(complex),rcond=None);return x[0].real,np.linalg.norm(np.array([M@a,M@b]).T@x[0]-s_)
(A1,B1),e1=pot(1.);(A2,B2),_=pot(2.);print('a mass at rest: solved to %.0e; pull falls with the square of the wave number: %.3f (1/4) -> one over the distance; bending of light against the pull on slow matter: %.3f'%(e1,A2/A1,(A1-B1)/A1));out['bending']=float((A1-B1)/A1)
# sign, done properly: L = (z/2) step* ker step - (mass) x (time step), with z = +1 or -1 the sign of the strength
tt=np.zeros(16);tt[5]=1;tt[10]=-1;w1=(tt@ker(np.array([1.,0,0,0]))@tt).real
for z in(1,-1):
    en=z*w1;th=z*A1                                              # from  z ker step = mass  follows  step = z A mass
    print('strength with sign %+d: a wave that swings has %s energy; near a mass clocks run %s -> %s'%(z,'positive' if en>0 else 'negative','slower' if th<0 else 'faster','it attracts' if th<0 else 'it repels'));out['sign %d'%z]=[bool(en>0),bool(th<0)]
json.dump(out,open('gravity_law.json','w'),indent=1)
