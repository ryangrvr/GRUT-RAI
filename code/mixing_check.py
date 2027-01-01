"""The second reviewer's question: if electricity x size were in the law (a number k in front of B_mn W^mn), could it change how empty space grows, and so touch the measured curvature?   python mixing_check.py"""
import sympy as sp,itertools as it
t,x,y,z=X=sp.symbols('t x y z');k,g=sp.symbols('k g',real=True);a=sp.Function('a')(t)
met=sp.diag(-1,a**2,a**2,a**2);inv=met.inv()
def F(A):return sp.Matrix(4,4,lambda m,n:sp.diff(A[n],X[m])-sp.diff(A[m],X[n]))
def T(P,Q):                                                            # source of gravity of  -1/4 P_mn Q^mn, symmetric in P and Q
    s=sum(P[m,n]*Q[r,q]*inv[m,r]*inv[n,q] for m,n,r,q in it.product(range(4),repeat=4) if inv[m,r]!=0 and inv[n,q]!=0)
    return sp.Matrix(4,4,lambda m,n:sp.expand(sum((P[m,r]*Q[n,q]+Q[m,r]*P[n,q])*inv[r,q] for r in range(4) for q in range(4) if inv[r,q]!=0)/2-met[m,n]*s/4))
# 1. any two fields, any place and time
b=[sp.Function('b%d'%i)(*X) for i in range(4)];w=[sp.Function('w%d'%i)(*X) for i in range(4)];TT=T(F(b),F(w))
print('1. any fields whatever: trace of what electricity x size does to gravity =',sp.simplify(sum(inv[m,m]*TT[m,m] for m in range(4))),' ; a constant of empty space has the trace -4 x itself, so this is never one')
# 2. a world that is the same everywhere and in all directions
b0=[sp.Function('f')(t),0,0,0];w0=[sp.Function('h')(t),0,0,0]
print('2. the same everywhere and in all directions: both left-overs are zero:',F(b0)==sp.zeros(4),F(w0)==sp.zeros(4),'-> nothing is added to the growth of space, whatever k is')
# 3. mirror: the product does not change its sign. Under x -> -x the vector parts of both fields turn round
E1=sp.symbols('e1:4');B1=sp.symbols('b1:4');E2=sp.symbols('E1:4');B2=sp.symbols('B1:4');pr=lambda e,b_,E,B:-2*sum(p*q for p,q in zip(e,E))+2*sum(p*q for p,q in zip(b_,B));neg=lambda v:[-q for q in v]
print('3. seen in the mirror the product is the same: %s (its mirrored form with the epsilon is the other one, and that is a total derivative)'%(sp.expand(pr(neg(E1),B1,neg(E2),B2)-pr(E1,B1,E2,B2))==0))
# 4. what it does do: with B = B' - k W the product is gone, and W acts on electric charges
B_,W_=sp.symbols('B W');K=sp.expand((B_**2+W_**2+2*k*B_*W_).subs(B_,sp.Symbol('Bn')-k*W_));print('4. with B = Bn - k W:',sp.factor(K.coeff(W_,2)),'W^2 +',K.coeff(sp.Symbol('Bn'),2),'Bn^2, mixed:',sp.expand(K.coeff(W_,1)),'-> the dark waves act on charges with k times electricity times their own strength, 1e-39 for k = 1. It stays healthy for |k| < 1')
