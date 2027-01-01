"""Sections 6 and 7 and appendix B of the paper with symbols and numbers, from own code.   python reduction.py"""
import sympy as sp,numpy as np
a,c,e,eta,s,lam,F,G,R,X,M,B=sp.symbols('a c e eta s lambda F G R X M beta',real=True);P=sp.symbols('P',nonnegative=True)
L=a*(R+e*X+eta*P)**2+c*(X+s*P)**2-lam*P**2;S=sp.solve([sp.diff(L,R)-F,sp.diff(L,X)-G],[R,X],dict=True)[0]
V=sp.expand((F*R+G*X-L).subs(S).subs({F:M**2/2,G:B*M**2/2}));W=M**4/(16*a)+M**4/(16*c)*(B-e)**2-eta*M**2/2*P+lam*P**2+s*M**2/2*(e-B)*P
print('potential, eq. (V):',sp.simplify(V-W)==0)
v,db,x,w=sp.symbols('v dbeta a_ w',real=True);Q=M**2/2*(-sp.Rational(2,3)*v**2+x**2/24+B*x*v/3+x*db/2)      # after one partial integration of -beta div a / 2
xs=sp.solve(sp.diff(Q,x),x)[0];print('axial vector:',sp.factor(xs),'= -6 (dbeta + 2/3 beta v):',sp.simplify(xs+6*(db+sp.Rational(2,3)*B*v))==0)
Q=sp.expand(Q.subs(x,xs));v0=sp.solve(sp.diff(Q,v),v)[0];Q2=sp.expand(Q.subs(v,v0+3*w));print('trace vector:',sp.factor(v0),'+ 3w ; no mixing:',sp.simplify(sp.diff(Q2,w).subs(w,0))==0)
print('left over: (dbeta)^2 x',sp.factor(Q2.subs(w,0)/db**2),' ;  w^2 x',sp.factor(sp.diff(Q2,w,2)/2));ch=sp.symbols('chi',real=True);b=sp.sinh(sp.sqrt(sp.Rational(2,3))*ch/M);print('canonical with beta = sinh(sqrt(2/3) chi/M):',sp.simplify(3*M**2/4*sp.diff(b,ch)**2/(1+b**2))==sp.Rational(1,2))
# what the dropped torsion-squared terms would do: a^2 on the burst
ax=-6*db/(1+B**2);print('axial vector on shell: -6 dbeta/(1+beta^2):',sp.simplify(xs.subs(v,v0)-ax)==0)
Mp=2.435e18;H0=1.4562e-42;OL=.6826;Lam=3*H0**2*OL;An=Mp**2/16/Lam;lm=.129;vv=246.22;et=2*lm*vv**2/Mp**2;m=3.48e13;en=90.;cn=Mp**2*(1+en**2)/12/m**2;H=1.74e13;k=1.3;bs=2.;sn=24*k*H**2/Mp**2/(en-bs)
print('numbers: a %.2g, eta %.2g, c %.2g, s %.2g ; 2cs/(e-beta) = %.3f against k = %.1f ; v back from eta: %.2f GeV'%(An,et,cn,sn,2*cn*sn/(en-bs),k,np.sqrt(et*Mp**2/2/lm)))
g=106.75;x=(g/1.75)*(10.75/g)**(4/3);print('a share of the energy counts as %.3f kinds of neutrinos ; k at 3.13: %.3f ; N at 1.5, 1.6, 1.8: %s'%(x,(1+np.sqrt(x/(3.13-3.044)))/6,[round(3.044+x/(6*q-1)**2,3) for q in(1.5,1.6,1.8)]))
mw=1.6e-18;print('coupling of the dark vector for 1.6e-9 eV: %.1e'%(mw/Mp/np.sqrt(6*(1+en**2))));print('net right-handed neutrinos needed per entropy: %.2e'%(79/28*8.7e-11))
