"""The same by another way: six numbers of light (two plus, four minus), symbols instead of random numbers, and nothing of the 64 parts.   python one_theory_check.py
A place is a ray x with x.x = 0, the tenth change a vector I with I.I not 0. X, Y null with X.Y = 1, I = s Y + k/(2 s) X, s = its size."""
import sympy as sp,itertools as it
s,k=sp.symbols('s kappa',positive=True);et=sp.diag(-1,1,1,1);g=sp.zeros(6);g[0,1]=g[1,0]=1
for a in range(4):g[2+a,2+a]=et[a,a]
gi=g.inv()
def gen(u,v):                                                               # the turning that belongs to two vectors
    return u*(g*v).T-v*(g*u).T
ba=[sp.eye(6)[:,j] for j in range(6)];X,Y=ba[0],ba[1];Ea=ba[2:];I=s*Y+k/(2*s)*X;all15=[gen(ba[a],ba[b]) for a,b in it.combinations(range(6),2)]
c=sp.symbols('c0:15');A=sum((x*m for x,m in zip(c,all15)),sp.zeros(6));keep=sp.solve(list(A*I),c,dict=True)[0];print('keep the tenth change: %d of 15'%(15-len(keep)))
v=A*X;stay=sp.solve([v[j] for j in range(1,6)],c,dict=True)[0];print('leave the place: %d of 15'%(15-len(stay)))
AI=A.subs(keep);v=(AI*X);fr=sorted(AI.free_symbols-{s,k},key=str);st2=sp.solve([v[j] for j in range(1,6)],fr,dict=True)[0];print('keep the tenth change and leave the place: %d'%(len(fr)-len(st2)))
P=[gen(Ea[a],Y) for a in range(4)];K=[gen(Ea[a],X) for a in range(4)];M={(a,b):gen(Ea[a],Ea[b]) for a,b in it.combinations(range(4),2)};D=gen(Y,X)
ps=[P[a]-k/(2*s**2)*K[a] for a in range(4)];print('step that keeps the tenth change of size s: found',all(sp.simplify(ps[a]*I)==sp.zeros(6,1) for a in range(4)))
q=ps[0]*ps[1]-ps[1]*ps[0];print('two steps there and back = a turning x kappa / s^2:',any(sp.simplify(q-sg*k/s**2*M[(0,1)])==sp.zeros(6) for sg in(1,-1)))
# all 15: step e^a, f^a with the four extra kinds; what they add to the scalar turning
e=sp.Matrix(4,4,sp.symbols('e0:16'));f=sp.Matrix(4,4,sp.symbols('f0:16'));e1=sp.eye(4);tot=0
def part(m,a,b):return sp.expand((Ea[a].T*g*m*gi*g*Ea[b])[0]*et[a,a]*et[b,b])            # number in front of the turning a b
for a in range(4):
    for b in range(4):
        if a==b:continue
        Au=sum((e1[x,a]*P[x]+f[x,a]*K[x] for x in range(4)),sp.zeros(6));Av=sum((e1[x,b]*P[x]+f[x,b]*K[x] for x in range(4)),sp.zeros(6));tot+=part(Au*Av-Av*Au,a,b)*et[a,a]*et[a,a]
tot=sp.factor(sp.expand(tot));tf=sum(f[a,a] for a in range(4));print('all 15: the scalar turning becomes R + (%s), which has no derivative in it: %s x the trace of f'%(tot,sp.simplify(tot/tf)))
# then the law of two squares gives zero for the first square
R,x_,h,a_,e_,ce,et_,ss,z,c0=sp.symbols('R X h a e c eta s_ z c0');Lw=a_*(R+c0*z+e_*x_+et_*h)**2+ce*(x_+ss*h)**2;print('changing that piece: first square =',sp.solve(sp.diff(Lw,z),R)[0]+c0*z+e_*x_+et_*h,'-> strength of gravity',sp.simplify(sp.diff(Lw,R).subs(R,sp.solve(sp.diff(Lw,z),R)[0])))
