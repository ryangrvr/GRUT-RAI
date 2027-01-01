"""What is at a place? The real structure with 64 parts (128 numbers), nothing abstract.   python mirror.py"""
import io,contextlib,json
from collections import Counter
import numpy as np
from scipy.linalg import expm,sqrtm
from islands_table import table
with contextlib.redirect_stdout(io.StringIO()):import charges as c
r=np.random.default_rng(3);out={};n=64;N=128;S=table(n);k=np.arange(n);X={}
for a in list(range(9))+[16]:l=np.zeros((n,n));l[a^k,k]=S[a];X[a]=np.block([[np.zeros((n,n)),-l.T],[l,np.zeros((n,n))]])
E=np.eye(N);nine=range(9);com=lambda a,b:abs(a@b-b@a).max()<1e-7;i=np.linalg.multi_dot([X[q] for q in nine]);J=np.linalg.multi_dot([X[q] for q in range(2,8)])
def span(L):A=np.array([m.ravel() for m in L]);w,U=np.linalg.eigh(A@A.T);q=w>1e-9*w[-1];return [v.reshape(L[0].shape) for v in (U[:,q]/np.sqrt(w[q])).T@A]
def close(L):
    L=span(L)
    while True:
        T=span(L+[a@b-b@a for z,a in enumerate(L) for b in L[:z]])
        if len(T)==len(L):return T
        L=T
def null(R):w,v=np.linalg.eigh(R.T@R);return v[:,w<1e-8*max(1,w[-1])].T
def mean(m):
    for q in nine:m=(m-X[q]@m@X[q])/2
    return m
A=span([mean(r.normal(size=(N,N))) for _ in range(40)]);eta=np.diag(np.tile(1-2.*((k>>5)&1),2));par=np.diag(np.tile(1-2.*((k>>3)&1),2));pick=lambda cond:[sum(x*a for x,a in zip(q,A)) for q in null(np.array([np.concatenate([np.ravel(z) for z in cond(a)]) for a in A]).T)]
# the ten ways of carrying, forces, one unchanged state
Y=[np.block([[np.zeros((8,8)),-m.T],[m,np.zeros((8,8))]]) for m in np.transpose(c.M,(0,2,1))];pr=[(a,b) for a in range(8) for b in range(a)];Bq=np.array([(Y[a]@Y[b]).ravel() for a,b in pr]).T
def lift(t):m=np.block([[t[1],np.zeros((8,8))],[np.zeros((8,8)),t[2]]]);s=np.linalg.lstsq(Bq,m.ravel(),rcond=None)[0];assert abs(Bq@s-m.ravel()).max()<1e-8;return sum(p*X[a]@X[b] for p,(a,b) in zip(s,pr))
ten=[lift(t) for t in c.g];Qe=lift([sum(p*t[j] for p,t in zip(np.linalg.lstsq(c.W.T,c.q,rcond=None)[0]@c.ce,c.g)) for j in range(3)]);G=close(ten+[X[0],X[1],X[8]]);col=close([a@b-b@a for a in ten for b in ten]);sub=close([a@b-b@a for a in G for b in G]);pk=lambda L,R:[sum(x*m for x,m in zip(q,L)) for q in null(np.array(R).T)];wk=pk(sub,[np.concatenate([(m@q-q@m).ravel() for q in col]) for m in sub]);Gm=X[0]@X[1]@X[8];H=Gm if (Gm@Gm)[0,0]>0 else J@Gm;Pm,Ps=(E+H)/2,(E-H)/2;WL=pk(wk,[(m@Ps).ravel() for m in wk]);print('carriers %d, of them weak on the moving half %d'%(len(G),len(WL)))
# ---- a place, inside the real structure -------------------------------------------------------------------------------------------------------------------------
off=pick(lambda a:[a-a.T,a@eta+eta@a]);print('ways in which the outside can fit to the inside:',len(off),'numbers before they are made to fit')
def place():
    b=sum(x*m for x,m in zip(r.normal(size=len(off)),off));w,V=np.linalg.eigh(b@b);return b@(V/np.sqrt(w))@V.T
R=place();p=(E+R)/2;print('1. a place: R R = 1 %s, as much inside as outside %s, left alone by all carriers %s; room at a place %d of %d numbers'%(np.allclose(R@R,E),np.allclose(p@eta@p,0),all(com(p,g) for g in G),round(np.trace(p)),N))
so=pick(lambda a:[a.T@eta+eta@a,a@X[16]-X[16]@a,(E-p)@a@p]);sk=span([m-m.T for m in so]);Tn=[m for m in so]
C2=-sum(m@m for m in col);w2=-sum(m@m for m in WL);B=np.linalg.svd(p)[0][:,:64];M=B.T@(w2*1.7+C2*3.1+(-J@Qe)*.77)@B;ev,U=np.linalg.eigh((M+M.T)/2);U=B@U;T=Counter(('moves' if q@w2@q>1e-6 else 'stays','triple' if q@C2@q>1e-6 else 'single',round(float(q@(-J@Qe)@q),2)+0.) for q in U.T);print('   states of each kind there (colors x states):',{a:b//2 for a,b in sorted(T.items())});out['kinds']={str(a):b//2 for a,b in T.items()}
# how it turns: at a place split the six into turns and speeds with the inner product of the place itself
def six(P):                                                     # generators as they act on the image of P, traceless part
    Bp=np.linalg.svd(P)[0][:,:int(round(np.trace(P)))];return Bp,[Bp.T@g@Bp for g in so]
def hand(P):                                                    # the six acting on P: rank 3 over i if speeds are +-i times turns; sign from [a,b]=... with common labels
    Bp,g=six(P);ii=Bp.T@i@Bp;return Bp,g,ii
B1,g1,i1=hand(p);p2=(E-R)/2;B2,g2,i2=hand(p2);f=np.array([1.3,-.4,.8,.2,-1.1,.6]);tr=lambda g,ii:complex(np.trace(expm(sum(x*m for x,m in zip(f,g)))),-np.trace(expm(sum(x*m for x,m in zip(f,g)))@ii))/len(ii)
t1,t2=tr(g1,i1),tr(g2,i2);print('   turning at the place: %s; the other two numbers: %s -> they are the mirror image: %s; of one kind only at the place: %s'%(np.round(t1,4),np.round(t2,4),np.isclose(t1,np.conj(t2)) and not np.isclose(t1,t2),np.linalg.matrix_rank(np.array([m.ravel() for m in g1]+[(i1@m).ravel() for m in g1]),tol=1e-8)==6))
j1=B1.T@J@B1;h1=B1.T@H@B1;print('3. the i against our sign at the place: %+.0f on the half that moves, %+.0f on the half that stays -> they turn in opposite ways: %s'%(np.trace(-i1@j1@(np.eye(64)+h1)/2)/32,np.trace(-i1@j1@(np.eye(64)-h1)/2)/32,np.allclose(-i1@j1,h1) or np.allclose(-i1@j1,-h1)))
al=pick(lambda a:[a.T@eta+eta@a,a@X[16]-X[16]@a]);Js=pick(lambda q:[par@a.T@par@q+q@a for a in al]);Ms=[par@q for q in Js];m1=B1.T@Ms[0]@B1;sv=np.linalg.svd(m1,compute_uv=False);print('   relations that can give mass and respect all of space: %d; minus on exchange %s; at the place they tie everything there: rank %d of 64; leads from one half to the other: %s'%(len(Ms),all(np.allclose(m,-m.T) for m in Ms),(sv>1e-6*sv.max()).sum(),np.allclose(h1.T@m1@h1,-m1)));out['mass']=[len(Ms),int((sv>1e-6*sv.max()).sum())]
u9=pk(G,[np.concatenate([(m.T@Ms[0]+Ms[0]@m).ravel()]) for m in G]);print('   carriers that leave it alone, before the unchanged state is counted:',len(u9))
json.dump(out,open('mirror.json','w'),indent=1)
