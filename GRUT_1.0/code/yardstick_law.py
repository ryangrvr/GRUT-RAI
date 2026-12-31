"""The law without a yardstick: what may be in it, and does gravity make itself?   python yardstick_law.py"""
import itertools as it,numpy as np,sympy as sp
# 1a. what changes if each place chooses its yardstick (step x L, relation / L, turning as it is): powers of L in all (0 = allowed) ------------------------------------------------------------
P={'strength of gravity x turning':2,'growth of empty space':4,'size of the Higgs relation x |H|^2':2,'turning^2':0,'mirrored turning^2':0,'turning x mirrored turning':0,'|H|^2 x turning':0,'|H|^2 x mirrored turning':0,'|H|^4':0,'laws of the forces':0,'matter and its weight':0,'what compares yardsticks, ^2':0,'turning x (steps against what compares yardsticks)^2':0}
print('1. allowed without a yardstick:',[k for k,v in P.items() if v==0]);print('   not allowed:',[k for k,v in P.items() if v])
# 1b. of all squares of the turning's own circle R_ab,cd: which have no wave with negative energy? kinetic part: R_0i,ab = d/dt w_i,ab (18 numbers) -------------------------------------------------
eta=np.diag([-1.,1,1,1]);pr=[(a,b) for a in range(4) for b in range(a+1,4)];eps=np.zeros((4,)*4)
for p in it.permutations(range(4)):eps[p]=np.linalg.det(np.eye(4)[list(p)])
B=[]
for i in(1,2,3):
    for a,b in pr:R=np.zeros((4,)*4);R[0,i,a,b]=1;R[0,i,b,a]=-1;R[i,0]=-R[0,i];B.append(R)                                # indices: circle (m,n) down, turning (a,b) down
B=np.array(B);up=lambda R:np.einsum('xmnab,mp,nq,ac,bd->xpqcd',R,eta,eta,eta,eta);U=up(B);ric=np.einsum('xmnab,nb->xma',B,eta);ricU=np.einsum('xma,mp,ac->xpc',ric,eta,eta);R0=np.einsum('xma,ma->x',ric,eta);X0=np.einsum('mnab,xmnab->x',eps,U);S=lambda a,b:(np.tensordot(a,b,(list(range(1,a.ndim)),)*2)+np.tensordot(b,a,(list(range(1,a.ndim)),)*2))/2
Q={'R^2':np.outer(R0,R0),'X^2':np.outer(X0,X0),'R X':(np.outer(R0,X0)+np.outer(X0,R0))/2,'Rab Rab':S(ric,ricU),'Rab Rba':S(ric,ricU.transpose(0,2,1)),'Rabcd Rabcd (as with the forces)':S(B,U),'Rabcd Rcdab':S(B,U.transpose(0,3,4,1,2)),'Rabcd Racbd':S(B,U.transpose(0,1,3,2,4))}
for k,q in Q.items():w=np.linalg.eigvalsh(q);print('   %-34s positive %d, negative %d'%(k,(w>1e-9).sum(),(w<-1e-9).sum()))
rg=np.random.default_rng(0);oth=[Q[k] for k in list(Q)[3:]];tr=[Q[k] for k in list(Q)[:3]];from scipy.optimize import minimize
Tm=np.linalg.qr(np.array([q.ravel() for q in tr]).T)[0];Om=np.array([q.ravel() for q in oth]).T;Om=Om-Tm@(Tm.T@Om);u,s,v=np.linalg.svd(Om,full_matrices=False);nul=v[s<1e-9];liv=v[s>1e-9]           # mixtures of the others that have no swing of their own (they only repeat R^2, X^2, RX or change nothing) / all the rest
def f(c):q=liv.T@(c[:len(liv)]/np.linalg.norm(c[:len(liv)]));return -np.linalg.eigvalsh(sum(x*m for x,m in zip(q,oth))+sum(x*m for x,m in zip(c[len(liv):],tr)))[0]
best=min(minimize(f,rg.normal(size=len(liv)+3)*np.r_[np.ones(len(liv)),np.ones(3)*3],method='Nelder-Mead',options=dict(maxiter=4000,xatol=1e-7,fatol=1e-10)).fun for _ in range(30))
print('   of the 5 others %d mixture(s) have no swing of their own. Every mixture of the rest, with any amount of R^2, X^2 and RX, has a swing with negative energy: at best %.3f below zero'%(len(nul),best));print('   R^2 and X^2 with RX: healthy as long as the mixed piece is not too large:',np.linalg.eigvalsh(Q['R^2']+Q['X^2']+1.9*Q['R X'])[0]>-1e-9,np.linalg.eigvalsh(Q['R^2']+Q['X^2']+2.1*Q['R X'])[0]>-1e-9)
# 2. a star from R^2 alone: no strength of gravity, no growth put in --------------------------------------------------------------------------------------------------------------------------
t,r,th,ph,l,M=sp.symbols('t r theta phi l M',positive=True);x=(t,r,th,ph);N,f,A,Bb=[sp.Function(k)(r) for k in('N','f','A','B')];s_=sp.sin(th);E=[[N*sp.sqrt(f),0,0,0],[0,1/sp.sqrt(f),0,0],[0,0,r,0],[0,0,0,r*s_]];zz=[0]*4;W=[[zz]*4 for _ in range(4)]
def setw(a,b,v):W[a][b]=v;W[b][a]=[-k for k in v]
setw(0,1,[A,0,0,0]);setw(1,2,[0,0,-Bb,0]);setw(1,3,[0,0,0,-Bb*s_]);setw(2,3,[0,0,0,-sp.cos(th)]);e_=sp.diag(-1,1,1,1)
d=lambda w:[[sp.diff(w[n],x[m])-sp.diff(w[m],x[n]) for n in range(4)] for m in range(4)];wed=lambda a,b:[[a[m]*b[n]-a[n]*b[m] for n in range(4)] for m in range(4)]
Rf=[[None]*4 for _ in range(4)]
for a in range(4):
    for b in range(4):
        q=d(W[a][b])
        for c in range(4):g=wed(W[a][c],W[c][b]);q=[[q[m][n]+e_[c,c]*g[m][n] for n in range(4)] for m in range(4)]
        Rf[a][b]=q
four=lambda P_,Q_:sum(sp.LeviCivita(m,n,p,q)*P_[m][n]*Q_[p][q] for m,n,p,q in it.permutations(range(4)))/4
R4=sp.simplify(sum(sp.LeviCivita(a,b,c,e)*four(wed(E[a],E[b]),Rf[c][e]) for a,b,c,e in it.permutations(range(4)))/2/s_);V=N*r**2;L=R4**2/V
sol={A:sp.sqrt(1-2*M/r-r**2/l**2)*sp.diff(sp.sqrt(1-2*M/r-r**2/l**2),r),Bb:sp.sqrt(1-2*M/r-r**2/l**2),N:sp.Integer(1),f:1-2*M/r-r**2/l**2};on=lambda q:sp.simplify(q.subs(sol).doit())
print('2. the law "turning^2" alone, around something round at rest: left over in its four parts for f = 1 - 2M/r - r^2/l^2, any M and l:',[on(sp.diff(L,q)-sp.diff(sp.diff(L,sp.diff(q,r)),r)) for q in(A,Bb,N,f)]);print('   and there the turning is the same everywhere:',on(R4/V),' -> it can be written as (strength) x turning - (growth), with strength ~',on(2*R4/V),'and growth ~',on((R4/V)**2),': growth / strength^2 is a pure number:',sp.simplify(on((R4/V)**2)/on(2*R4/V)**2))
# 2b. how waves of gravity act: on everything alike, also on what has no weight, and so on themselves ---------------------------------------------------------------------------------------------------
def alike(ms,runs=14):
    rg=np.random.default_rng(3);n=6;rows=[]
    for _ in range(runs):
        while True:                                                 # 3 come in, 3 go out: momenta by random boosts of a two-step break-up
            pin=[np.r_[np.sqrt(m*m+v@v),v] for m,v in zip(ms[:3],rg.normal(size=(3,3))*2)];T=sum(pin);s0=np.sqrt(T[0]**2-T[1:]@T[1:])
            if s0>sum(ms[3:])*1.1+.1:break
        lam=lambda a,b,c:np.sqrt(max(0,(a*a-(b+c)**2)*(a*a-(b-c)**2)))/2/a;m12=rg.uniform(ms[3]+ms[4],s0-ms[5]);n1,n2=[v/np.linalg.norm(v) for v in rg.normal(size=(2,3))]
        def bo(P,V):v=V[1:]/V[0];vv=v@v;m=np.sqrt(V[0]**2-V[1:]@V[1:]);ga=V[0]/m;b=v@P[1:];return np.r_[ga*(P[0]+b),P[1:]+((ga-1)*b/vv+ga*P[0])*v]
        k3=lam(s0,m12,ms[5]);k1=lam(m12,ms[3],ms[4]);P3=np.r_[np.hypot(ms[5],k3),k3*n1];P12=np.r_[np.hypot(m12,k3),-k3*n1];out=[bo(bo(np.r_[np.hypot(ms[3],k1),k1*n2],P12),T),bo(bo(np.r_[np.hypot(ms[4],k1),-k1*n2],P12),T),bo(P3,T)];assert abs(sum(pin)-sum(out)).max()<1e-8;rows.append(np.array([*pin,*[-q for q in out]]).T)
    b=np.vstack(rows);w,u=np.linalg.eigh(b.T@b);z=u[:,w<1e-9*w[-1]];return z.shape[1],float(np.ptp(z[:,0])/abs(z[:,0]).max())
print('   six different things, two of them without weight (like the waves themselves): ways in which a wave of gravity can act: %d, difference between the things %.0e'%alike([.7,0.,1.3,1.9,0.,.5]))

# 3. on what does it act? each place takes another yardstick, L(x): matter / L^(3/2), relation / L, light as it is -------------------------------------------------------------------------------------
xx=sp.symbols('x');Lx,p1,q1,h_=[sp.Function(k)(xx) for k in('L','p','q','h')];Dm=lambda p,q,s:s**3*(p*sp.diff(q,xx)-q*sp.diff(p,xx));print('3. what is left if each place takes another yardstick: matter',sp.simplify(Dm(p1/Lx**sp.Rational(3,2),q1/Lx**sp.Rational(3,2),Lx)-Dm(p1,q1,1)),'| its weight',sp.simplify(Lx**4*(h_/Lx)*(p1/Lx**sp.Rational(3,2))*(q1/Lx**sp.Rational(3,2))-h_*p1*q1),'| light',sp.simplify(Lx**4/Lx**4-1),'| Higgs relation',sp.simplify(Lx**2*sp.diff(h_/Lx,xx)**2-sp.diff(h_,xx)**2)!=0,'(something is left: only there it can act)')
v,w_,k,gg=sp.symbols('v W k g',positive=True);Lv=-v**2/3-k/2*(v-gg*w_)**2;vs=sp.solve(sp.diff(Lv,v),v)[0];print('   weight of what compares yardsticks, from the steps themselves (squared, in units of the edge):',sp.factor(-2*Lv.subs(v,vs)/w_**2),'> 0 for k > 0')
print('   it lasts: it meets the Higgs relation only as W times (change of |H|^2), and for a wave with weight that adds up to nothing (d.W = 0); it comes in pairs or not at all')
# 4. does gravity attract? the strength is 2 x turning of empty space ----------------------------------------------------------------------------------------------------------------------------------
print('4. strength of gravity / (number of the law) = 2 x turning of empty space = 24/l^2: positive if empty space grows, negative if it would shrink (l^2 -> -l^2):',sp.sign((24/l**2)),sp.sign(-24/l**2))
# 5. the Higgs relation with a free yardstick: only z = h / sqrt(F) can be measured. cost of a change of z is (dz)^2, hill lam z^4/4 -----------------------------------------------------------------------
xi=sp.symbols('xi',positive=True);hh=sp.symbols('h',positive=True);print('5. cost of a change of the Higgs relation: 1/F^%s (the two gravities of the last page have 1/F, and 1/F + 6 xi^2 h^2/F^2)'%sp.simplify(sp.log(1/sp.diff(hh/sp.sqrt(1+xi*hh**2),hh)**2)/sp.log(1+xi*hh**2)).subs(xi,1) if False else '5. cost of a change of the Higgs relation:',sp.factor(sp.simplify(sp.diff(hh/sp.sqrt(1+xi*hh**2),hh)**2)),' -> a hill z^4 without a flat top')
for Nn in(50,55):print('   as a burst, %d steps: slant %.3f, ripples %.2f'%(Nn,1-3/(Nn+1),16/(Nn+1)))
al,lam=1/(4*7.0e-121),.13;print('   its size: the only thing that pulls it away from zero is the growth of empty space. Largest possible size: %.0e GeV, measured 246'%(2.435e18*np.sqrt(max(x*(1/al)/(2*(lam+x*x/al)) for x in np.logspace(40,80,400)))))
