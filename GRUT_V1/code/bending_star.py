"""The balance at every place, and nothing else: which space comes out around a star?   python bending_star.py"""
import sympy as sp,numpy as np
t,r,th,ph,x,y=sp.symbols('t r theta phi x y',positive=True)
# how much smaller is the edge around the same amount of room, if space is bent? ball in a round space of radius a
a,V=sp.symbols('a V',positive=True);A=4*sp.pi*a**2*sp.sin(x)**2;Vol=sp.pi*a**3*(2*x-sp.sin(2*x));R0=(3*Vol/4/sp.pi)**sp.Rational(1,3);d=sp.series(sp.series(A,x,0,8).removeO()-4*sp.pi*(3*sp.series(Vol,x,0,10).removeO()/4/sp.pi)**sp.Rational(2,3),x,0,6).removeO();print('3. edge missing around the same room: ',sp.simplify(d/(a*x)**4*a**2),'x size^4 / a^2 ; that is -(4 pi/15) size^4 x bend, bend = 3/a^2:',sp.simplify(d/(a*x)**4+4*sp.pi/15*3/a**2)==0)
N,f=[sp.Function(k)(r) for k in 'Nf'];X=(t,r,th,ph);g=sp.diag(-N**2*f,1/f,r**2,r**2*sp.sin(th)**2);gi=g.inv();G3=[[[sum(gi[k,c]*(sp.diff(g[c,m],X[n])+sp.diff(g[c,n],X[m])-sp.diff(g[m,n],X[c])) for c in range(4))/2 for n in range(4)] for m in range(4)] for k in range(4)]
Ric=sp.Matrix(4,4,lambda m,n:sp.simplify(sum(sp.diff(G3[k][m][n],X[k])-sp.diff(G3[k][m][k],X[n])+sum(G3[k][k][c]*G3[c][m][n]-G3[k][n][c]*G3[c][m][k] for c in range(4)) for k in range(4))));Rs=sp.simplify(sum(gi[k,k]*Ric[k,k] for k in range(4)));E=[sp.simplify(gi[k,k]*(Ric[k,k]-g[k,k]*Rs/2)) for k in range(4)]
print('   everyone who passes by, at any speed, must find the same bend where there is no matter: E_tt = E_rr = E_across. First:',sp.factor(sp.simplify(E[0]-E[1])),'= 0 -> N is a constant');e2=sp.simplify((E[1]-E[2]).subs(N,1).doit());s=sp.dsolve(sp.Eq(e2,0),f);print('   second:',sp.factor(e2),'= 0  ->',s);C1,C2=sp.symbols('C1 C2');ff=s.rhs;print('   then the bend is everywhere the same:',sp.simplify(E[0].subs(N,1).subs(f,ff).doit()),': two free numbers, how much star and how fast empty space grows')
m=sp.Function('m')(r);print('   inside: bend for one at rest =',sp.simplify(-E[0].subs(f,1-2*m/r).doit()),' -> with balance: m\' = 4 pi r^2 x (energy) / (4 x relations per edge)')
from scipy.integrate import quad
G,c=6.6743e-11,299792458.;M=G*1.98841e30/c/c;sec=206264.806;u=M/6.957e8;w=M/5.7909e10/(1-.20563**2);print('   light %.4f", Mercury %.4f" in 100 years, from this space'%((2*quad(lambda q:(1-2*u*(1+np.sin(q)+np.sin(q)**2)/(1+np.sin(q)))**-.5-1,0,np.pi/2,epsabs=1e-16)[0])*sec,quad(lambda q:(1-(6+2*.20563*np.cos(q))*w)**-.5-1,0,2*np.pi,epsabs=1e-18)[0]*sec*36525/87.9691))
# 5. which kinds can act far away? emission of a weak wave of kind d must not depend on names: sum over all things that come and go of g p p p.. (d/2 factors) = 0 ----------------------
rg=np.random.default_rng(1)
def solve(dd,n=6,runs=12):                                         # things 1..n of different weight; each run: 3 come in, 3 others go out; g fixed per thing
    ms=rg.uniform(.5,2,n);rows=[]
    from scipy.optimize import fsolve
    for _ in range(runs):
        p=[(lambda v,mm:np.r_[np.sqrt(mm*mm+v@v),v])(rg.normal(size=3),mm) for mm in ms];sg=np.r_[1,1,1,-1,-1,-1][rg.permutation(6)]
        def q(z):k=z.reshape(2,-1);return 0
        i=np.where(sg<0)[0];tot=sum(p[k] for k in np.where(sg>0)[0]);s0=np.sqrt(tot[0]**2-tot[1:]@tot[1:])
        if s0<ms[i].sum()*1.05:continue
        for _ in range(200):                                        # three that go out with the right sum
            m12=rg.uniform(ms[i[0]]+ms[i[1]],s0-ms[i[2]]);lam=lambda a,b,c:np.sqrt(max(0,(a*a-(b+c)**2)*(a*a-(b-c)**2)))/2/a;k3,k1=lam(s0,m12,ms[i[2]]),lam(m12,ms[i[0]],ms[i[1]]);n1,n2=[v/np.linalg.norm(v) for v in rg.normal(size=(2,3))]
            break
        def boost(P,v,ga):vv=v@v;b=v@P[1:];return np.r_[ga*(P[0]+b),P[1:]+((ga-1)*b/vv+ga*P[0])*v]
        P3=np.r_[np.sqrt(ms[i[2]]**2+k3**2),k3*n1];P12=np.r_[np.sqrt(m12**2+k3**2),-k3*n1];v=P12[1:]/P12[0];ga=P12[0]/m12;a_=boost(np.r_[np.sqrt(ms[i[0]]**2+k1**2),k1*n2],v,ga);b_=boost(np.r_[np.sqrt(ms[i[1]]**2+k1**2),-k1*n2],v,ga);V=tot[1:]/tot[0];ga=tot[0]/s0
        for k,Q in zip(i,(a_,b_,P3)):p[k]=boost(Q,V,ga)
        assert abs(sum(s*q for s,q in zip(sg,p))).max()<1e-9
        T=[]
        for k in range(n):
            t=np.ones(1)
            for _ in range(dd//2-1 if dd>=2 else 0):t=np.outer(t,p[k]).ravel()
            T.append(sg[k]*t)
        rows.append(np.array(T).T)
    B=np.vstack(rows);w,U=np.linalg.eigh(B.T@B);z=U[:,w<1e-9*w[-1]];return z.shape[1],(np.ptp(z[:,0])/abs(z[:,0]).max() if z.shape[1]==1 else None)
for d in(4,6,8):print('5. kind %d: ways to act on six different things: %s'%(d,solve(d)))
