"""Is the outside (the second eight of the sixteen) the second half of matter?   python second.py
States: before and after, each with 16 parts (inside 8, outside 8): 32 numbers. Changes act by the rule of the sixteen: after = change x before."""
import io,contextlib,json
from collections import Counter
import numpy as np
from signed_tables import A8,double
with contextlib.redirect_stdout(io.StringIO()):
    import charges as c
D=double(A8);out={};n=16;L=[D[i].T for i in range(n)];O=np.zeros((n,n));X=[np.block([[O,-l.T],[l,O]]) for l in L];C=np.diag([1.]+[-1]*7);bd=lambda *m:np.block([[m[i] if i==j else np.zeros((len(m[i]),len(m[j]))) for j in range(len(m))] for i in range(len(m))])
def span(S):u,s,v=np.linalg.svd(np.array([m.ravel() for m in S]),full_matrices=False);return [w.reshape(S[0].shape) for w in v[s>1e-9*s[0]]]
def close(S):
    S=span(S)
    while True:
        T=span(S+[a@b-b@a for i,a in enumerate(S) for b in S[:i]])
        if len(T)==len(S):return T
        S=T
def null(R):w,v=np.linalg.eigh(R.T@R);return v[:,w<1e-9*max(1,w[-1])].T
comb=lambda G,R:[sum(p*m for p,m in zip(v,G)) for v in null(R)]
keep=lambda G,e:comb(G,np.array([m@e for m in G]).T);commuting=lambda G,A:comb(G,np.array([(m@A-A@m).ravel() for m in G]).T);com=lambda a,b:abs(a@b-b@a).max()<1e-9;anti=lambda a,b:abs(a@b+b@a).max()<1e-9
# ---- 4 first: which changes never give nothing on all sixteen? ------------------------------------------------------------------------------
R=np.vstack([np.array([(L[a].T@L[8+b]+L[8+b].T@L[a]).ravel() for b in range(8)]).T for a in range(8)]);Nb=null(R);print('4. outer changes that can be added to all inner ones so that something x something is never nothing: %d; it is'%len(Nb),np.round(np.abs(Nb),3).tolist());out['added']=len(Nb)
nine=list(range(8))+[8];r=np.random.default_rng(0);print('   sizes fit for these nine on all sixteen: %.0e;  an outer triple with an inner triple can give nothing: smallest size %.0e'%(max(abs(np.linalg.norm(sum(q*L[i] for q,i in zip(z,nine))@x)-np.linalg.norm(z)*np.linalg.norm(x)) for z,x in ((r.normal(size=9),r.normal(size=16)) for _ in range(200))),min(np.linalg.svd(L[i]+s*L[8+j],compute_uv=False)[-1] for i in range(1,8) for j in range(1,8) for s in(1,-1))))
G45=close([X[i] for i in nine]);print('   all nine as carriers would close at %d'%len(G45));out['all']=len(G45)
# ---- 1. the ten ways of carrying, on the outside: read off from 'inner change x outer before = outer after' ----------------------------------------
def outer(t):                                                   # Q (before) and R (after) with R(a.d) = S(a).d + a.Q(d)
    I=[(i,j) for i in range(8) for j in range(i)];B=[np.zeros((8,8)) for _ in I]
    for b,(i,j) in zip(B,I):b[i,j]=1;b[j,i]=-1
    M=D[:8,8:,8:];A=np.concatenate([np.array([-np.einsum('zj,azk->ajk',b,M).ravel() for b in B]),np.array([np.einsum('kz,ajz->ajk',b,M).ravel() for b in B])]).T;y=np.einsum('za,zjk->ajk',t[0],M).ravel();s,res,rk,_=np.linalg.lstsq(A,y,rcond=None);assert np.abs(A@s-y).max()<1e-9 and rk==56;return sum(p*b for p,b in zip(s[:28],B)),sum(p*b for p,b in zip(s[28:],B))
ten=[];chk=0
for t in c.g:Q,Rr=outer(t);ten.append(bd(t[1],Q,t[2],Rr));chk=max(chk,abs(Q-C@t[2]@C).max(),abs(Rr-C@t[1]@C).max())
print('1. all ten can be carried on to the outside; there before = mirrored inner after, after = mirrored inner before: %.0e'%chk)
def op(s):v=np.linalg.lstsq(c.W.T,s,rcond=None)[0]@c.ce;return sum(p*k for p,k in zip(v,ten))
Qe,b=op(c.q),op(c.b)/1.;u=L[1];J16=bd(u,u);par=np.diag(([1.]*8+[-1.]*8)*2);Jm=J16@par;slot={'inside before':0,'outside before':8,'inside after':16,'outside after':24}
for nm,J in(('sign = "times u"',J16),('sign seen through the mirror',Jm)):
    print('   %-29s'%nm,'; '.join('%s %+.2f %+.2f'%(k,*(-(J@Qe)[i,i] for i in(s,s+2))) for k,s in slot.items()));out[nm]={k:[float(-(J@Qe)[i,i]) for i in(s,s+2)] for k,s in slot.items()}
six=np.linalg.multi_dot([X[i] for i in range(2,8)]);print('   the six triple changes, one after the other, give: inside the sign %s; on all sixteen "times u" %s, the mirrored sign %s;  the ten leave the outer change alone: %s'%(any(np.allclose((six@bd(np.eye(8),O[:8,:8],np.eye(8),O[:8,:8])),s*J16@bd(np.eye(8),O[:8,:8],np.eye(8),O[:8,:8])) for s in(1,-1)),any(np.allclose(six,s*J16) for s in(1,-1)),any(np.allclose(six,s*Jm) for s in(1,-1)),all(com(k,X[8]) for k in ten)))
print('   which changes keep the sign (single 1, u | six | outer one):',{nm:[all(com(X[i],J) for i in g) for g in((0,1),range(2,8),(8,))] for nm,J in(('times u',J16),('mirror',Jm))})
# ---- 3. the forces --------------------------------------------------------------------------------------------------------------------------------------
def report(nm,G):
    st=np.eye(32);w=[]
    # best single state to stay unchanged, among all neutral colourless ones
    neu=null(np.vstack([Qe]+[g for g in close([a@b_-b_@a for a in ten for b_ in ten])]));best=0
    for k in range(200):
        v=r.normal(size=len(neu))@neu if k else neu[0];v/=np.linalg.norm(v);w.append(len(keep(G,v)))
    return Counter(w),neu
for nm,g in(('the two inner singles only',(0,1)),('all that keep the mirrored sign',(0,1,8))):
    G=close(ten+[X[i] for i in g]);w,neu=report(nm,G);print('3. %-32s %d carriers; an unchanged state taken at random leaves %s'%(nm,len(G),dict(w)));out[nm]=[len(G),{str(k):v for k,v in w.items()}]
der=close([a@b_-b_@a for a in G for b_ in G]);col=close([a@b_-b_@a for a in ten for b_ in ten]);weak=[m for m in comb(der,np.array([np.concatenate([(m@k-k@m).ravel() for k in col]) for m in der]).T)];print('   the forces: color %d, others among themselves %d, single charges %d'%(len(col),len(weak),len(G)-len(der)))
Ga=X[0]@X[1]@X[8]                                                  # turns the four directions 1, u, outer one and "none" over
Gam=Ga/np.linalg.norm(Ga)*32**.5;s2=Gam@Gam;print('   the product of the three single changes: square %+.0f; keeps the sign: %s; exchanges inside and outside: %s'%(s2[0,0],com(Gam,Jm),anti(Gam,par)))
H=Gam if s2[0,0]>0 else Jm@Gam;P=[(np.eye(32)+s*H)/2 for s in(1,-1)];h=[comb(weak,np.array([(m@p).ravel() for m in weak]).T) for p in P];print('   halves of %s; carriers that act on the one only: %d, on the other only: %d'%([int(round(np.trace(p))) for p in P],len(h[1]),len(h[0])))
e=P[1]@neu[0] if np.linalg.norm(P[1]@neu[0])>1e-6 else P[1]@neu[1];e/=np.linalg.norm(e);N=keep(G,e);print('   unchanged state wholly in one half: %d carriers are left'%len(N));out['left']=len(N)
W=[m for m in comb(N,np.array([(m@P[1]).ravel() for m in N]).T)];print('   of them act only on the other half: %d;  share of an inner state in each half: %.2f'%(len(W),np.linalg.norm(P[0]@np.eye(32)[0])**2))
nd=close([a@b_-b_@a for a in N for b_ in N]);y=[m for m in comb(N,np.array([np.concatenate([(m@k-k@m).ravel() for k in N]) for m in N]).T)][0]
def table(Y,Pj):                                                # joint values of y and Q on a half, by colour
    c2=-sum(k@k for k in span(col));V=np.linalg.svd(Pj)[0][:,:int(round(np.trace(Pj)))];M=V.T@(c2*7+(-Jm@Y)*1.234+(-Jm@Qe)*.777)@V;ev,U=np.linalg.eigh((M+M.T)/2);U=V@U;return Counter((('triple' if q@c2@q>1e-6 else 'single'),round(float(q@(-Jm@Y)@q),9)+0.,round(float(q@(-Jm@Qe)@q),9)+0.) for q in U.T)
T=[table(y,p) for p in P];p_=P[1];y=y*(np.sum((p_@Qe@p_)*(p_@y@p_))/np.sum((p_@y@p_)**2));T=[table(y,p) for p in P]
for nm,t in zip(('the half that moves','the half that stays'),T):print('   %-20s (color, y, electric): number'%nm,{(k[0],round(k[1],3)+0.,round(k[2],3)+0.):v//2 for k,v in sorted(t.items())})
cnt=[(k[1],v/2,s) for s,t in zip((1,-1),T) for k,v in t.items()];print('   quantum consistency: sum y %.0e, sum y^3 %.0e, weak %.0e'%(sum(a*m*s for a,m,s in cnt),sum(a**3*m*s for a,m,s in cnt),sum(k[1]*v for k,v in T[0].items())))
# ---- 2. the relation ----------------------------------------------------------------------------------------------------------------------------------------
print('2. the difference "inside or outside" leads from one half to the other: %s; the ten keep it: %s'%(anti(par,H),all(com(par,k) for k in ten)));V=span([P[0]@par@P[1]+P[1]@par@P[0]])
while True:
    U=span(V+[g@m-m@g for g in N for m in V])
    if len(U)==len(V):break
    V=U
ad=lambda q:np.array([[np.sum(p*(q@w-w@q)) for w in V] for p in V]);print('   carried around by the twelve: %d numbers; electric charges %s, y %s'%(len(V),sorted({round(abs(z),3) for z in np.linalg.eigvals(ad(Qe)).imag}),sorted({round(abs(z),3) for z in np.linalg.eigvals(ad(y)).imag})));m9=commuting(N,par);print('   carriers that leave it alone, so without mass: %d'%len(m9));out['relation']=len(V);out['massless']=len(m9)
# ---- 5. the neutrino ----------------------------------------------------------------------------------------------------------------------------------------
B=op(c.b);Sb=[sum(p*t[0] for p,t in zip(np.linalg.lstsq(c.W.T,c.b,rcond=None)[0]@c.ce,c.g))][0];rule=max(abs(B@X[i]-X[i]@B-sum(Sb[k,i]*X[k] for k in range(8))).max() for i in range(8));print('5. quarks minus electrons kept by: the rule with inner changes %s, with the outer one %s, the twelve %s, the sign %s, the relation %s'%(rule<1e-9,com(B,X[8]),all(com(B,g) for g in N),com(B,Jm),all(com(B,v) for v in V)))
json.dump(out,open('second.json','w'),indent=1)
