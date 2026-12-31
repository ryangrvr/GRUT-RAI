"""The swing of the turning as the beginning, and what compares yardsticks as dark matter.   python yardstick_burst.py"""
import sympy as sp,numpy as np,json
from scipy.optimize import brentq
from scipy.integrate import quad,solve_ivp
def law():
    # the whole world: step a(t), turning B (in time) and C (mirrored), written out from the circle R^ab = dw^ab + w^a_c w^cb with w^0i = B dx^i, w^ij = eps_ijk C dx^k ---------------------------------
    t=sp.symbols('t');N,a,B,C,b=[sp.Function(k)(t) for k in('N','a','B','C','b')];w=lambda q:sp.diff(q,t)
    x_=sp.symbols('x1:4');co=(t,)+x_;I4=range(4);E=[[N,0,0,0]]+[[0]*(i)+[a]+[0]*(3-i) for i in(1,2,3)];Wm=[[[0]*4 for _ in I4] for _ in I4];et=[-1,1,1,1]
    for i in(1,2,3):Wm[0][i]=[B*int(k==i) for k in I4];Wm[i][0]=[-B*int(k==i) for k in I4]
    for i in(1,2,3):
        for j in(1,2,3):Wm[i][j]=[0]+[C*sp.LeviCivita(i,j,k) for k in(1,2,3)]
    wd=lambda p,q:[[p[m]*q[n]-p[n]*q[m] for n in I4] for m in I4];dd=lambda p:[[sp.diff(p[n],co[m])-sp.diff(p[m],co[n]) for n in I4] for m in I4];import itertools as it
    def circ(p,q):o=dd(Wm[p][q]);return [[o[m][n]+sum(et[c]*wd(Wm[p][c],Wm[c][q])[m][n] for c in I4) for n in I4] for m in I4]
    Fc=[[circ(p,q) for q in I4] for p in I4];per=list(it.permutations(I4));fo=lambda P_,Q_:sum(sp.LeviCivita(*p)*P_[p[0]][p[1]]*Q_[p[2]][p[3]] for p in per)/4
    R=sp.expand(sum(sp.LeviCivita(*p)*fo(wd(E[p[0]],E[p[1]]),Fc[p[2]][p[3]]) for p in per)/2);X=sp.expand(sum(et[p]*et[q]*fo(wd(E[p],E[q]),Fc[p][q]) for p in I4 for q in I4))
    sg_=1 if sp.simplify(R-6*(a**2*w(B)+N*a*(B**2-C**2)))==0 else -1;R=sp.expand(sg_*R);X=sp.expand(X*(1 if X.coeff(w(C)).subs(a,1)>0 else -1));assert sp.simplify(R-6*(a**2*w(B)+N*a*(B**2-C**2)))==0 and sp.simplify(X/6-(a**2*w(C)+2*N*a*B*C))==0,(R,X)                                 # the two densities, straight from the circles
    L=R/2+b*X/2                                                         # the edge has room 1 (own yardstick), b = strength of the mirrored piece, a field; its hill comes separately
    sB,sC=[sp.simplify(sp.diff(L,q)-w(sp.diff(L,w(q)))) for q in(B,C)];s=sp.solve([sB,sC],[B,C],dict=True)[0];Le=sp.simplify(L.subs({B:s[B],C:s[C]}).doit());tot=sp.expand(sp.simplify(Le+w(3*a**2*0+0)))
    K=sp.simplify(sp.simplify(L-w(3*a**2*B)-w(3*a**2*b*C)).subs({B:s[B],C:s[C]}).doit());K=sp.factor(sp.simplify(K+3*a*w(a)**2/N));print('3. what the swing costs, besides -3 a a\'^2/N:',K,' = a^3/N x (3/4) b\'^2/(1+b^2)')
# hill: (strength numbers) c0 + c (b - e)^2, from turning^2, mirrored turning^2 and their product. b = sinh(sqrt(2/3) q) -----------------------------------------------------------------------------
M=2.435e18;As=2.10e-9;g=106.75;k6=np.sqrt(2/3)
def burst(e,Trh):
    if e<50:return None                                          # hill too steep or too short for 50 steps
    lU=lambda q:2*k6*np.cosh(k6*q)/(np.sinh(k6*q)-e);qm=np.arcsinh(e)/k6;eps=lambda q:lU(q)**2/2;qe=brentq(lambda q:eps(q)-1,qm-8,qm-1e-3);Nq=lambda q:quad(lambda x:-1/lU(x),q,qe,limit=300)[0]*1.;Nw=53.
    for _ in range(80):
        lo=qe-1e-9;hi=qm-60.
        q=brentq(lambda q:Nq(q)-Nw,hi,lo) if Nq(hi)>Nw else None
        if q is None:return None
        dlU=(lU(q+1e-5)-lU(q-1e-5))/2e-5;ns=1-6*eps(q)+2*(dlU+lU(q)**2);r=16*eps(q);H=np.pi*np.sqrt(As*r/2)*M;U=3*(H/M)**2;Ue=U*((np.sinh(k6*qe)-e)/(np.sinh(k6*q)-e))**2;re=4/3*Ue;Tm=(re*30/np.pi**2/g)**.25*M;T=min(Trh,Tm);rr=np.pi**2/30*g*(T/M)**4;n=np.log(H/(.05*6.394e-39))+np.log((2.7255*8.617e-14)*(43/11/g)**(1/3)/T)-np.log(re/rr)/3
        if abs(n-Nw)<1e-5:break
        Nw=n
    return dict(N=Nw,ns=ns,r=r,H=H,T=T,q=q,m=np.sqrt(2*U/(np.sinh(k6*q)-e)**2*k6**2*(1+e*e))*M,qm=qm)
# 4. what compares yardsticks: a wave with weight m, three ways to swing. The lengthwise one is made by the burst itself ------------------------------------------------------------------------------
def longwise():                                                     # amount: rho today in units (H/2pi)^2 m^2 x (a at H=m)^3 ; world full of light: a ~ sqrt(t), units: m = 1, a = 1 at H = m
    tot=[]
    for k in np.logspace(-2.2,1.9,50):
        def f(a,y):A_,v=y;H=a**-2.;h=(3*k*k+a*a)/(k*k+a*a);acc=-(h*H*v+(k*k/a/a+1)*A_);return [v/(a*H),acc/(a*H)]
        a0=min(.02,.02/k);a1=40.;s=solve_ivp(f,(a0,a1),[1.,0.],method='DOP853',rtol=1e-8,atol=1e-10,dense_output=True);aa=np.linspace(30,40,4000);A_,v=s.sol(aa);rho=np.mean(aa**3*(A_**2+v**2*aa**2/(k*k+aa*aa))/aa**2)/2;tot.append((k,k*k*rho))       # P0 = (k H / 2 pi m)^2
    q=np.array(tot);return np.trapezoid(q[:,1],np.log(q[:,0])),q
I,q=longwise();peak=q[np.argmax(q[:,1]),0]
def amount(m,H):                                                    # m in eV, H in GeV -> share of the world today
    T=brentq(lambda T:np.sqrt(np.pi**2/90*g)*T*T/(M*1e9)-m,1e3,1e27);x=(2.35e-4/T)*(3.91/g)**(1/3);rho=I*(H*1e9/2/np.pi)**2*m*m*x**3;return rho/(8.0992e-11*.6826**2*0+3.0*(1.4562e-33)**2*(M*1e9)**2),T,x*m*peak
if __name__=='__main__':
    law()
    P=[('sky alone',.9682,.0032),('with galaxies',.9728,.0029)];sg=lambda ns:', '.join('%s %.1f'%(n,abs(ns-m)/s) for n,m,s in P)
    print('   without the mixed piece the hill is b^2 = sinh^2: its steepness is never below %.2f, where 1 ends a burst. So there is none'%(4/3))
    for e in(1e2,1e3,1e4,1e6):
        for T in(1e9,1e14):
            o=burst(e,T);print('   mixed piece %.0e, heat %.0e: '%(e,T)+('too short' if o is None else 'steps %.1f, slant %.4f, ripples %.4f, growth rate %.2e GeV, weight of the swing %.1e GeV | %s sigma'%(o['N'],o['ns'],o['r'],o['H'],o['m'],sg(o['ns']))))
    for nm,want,_ in P:
        for T in(1e9,1e14):
            e=np.exp(brentq(lambda x:burst(np.exp(x),T)['ns']-want,np.log(60),np.log(1e7)))if burst(1e7,T)['ns']<want else None
            if e:o=burst(e,T);print('   fitted to %s (heat %.0e): mixed piece %.0f, slant %.4f -> ripples %.4f, growth rate %.2e GeV'%(nm,T,e,o['ns'],o['r'],o['H']))
    o=burst(1e4,3e10);mu=2*k6*3*o['H']**2/M;Gam=mu**2/2/np.pi/o['m'];Tr=(90/np.pi**2/g)**.25*np.sqrt(Gam*M);print('   the swing falls apart into Higgs relation, with strength k: heat about %.1e GeV x k. During the burst the same piece holds the Higgs relation down with weight^2 = 12 k x (growth rate)^2'%Tr)
    for e in(1e6,95.,87.):o=burst(e,Tr);print('   with this heat (k = 1), mixed piece %.0f: steps %.1f, slant %.4f, ripples %.4f, growth rate %.2e | %s sigma; dark weight %.1e eV'%(e,o['N'],o['ns'],o['r'],o['H'],sg(o['ns']),10**brentq(lambda x:amount(10**x,o['H'])[0]-.2643,-9,6)))
    print('4. lengthwise waves: total %.4f, most at k = %.2f (in units of its weight at the moment when the room grows as fast as it swings)'%(I,peak));out={}
    for nm,H in(('mixed piece large',burst(1e6,1e14)['H']),('others: 1e14 GeV',1e14)):
        m=10**brentq(lambda x:amount(10**x,H)[0]-.2643,-9,6);o,T,k=amount(m,H);out[nm]=m;print('   %s: growth rate %.2e GeV -> weight %.2e eV for the measured amount; it begins to swing at %.1e GeV; most of it in waves of today %.1e km; %.0f steps after our waves were made'%(nm,H,m,T/1e9,2*np.pi/k*1.9733e-10,np.log(k/3.197e-31)))
    kc=3.197e-31;print('   its own unevenness at the size that we see in the oldest light: %.0e of the first pattern (allowed 0.04)'%(q[:,1].max()/I*(kc/k)**2/2.1e-9));json.dump(dict(weights=out,total=I),open('yardstick.json','w'))
