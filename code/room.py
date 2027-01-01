"""What is room, and which gravity follows from it?   python room.py"""
import sympy as sp,numpy as np
def laws():
    # 1. balls with the same amount of room, when the room on the edge F differs a little: F = F0 (1+f) ------------------------------------------------------------------------------------
    r,p,fc,D,R3,G,e=sp.symbols('r p f_c D R3 G e');A=lambda q:4*sp.pi*q**2*(1-e*R3*q**2/18+e*(fc+q**2*D/6));V=lambda q:4*sp.pi*q**3/3*(1-e*R3*q**2/30+e*p*(fc+q**2*D/10))
    d=sp.symbols('d');sol=sp.solve(sp.series(V(r*(1+e*d)),e,0,2).removeO().coeff(e,1),d)[0];dS=sp.expand(sp.simplify(sp.series(A(r*(1+e*sol)),e,0,2).removeO().coeff(e,1)/(4*sp.pi*r**2)).subs(R3,2*G))
    print('1. change of the relations on the edge at the same amount of room:',sp.collect(dS,[fc,D,G]))
    for q in(0,1,sp.Rational(3,2)):print('   room goes with (edge)^%s: a change that is the same everywhere leaves %s'%(q,sp.simplify(dS.coeff(fc,1).subs(p,q))))
    print('   only this power leaves nothing:',sp.solve(dS.coeff(fc,1),p),'; then the balance says: bend x F0 = weight + (change of F from place to place): factor',sp.simplify(-dS.subs(p,sp.Rational(3,2)).coeff(D,1)/dS.coeff(G,1)))
    # 2. which gravity? the whole world, with a relation h(t) that changes the room on the edge, F = 1 + xi h^2 -----------------------------------------------------------------------------------
    t,xi=sp.symbols('t xi',positive=True);N,a,h,B=[sp.Function(k)(t) for k in('N','a','h','B')];V0=sp.Function('V')(h);F=1+xi*h**2;w=lambda q:sp.diff(q,t);matter=a**3*w(h)**2/(2*N)-N*a**3*V0
    Lm=-3*F*a*w(a)**2/N-3*w(F)*a**2*w(a)/N+matter;Li=3*F*a**2*w(B)+3*F*N*a*B**2+matter                                  # metric ; step a and turning B independent
    b=sp.solve(sp.diff(Li,B)-w(sp.diff(Li,w(B))),B)[0];at=sp.sqrt(F)*a;print('2. step and turning independent: the turning is that of the steps measured by the edge, sqrt(F) a:',sp.simplify(b-w(at)/(sp.sqrt(F)*N))==0)
    Nt=sp.sqrt(F)*N;Ht=w(at)/(at*Nt);bal=3*Ht**2-(w(h)**2/(2*F*N**2)/F+V0/F**2)                                          # balance: bend, measured by the edge, against the weight of the relation |DH|^2 and its hill
    for nm,L in(('it costs (metric)',Lm),('it does not cost (independent)',sp.simplify(Li.subs(w(B),0)-3*w(F*a**2)*B))):
        L=L.subs(B,b).doit() if L.has(B) else L;con=sp.simplify(sp.diff(L,N));h2=sp.solve(con,V0)[0];print('   %s: the balance is off by'%nm,sp.factor(sp.simplify(bal.subs(V0,h2).subs(N,1).doit())))
# 3. the beginning with either gravity --------------------------------------------------------------------------------------------------------------------------------------------------
from scipy.optimize import brentq
Mp=2.435e18;As=2.10e-9;g=106.75
def world(ver,lam,Trh=None):                                        # x = xi h^2 ; U = lam/(4 xi^2) (x/(1+x))^2
    def parts(xi):
        b=1+6*xi if ver=='metric' else 1.;eps=lambda x:8*xi/(x*(1+b*x));xe=brentq(lambda x:eps(x)-1,1e-12,1e12);N=lambda x:(b*(x-xe)+(1-b)*np.log((1+x)/(1+xe)))/8/xi;return b,eps,xe,N,lambda x:lam/4/xi**2*(x/(1+x))**2
    def xi_of(Nw):
        def f(l):q=np.exp(l);b,eps,xe,N,U=parts(q);x=brentq(lambda x:N(x)-Nw,xe,1e17);return np.log(U(x)/(24*np.pi**2*eps(x))/As)
        return np.exp(brentq(f,np.log(10),np.log(1e13)))
    Nw=55.
    for _ in range(60):
        xi=xi_of(Nw);b,eps,xe,N,U=parts(xi);x=brentq(lambda x:N(x)-Nw,xe,1e17);H=np.sqrt(U(x)/3);re=4/3*U(xe);Tm=(re*30/np.pi**2/g)**.25*Mp;T=min(Trh or Tm,Tm);rr=np.pi**2/30*g*(T/Mp)**4
        n=np.log(H/(.05*6.394e-39/Mp))+np.log((2.7255*8.617e-14/Mp)*(43/11/g)**(1/3)/(T/Mp))-np.log(re/rr)/3
        if abs(n-Nw)<1e-6:break
        Nw=n
    d=1e-4*x;ns=1-2*eps(x)+(np.log(eps(x+d))-np.log(eps(x-d)))/2/d/((b*x+1)/(1+x)/8/xi);return dict(N=Nw,xi=xi,ns=ns,r=16*eps(x),H=H*Mp,T=T,Tmax=Tm,mu=.42*Mp/np.sqrt(xi),x=x,xe=xe)
if __name__=='__main__':
    laws()
    P=[('sky alone',.9682,.0032),('with galaxies',.9728,.0029),('our own fit with galaxies, 3.044',.9702,.0033)]
    for ver,lam,T in(('metric',.01,1e13),('metric',.01,1e15),('independent',.01,None),('independent',.001,None),('independent',.0001,None),('independent',.01,1e12)):
        o=world(ver,lam,T);print('3. %-11s lam %.4f: heat %.1e, steps %.1f, xi %.2e, slant %.4f, ripples %.1e, growth rate %.1e GeV'%(ver,lam,o['T'],o['N'],o['xi'],o['ns'],o['r'],o['H']),'|',', '.join('%s %.1f'%(n,abs(o['ns']-m)/s) for n,m,s in P),'sigma')
    # 5. the reviewer's deadline for dark matter ------------------------------------------------------------------------------------------------------------------------------------------
    k=.05*6.394e-39*1;k=3.197e-40;H0=1.438e-42
    for ver,T in(('metric',1e14),('independent',None)):
        o=world(ver,.01,T);O=k**3/o['H']/H0**2;need=.26427/O;print('5. %s: what was there when our waves were made can be at most %.1e today, too little by %.1e; made later: at least %.1f steps after, at most %.1f before the end; needed when the heat began: 1 part in %.0e'%(ver,O,need,np.log(need)/3,o['N']-np.log(need)/3,1/(5.83e-24*1e14/o['T'])))
    print('   black holes from the first pattern: a lump needs 0.4, the pattern has %.0e: chance 10^-%.0f'%(np.sqrt(As),.4**2/2/As/np.log(10)))
