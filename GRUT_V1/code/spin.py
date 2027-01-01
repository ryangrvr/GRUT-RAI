"""Is the turning in space the second weak force, or is it what all changes leave alone one look further?   python spin.py"""
import io,contextlib,json,sys
from collections import Counter
import numpy as np
sys.argv=['further.py','32']
with contextlib.redirect_stdout(io.StringIO()):import further as f
X,ten,Qe,J,close,span,null,comb,keep=f.X,f.ten,f.Qe,f.J,f.close,f.span,f.null,f.comb,f.keep;n2=64;E=np.eye(n2);r=np.random.default_rng(2);out={}
com=lambda a,b:abs(a@b-b@a).max()<1e-8;ant=lambda a,b:abs(a@b+b@a).max()<1e-8;nine=list(range(8))+[8]
i=np.linalg.multi_dot([X[k] for k in nine]);print('the nine changes one after the other: square %+.0f, left alone by all nine: %s -> this is the i;  the tenth change turns it round: %s'%((i@i)[0,0],all(com(i,X[k]) for k in nine),ant(i,X[16])))
def mean(m,ch):
    for k in ch:m=(m-X[k]@m@X[k])/2
    return m
def alone(ch):A=[mean(r.normal(size=(n2,n2)),ch) for _ in range(14)];return span(A)
A=alone(nine);S6=span([a@b-b@a for a in A for b in A]);print('left alone by all nine changes: %d numbers; of these can be turned into each other: %d'%(len(A),len(S6)))
R=span([(m-m.T)/2 for m in S6]) if True else 0;R=[m for m in span([(m-m.T) for m in S6]+[1e-14*E])][:3];B=span([(m+m.T) for m in S6])[:3]
# choose three turns with [S1,S2]=S3
s1=R[0]/np.sqrt(-(R[0]@R[0])[0,0])/2;q=R[1]-np.sum(R[1]*s1)/np.sum(s1*s1)*s1;s2=q/np.sqrt(-(q@q)[0,0])/2;s3=s1@s2-s2@s1;Sp=[s1,s2,s3];K=[i@s for s in Sp]
print('2. turns: %d, changes of speed: %d; spin of everything: s(s+1) = %s'%(len(R),len(B),sorted(set(np.round(np.linalg.eigvalsh(-sum(s@s for s in Sp)),6)))))
cy=lambda a,b,c,z:np.allclose(a@b-b@a,z*c);print('   [turn,turn]=turn %s, [turn,speed]=speed %s, [speed,speed]=-turn %s: the turns and speeds of space and time'%(cy(s1,s2,s3,1),cy(s1,K[1],K[2],1),cy(K[0],K[1],s3,-1)));out['found']=[len(A),len(S6),len(R),len(B)]
G=close(ten+[X[0],X[1],X[8]]);print('1. (idea 2) turns and speeds leave all %d carriers alone: %s; the sign: %s'%(len(G),all(com(a,g) for a in Sp+K for g in G),all(com(a,J) for a in Sp+K)))
col=close([a@b-b@a for a in ten for b in ten]);sub=close([a@b-b@a for a in G for b in G]);weak=comb(sub,np.array([np.concatenate([(m@q-q@m).ravel() for q in col]) for m in sub]).T);Gm=X[0]@X[1]@X[8];H=Gm if (Gm@Gm)[0,0]>0 else J@Gm;P=[(E+s*H)/2 for s in(1,-1)]
WL,WR=[comb(weak,np.array([(m@p).ravel() for m in weak]).T) for p in(P[1],P[0])]
print('   (idea 1) the second weak force: leaves electricity alone: %s; spin of the half that stays / moves: %s / %s'%(all(com(m,Qe) for m in WR),'has two states' if np.linalg.matrix_rank(WR[0],tol=1e-8)==32 else '?','none' if all(abs(m@P[0]).max()<1e-9 for m in WR) else 'some'))
neu=null(np.vstack([Qe]+col));e=P[1]@(r.normal(size=len(neu))@neu);e/=np.linalg.norm(e);N=keep(G,e);print('4. a state that stays the same leaves %d carriers'%len(N));out['left']=len(N)
C2=-sum(m@m for m in col);w2=-sum(m@m for m in WL);M=w2*1.7+C2*3.1+(-J@Qe)*.77;ev,U=np.linalg.eigh((M+M.T)/2);T=Counter(('moves' if q@w2@q>1e-6 else 'stays','triple' if q@C2@q>1e-6 else 'single',round(float(q@(-J@Qe)@q),2)+0.) for q in U.T);print('   matter, number of states of each kind (colors x spin):',{a:b//2 for a,b in sorted(T.items())})
print('3. measured against our sign, speed = sign x turn on the half that moves: %s, and minus that on the half that stays: %s'%(all(np.allclose(k@P[0],J@s@P[0]) for k,s in zip(K,Sp)) or all(np.allclose(k@P[0],-J@s@P[0]) for k,s in zip(K,Sp)),all(np.allclose((k@P[0]),z*J@s@P[0]) and np.allclose(k@P[1],-z*J@s@P[1]) for k,s in zip(K,Sp) for z in [1 if np.allclose(K[0]@P[0],J@s1@P[0]) else -1])))
# ---- facts: what a state says about space ---------------------------------------------------------------------------------------------------------
B2=[2*k for k in K];four=lambda v:np.array([v@v]+[v@b@v for b in B2]);iv=lambda x:x[0]**2-(x[1:]**2).sum();from scipy.linalg import expm
v=r.normal(size=n2);a=four(v);g=expm(.7*K[0]+.4*K[1]+1.1*s3);h=expm(sum(r.normal()*m for m in N));print('a state gives four numbers with t^2-x^2-y^2-z^2 = %.3f; after a change of speed %.3f; the twelve carriers change nothing in them: %s'%(iv(a),iv(four(g@v)),np.allclose(four(h@v),a)));lo=min(iv(four(r.normal(size=n2))) for _ in range(20000));print('   never negative, in 20000 tries: %.3f'%lo)
one=[];Ck=C2+0;z=neu;zz=e.copy();print('   a single kind of matter with one spin: %.0e, on the edge, like light'%abs(iv(four(zz))))
# ---- the Higgs relation: which links between the halves respect space? ------------------------------------------------------------------------------
par=np.diag([(-1.)**((k>>3)&1) for k in range(32)]*2);print('"inside or outside": kept by the eight inner changes %s, turned by the outer one %s, turns the i round: %s'%(all(com(par,X[k]) for k in range(8)),ant(par,X[8]),ant(par,i)))
D=np.zeros((4096,4096));I=E
for a in [X[k] for k in range(8)]+Sp+K:t=a.T;D+=np.kron(t.T@t,I)+np.kron(I,t.T@t)+np.kron(t.T,t)+np.kron(t,t.T)      # M with a^T M + M a = 0 , M as a 4096-vector
w,Y=np.linalg.eigh(D);Ms=Y[:,w<1e-7*w[-1]].T.reshape(-1,n2,n2);print('mass links that belong to "inside or outside" and respect space: %d; exchange of the two gives %s'%(len(Ms),'a minus' if all(np.allclose(m,-m.T) for m in Ms) else 'a plus' if all(np.allclose(m,m.T) for m in Ms) else 'neither'));out['links']=[len(Ms),bool(all(np.allclose(m,-m.T) for m in Ms))]
Mo=Ms[0]
# ---- the tenth ----------------------------------------------------------------------------------------------------------------------------------------
T10=X[16];print('the tenth change: leaves the turns alone %s, the changes of speed %s, the i %s'%(all(com(T10,s) for s in Sp),all(com(T10,k) for k in K),com(T10,i)));A10=alone(nine+[16]);print('with it only %d numbers are left alone'%len(A10));out['tenth']=len(A10);json.dump(out,open('spin.json','w'),indent=1)
