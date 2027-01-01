"""Second reading of the joined draft (7100bcfd), two questions.   python second_reading.py
1. Each place has its own size l(x). Is the left-over of the ten then still T^a P_a + (R - e e/l^2) M / 2, with T and R free of l?
2. Is 'what has to stay decides what acts' one demand at the fourth and at the sixth look? At the fourth, one STATE stays exactly the same (A6). Is there a state that all ten leave alone?"""
import sympy as sp,itertools as it
t,x=sp.symbols('t x');ka=sp.symbols('kappa',positive=True);g=sp.zeros(6);g[0,1]=g[1,0]=1;E4=sp.diag(-1,1,1,1)
for a in range(4):g[2+a,2+a]=E4[a,a]
ge=lambda u,v:u*(g*v).T-v*(g*u).T;ba=[sp.eye(6)[:,j] for j in range(6)];X,Y,Ea=ba[0],ba[1],ba[2:];D=ge(Y,X)
s=sp.Function('l',positive=True)(t,x);I=s*Y+ka/(2*s)*X;P=lambda a:ge(Ea[a],Y)-ka/(2*s**2)*ge(Ea[a],X);prs=list(it.combinations(range(4),2));M={p:ge(Ea[p[0]],Ea[p[1]]) for p in prs}
e=[[sp.Function('e%d%s'%(a,c))(t,x) for a in range(4)] for c in 'tx'];w=[{p:sp.Function('w%d%d%s'%(*p,c))(t,x) for p in prs} for c in 'tx'];co=(t,x)
A0=[sum((e[m][a]*P(a) for a in range(4)),sp.zeros(6))+sum((w[m][p]*M[p] for p in prs),sp.zeros(6)) for m in(0,1)]
DI=[sp.simplify(sp.diff(I,co[m])+A0[m]*I) for m in(0,1)];print('1. step and turning alone keep a tenth change whose size differs from place to place:',all(d==sp.zeros(6,1) for d in DI))
b=sp.symbols('b');sol=sp.solve(list(sp.simplify(sp.diff(I,t)+(A0[0]+b*D)*I)),b,dict=True);print('   they do with one more piece, the change of size itself, times',sol[0][b] if sol else None,' (nothing new: it is fixed by l)')
q=sol[0][b]/(sp.diff(s,t)/s);A=[A0[m]+q*sp.diff(s,co[m])/s*D for m in(0,1)];F=sp.diff(A[1],t)-sp.diff(A[0],x)+A[0]*A[1]-A[1]*A[0]
# read off: the part that moves the place X (steps), the size part, the turnings
mv=sp.expand(F*X);Fa=[sp.simplify(mv[2+a]/sp.expand(P(a)*X)[2+a]) for a in range(4)];size=sp.simplify(mv[0])
rest=sp.simplify(F-sum((Fa[a]*P(a) for a in range(4)),sp.zeros(6)));tu={p:sp.simplify(rest[2+p[0],2+p[1]]/M[p][2+p[0],2+p[1]]) for p in prs};left=sp.simplify(rest-sum((tu[p]*M[p] for p in prs),sp.zeros(6)));print('   left-over = steps + turnings and nothing else:',left==sp.zeros(6),'; size part',size)
lc=sp.symbols('L0',positive=True);const=lambda ex:ex.subs(s,lc).doit();a=1;T=const(Fa[a]);dl=sp.simplify(sp.expand(Fa[a]-T));cand=(sp.diff(s,t)*e[1][a]-sp.diff(s,x)*e[0][a])/s;print('   steps: T^a with l constant is free of l:',not T.has(lc),'; with l(x) it is T^a + (%s) (d ln l ^ e^a)'%sp.simplify(dl/cand))
p=(1,2);R=sp.simplify(tu[p]+0);free=sp.simplify(R.subs(ka,0));print('   turnings: R^ab free of l:',not free.has(s),'; the rest is',sp.simplify((R-free)/((e[0][1]*e[1][2]-e[0][2]*e[1][1])/s**2)),'x e^a e^b / l^2')
# 2. states of places (four complex numbers) that all ten, or all six, leave alone
import numpy as np
sx,sy,sz,i2=np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1.+0j,-1]),np.eye(2);G=[np.kron(sx,i2)]+[1j*np.kron(sy,q) for q in(sx,sy,sz)];g5=1j*G[0]@G[1]@G[2]@G[3];V=G+[1j*g5]
gen=[(V[a]@V[b]-V[b]@V[a])/4 for a,b in it.combinations(range(5),2)];nul=lambda L:4-np.linalg.matrix_rank(np.vstack(L),tol=1e-9)
print('2. states of a place that all ten leave alone: %d ; that the six turnings leave alone: %d'%(nul(gen),nul([(V[a]@V[b]-V[b]@V[a])/4 for a,b in it.combinations(range(4),2)])))
r=np.random.default_rng(0);best=max(len(gen)-np.linalg.matrix_rank(np.array([np.r_[(m@v).real,(m@v).imag] for m in gen]),tol=1e-9) for v in [r.normal(size=4)+1j*r.normal(size=4) for _ in range(300)]+[np.eye(4)[i]+0j for i in range(4)]+[np.eye(4)[i]+np.exp(1j*f)*np.eye(4)[j] for i in range(4) for j in range(i) for f in(0,1,np.pi/2)]);print('   the most of the ten that leave one state alone: %d. So asked like the twelve, %d would act at the sixth look and not ten'%(best,best))
