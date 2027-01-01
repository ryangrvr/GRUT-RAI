"""A star: facts are compared from place to place. Law, field and tide.   python star.py"""
import sympy as sp
t,r,th,ph,l=sp.symbols('t r theta phi l',positive=True);x=(t,r,th,ph);N,f,A,B=[sp.Function(k)(r) for k in 'NfAB'];s_=sp.sin(th);eta=sp.diag(-1,1,1,1)
# one-forms as lists of four; two-forms as 4x4 antisymmetric; steps e and turnings w are independent of each other
E=[[N*sp.sqrt(f),0,0,0],[0,1/sp.sqrt(f),0,0],[0,0,r,0],[0,0,0,r*s_]];z=[0]*4
def turn(a01,b12,b13,c23):
    W=[[z]*4 for _ in range(4)]
    for (a,b),v in(((0,1),a01),((1,2),b12),((1,3),b13),((2,3),c23)):W[a][b]=v;W[b][a]=[-k for k in v]
    return W                                                      # w^{ab}, both indices up
W=turn([A,0,0,0],[0,0,-B,0],[0,0,0,-B*s_],[0,0,0,-sp.cos(th)])
d=lambda w:[[sp.diff(w[n],x[m])-sp.diff(w[m],x[n]) for n in range(4)] for m in range(4)];wed=lambda a,b:[[a[m]*b[n]-a[n]*b[m] for n in range(4)] for m in range(4)];add=lambda *L:[[sum(k[m][n] for k in L) for n in range(4)] for m in range(4)];mul=lambda c,a:[[c*a[m][n] for n in range(4)] for m in range(4)]
def left(E,W):                                                    # what is left over after a small circle: F^{ab} = R^{ab} - e^a e^b / l^2, and T^a / l
    R=[[add(d(W[a][b]),*[mul(eta[c,c],wed(W[a][c],W[c][b])) for c in range(4)]) for b in range(4)] for a in range(4)];F=[[add(R[a][b],mul(-1/l**2,wed(E[a],E[b]))) for b in range(4)] for a in range(4)];T=[add(d(E[a]),*[mul(eta[c,c],wed(W[a][c],E[c])) for c in range(4)]) for a in range(4)];return F,T
F,T=left(E,W);four=lambda P,Q:sum(sp.LeviCivita(m,n,p,q)*P[m][n]*Q[p][q] for m in range(4) for n in range(4) for p in range(4) for q in range(4))/4
one=sp.simplify(sum(sp.LeviCivita(a,b,c,e)*four(F[a][b],F[c][e]) for a in range(4) for b in range(4) for c in range(4) for e in range(4)));two=sp.simplify(sum(eta[a,a]*eta[b,b]*four(F[a][b],F[a][b]) for a in range(4) for b in range(4))/1+2*0);tt=sp.simplify(sum(eta[a,a]*four(T[a],T[a]) for a in range(4)))
print('2. laws made only of what is left over after a circle, and of the place itself: three. Two of them for a round star at rest:',two,'and',tt,'(they say nothing about it). The third:')
L=sp.simplify(one/s_);print('   L =',sp.factor(L))
eq=[sp.simplify(sp.diff(L,q)-sp.diff(sp.diff(L,sp.diff(q,r)),r)) for q in(A,B,N,f)];M=sp.symbols('M');g=1-2*M/r-r**2/l**2;b=sp.sqrt(g);a=sp.sqrt(g)*sp.diff(sp.sqrt(g),r)
bs=sp.solve(eq[0],B);print('3. the law itself says how the turning hangs on the step: B =',[sp.simplify(k) for k in bs])
B1=sp.sqrt(f);e3=sp.simplify(eq[2].subs(B,B1).doit());print('   and then the size of the steps: 0 =',sp.factor(e3));u=sp.Function('u')(r);h=sp.simplify(e3.subs(f,1-u/r-r**2/l**2).doit());print('   with f = 1 - u/r - r^2/l^2 it says 0 =',sp.factor(h),'  so u is one number, the amount of the star')
val=[sp.simplify(k.subs({A:a*1,B:b,N:1,f:g}).doit()) for k in eq];print('   all four parts of the law hold for f = 1 - 2M/r - r^2/l^2:',val==[0]*4)
S=lambda Q:Q.subs({A:a,B:b,N:1,f:g}).doit();inv=[1/(sp.sqrt(g)),sp.sqrt(g),1/r,1/(r*s_)];tide=[sp.simplify(-S(F[0][k][0][k])*inv[0]*inv[k]) for k in(1,2,3)]
C2=sp.simplify(sum(eta[p,p]*eta[q,q]*eta[a_,a_]*eta[b_,b_]*(S(F[a_][b_][p][q])*inv[p]*inv[q])**2 for a_ in range(4) for b_ in range(4) for p in range(4) for q in range(4)));tor=all(sp.simplify(S(T[k][m][n]))==0 for k in range(4) for m in range(4) for n in range(4))
print('   tide towards the star and across:',tide,'| all together squared:',C2,'| nothing left over for M = 0:',all(sp.simplify(S(F[p][q][m][n]).subs(M,0))==0 for p in range(4) for q in range(4) for m in range(4) for n in range(4)),'| steps close:',tor)
# waves: two patterns, both ways of turning ------------------------------------------------------------------------------------------------------------
U,V,X,Y=sp.symbols('u v x y',real=True);a1,a2=[sp.Function(k)(U) for k in('a1','a2')];x=(U,V,X,Y);Hh=a1*(X**2-Y**2)+2*a2*X*Y;q2=sp.sqrt(2);E=[[(1-Hh/2)/q2*1,1/q2,0,0],[(1+Hh/2)/q2*(-1),1/q2,0,0],[0,0,1,0],[0,0,0,1]]
E=[[(1-Hh)/q2,1/q2,0,0],[(-1-Hh)/q2,1/q2,0,0],[0,0,1,0],[0,0,0,1]];gm=sp.simplify(sum((eta[k,k]*sp.Matrix(4,4,lambda m,n:E[k][m]*E[k][n]) for k in range(4)),sp.zeros(4)))
gi=gm.inv();Ch=lambda k,m,n:sum(gi[k,c]*(sp.diff(gm[c,m],x[n])+sp.diff(gm[c,n],x[m])-sp.diff(gm[m,n],x[c])) for c in range(4))/2
Rm=lambda k,b_,m,n:sp.simplify(sum(gm[k,c]*(sp.diff(Ch(c,b_,n),x[m])-sp.diff(Ch(c,b_,m),x[n])+sum(Ch(c,m,j)*Ch(j,b_,n)-Ch(c,n,j)*Ch(j,b_,m) for j in range(4))) for c in range(4)))
P=sp.Matrix(2,2,lambda p,q:Rm(2+p,0,2+q,0));Ric=[sp.simplify(sum(gi[p,q]*Rm(p,m,q,n) for p in range(4) for q in range(4))) for m in range(4) for n in range(4)];print('5. waves (in space without growth of its own): the law holds for any two patterns a1, a2:',all(k==0 for k in Ric),'| what is left over across the path:',P.tolist(),'-> two that do not depend on each other; a1 + i a2 turns one way, a1 - i a2 the other, and both are there')
