"""Do places (sixth look) and the law of gravity (made of steps) fit together?   python join.py
Places say what light can reach. Gravity bends. The part of bending that changes what light can reach is Weyl's; the rest is only size."""
import sympy as sp
t,c,h,f,r,M,m=sp.symbols('t chi theta phi r M m',positive=True)
def curv(g,x):
    n=4;gi=g.inv();G=[[[sum(gi[a,d]*(sp.diff(g[d,b],x[k])+sp.diff(g[d,k],x[b])-sp.diff(g[b,k],x[d])) for d in range(n))/2 for k in range(n)] for b in range(n)] for a in range(n)]
    Rm=lambda a,b,k,l:sp.diff(G[a][b][l],x[k])-sp.diff(G[a][b][k],x[l])+sum(G[a][k][e]*G[e][b][l]-G[a][l][e]*G[e][b][k] for e in range(n))
    R4=[[[[sp.simplify(sum(g[a,e]*Rm(e,b,k,l) for e in range(n))) for l in range(n)] for k in range(n)] for b in range(n)] for a in range(n)]
    Ric=sp.Matrix(n,n,lambda b,l:sp.simplify(sum(gi[a,k]*R4[a][b][k][l] for a in range(n) for k in range(n))));S=sp.simplify(sum(gi[a,b]*Ric[a,b] for a in range(n) for b in range(n)))
    W=lambda a,b,k,l:sp.simplify(R4[a][b][k][l]-(g[a,k]*Ric[b,l]-g[a,l]*Ric[b,k]-g[b,k]*Ric[a,l]+g[b,l]*Ric[a,k])/2+S*(g[a,k]*g[b,l]-g[a,l]*g[b,k])/6)
    return Ric,S,[W(a,b,k,l) for a in range(n) for b in range(a) for k in range(n) for l in range(k)]
x=(t,c,h,f);ball=lambda A:sp.diag(-1,A**2,A**2*sp.sin(c)**2,A**2*sp.sin(c)**2*sp.sin(h)**2)
for nm,A in(('our empty space, cosh t',sp.cosh(t)),('another one that grows, 1+t^2',1+t**2)):
    g=ball(A);Ric,S,W=curv(g,x);E=(Ric-S/2*g);La=sp.symbols('Lambda');sol=sp.simplify(-E[0,0]/g[0,0]);ok=all(sp.simplify(E[i,i]+sol*g[i,i])==0 for i in range(4));print('%-32s empty and right for the law of gravity: %s'%(nm,('yes, with Lambda = %s'%sol) if ok and sol.is_number else 'no'),'| changes what light can reach:',any(w!=0 for w in W))
A=sp.Function('a')(t);g=ball(A);Ric,S,W=curv(g,x);print('evenly filled space, any size a(t):  changes what light can reach:',any(sp.simplify(w)!=0 for w in W),'| so only the size is left, and the law fixes it: 3((a\'/a)^2+1/a^2) - Lambda = 8 pi G rho:',sp.simplify((Ric-S/2*g)[0,0]-3*(sp.diff(A,t)**2+1)/A**2)==0)
F=1-2*M/r;g=sp.diag(-F,1/F,r**2,r**2*sp.sin(h)**2);Ric,S,W=curv(g,(t,r,h,f));print('around a star:                       changes what light can reach:',any(w!=0 for w in W),'| by',[w for w in W if w!=0][0])
