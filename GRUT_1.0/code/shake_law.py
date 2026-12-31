"""The corrected law, by my own way: two squares, the weight of the dark thing, and into what the swing falls apart.   python shake_law.py"""
import sympy as sp
t=sp.symbols('t');N,a,B,C,b=[sp.Function(k)(t) for k in('N','a','B','C','b')];d=lambda q:sp.diff(q,t)
# the whole world again, but now the turning in time B is left free: B = a'/N + twist. (densities R, X as checked in yardstick_burst.py)
R=6*(a**2*d(B)+N*a*(B**2-C**2));X=6*(a**2*d(C)+2*N*a*B*C);L=sp.expand((R+b*X)/2-d(3*a**2*B)-d(3*a**2*b*C)).doit();Cs=sp.solve(sp.diff(L,C),C)[0];w=sp.symbols('w');L1=sp.simplify(L.subs(C,Cs).subs(B,d(a)/N+w))
p=sp.Poly(sp.expand(sp.simplify(L1)),w);w0=sp.simplify(-p.coeff_monomial(w)/2/p.coeff_monomial(w**2));print('1. weight of the twist: coefficient of (twist)^2 =',sp.factor(p.coeff_monomial(w**2)),'| at rest the twist is',sp.factor(w0),'= a/4 x the change of ln(1+b^2), so a pure slope:',sp.simplify(w0-a*d(sp.log(1+b**2))/4/N)==0)
# twist = v0/3 for the lengthwise part v: 3 a N (1+b^2) w^2 -> + (1/3)(1+b^2) v0^2 = - (1/3)(1+b^2) v^2 ; with W = v/3 and its own law - W_mn^2/4g^2: weight^2 = 6 g^2 (1+b^2)
print('   -> weight^2 = 2 g^2 x 9 x (1/3)(1+b^2) = 6 g^2 M^2 (1+b^2), always positive:',sp.factor(p.coeff_monomial(w**2)/(3*N*a))==b**2+1);print('   the swing keeps its cost:',sp.simplify(sp.simplify(L1.subs(w,w0))+3*a*d(a)**2/N))
# two squares
a_,e,c,eta,s,la,r,x,P,F,G=sp.symbols('a e c eta s lambda R X P F G');q=sp.Poly(sp.expand(a_*(r+e*x+eta*P)**2+c*(x+s*P)**2-la*P**2),r,x,P);print('2. two squares: six pieces',[sp.factor(q.coeff_monomial(m)) for m in(r**2,r*x,x**2,r*P,x*P,P**2)]);J=sp.Matrix([q.coeff_monomial(m) for m in(r**2,r*x,x**2,r*P,x*P,P**2)]).jacobian([a_,e,c,eta,s,la]);print('   and six numbers that are independent of each other: rank',J.subs({a_:2,e:3,c:5,eta:7,s:11,la:13}).rank())
so=sp.solve([2*a_*(r+e*x+eta*P)-F,2*a_*e*(r+e*x+eta*P)+2*c*(x+s*P)-G],[r,x],dict=True)[0];V=sp.simplify((F*r+G*x-(a_*(r+e*x+eta*P)**2+c*(x+s*P)**2-la*P**2)).subs(so).subs({F:sp.Rational(1,2),G:b/2}));bb=sp.symbols('beta');V=sp.expand(V.subs(b,bb));want=1/(16*a_)+(bb-e)**2/(16*c)-eta*P/2+la*P**2+s*(e-bb)*P/2;print('   hill = 1/16a + (b-e)^2/16c - (eta/2)|H|^2 + lambda|H|^4 + (s/2)(e-b)|H|^2:',sp.simplify(V-want)==0);print('   size of the Higgs relation: v^2 = eta M^2 / 2 lambda, so eta = %.2e for 246 GeV'%(2*.129*(246.22/2.435e18)**2))
# falls apart: L3 = g3 q (part)^2. Higgs: kinetic y = cosh -> 1 + k6 q ; hill (s/4)(e-b) h^2 ; s e = 24 k H^2 , m^2 = 4 H^2 (large e). dark wave: weight^2 ~ y^2 -> 1 + 2 k6 q
k,m,k6=sp.symbols('k m k6',positive=True);gH=-k6*m**2/4+(24*k*m**2/4)*k6/4;gW=-2*k6*m**2/4;print('3. strength for each part of the Higgs relation / for the dark wave:',sp.factor(gH/gW),' -> dark / Higgs = 4 / (4 (1-6k)^2):',sp.simplify((gW/gH)**2/4*1))
# same hill as in the study (arXiv 2206.05926): (1-Y(1+xi h^2))^2, h_can^2 = Y h^2, against ours for large e
Y,h2,xi=sp.symbols('Y h2 xi');ours=(1-Y)**2+2*k*(1-Y)*h2;theirs=sp.expand((1-Y*(1-xi*h2/Y))**2);print('4. our hill and the one of the study, up to h^4: difference',sp.simplify((ours-theirs).subs(xi,k)+k**2*h2**2))
# only four meetings of two parts of matter with a thing of weight one
import itertools as it
W=dict(Q=('q',1,3,2,1),u=('q',1,3,1,4),d=('q',1,3,1,-2),L=('l',1,1,2,-3),e=('l',1,1,1,-6),n=('l',1,1,1,0));ok=[]
for x_,y_ in it.combinations_with_replacement(W,2):
    for bar in(0,1):                                                 # x-bar y H or x y H ; hypercharge in sixths; H has 3
        for hh in(3,-3,0):
            A,B_=W[x_],W[y_];Yt=(-A[4] if bar else A[4])+B_[4]+hh;tri=(A[2]==B_[2]) if bar else (A[2]==1 and B_[2]==1);left=lambda z:z in'QL';flip=(left(x_)!=left(y_)) if bar else (left(x_)==left(y_));dou=(A[3]*B_[3]*(2 if hh else 1));good=Yt==0 and tri and flip and dou in((4,) if hh==0 and 0 else (4,) if hh else (1,4))
            if good:ok.append((x_+('*' if bar else ''),y_,{3:'H',-3:'H*',0:'nothing'}[hh],'keeps quarks and light parts' if bar and A[0]==B_[0] else 'breaks'))
print('5. two parts of matter and at most one Higgs relation:',ok);print('   those with "nothing" have weight 3 and need a yardstick. So what is left keeps both numbers, and a neutrino that is its own opposite is not allowed:',all(z[3].startswith('keeps') for z in ok if z[2]!='nothing'))
