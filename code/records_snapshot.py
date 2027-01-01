"""One moment, one table of relations, mixed up and without names. What does it tell?   python records_snapshot.py"""
import numpy as np
from scipy.optimize import brentq
rg=np.random.default_rng(6)
def world(M=1.,m=0.,N=40,K=1,bump=False,rate=1.,along=False):                  # around a star, r = 6 ... 15; two halves on places that alternate q0 g0 q1 g1 ...
    f=lambda r:1-2*M/r;tor=lambda r:r+(2*M*np.log(r/(2*M)-1) if M else 0);x=np.linspace(tor(6.),tor(15.),2*N);R=np.array([brentq(lambda r:tor(r)-a,5.99,15.01) for a in x]);u=np.sqrt(f(R))*rate
    if bump:z=(R-10)/4;b=np.where(abs(z)<1,1+.02*np.exp(1-1/np.maximum(1-z*z,1e-9)),1.);u=u*b;Rr=R*b;m=m/b if along else m
    else:Rr=R
    h=x[2]-x[0];W=K*u/Rr;H=np.zeros((2*N,2*N))
    for i in range(2*N-1):s=1 if i%2==0 else -1;H[i,i+1]=H[i+1,i]=s*rate/h+(W[i]+W[i+1])/4                  # q-g and g-q
    H+=np.diag(m*u*np.where(np.arange(2*N)%2,1.,-1.));w,V=np.linalg.eigh(H);return (V*np.sign(w))@V.T,u,Rr,h
def mix(S):p=rg.permutation(len(S));s=rg.choice([-1.,1.],len(S));return (S*np.outer(s,s))[np.ix_(p,p)]
def read(S):                                                        # only the table. 1. who is next to whom  2. which rule of motion leaves the table as it is
    n=len(S);A=abs(S-np.diag(np.diag(S)));ii,jj=np.triu_indices(n,1);o=np.argsort(-A[ii,jj])[:n-1];nb=[[] for _ in range(n)]
    for a in o:nb[ii[a]].append(jj[a]);nb[jj[a]].append(ii[a])
    ends=[k for k in range(n) if len(nb[k])==1]
    if len(ends)!=2 or max(map(len,nb))>2:return None
    P=[ends[0]];last=-1
    while len(P)<n:
        c=[k for k in nb[P[-1]] if k!=last]
        if not c:return None
        last=P[-1];P.append(c[0])
    best=None
    for path in(P,P[::-1]):
        T=S[np.ix_(path,path)].copy();s=np.ones(n)
        rows=[]                                                        # unknown: d_i (own) and e_i (next); H S = S H
        for k in range(n):D=np.zeros((n,n));D[k,k]=1;rows.append((D@T-T@D).ravel())
        for k in range(n-1):D=np.zeros((n,n));D[k,k+1]=D[k+1,k]=1;rows.append((D@T-T@D).ravel())
        B=np.array(rows).T;w,V=np.linalg.eigh(B.T@B);best=(w,V,T);break
    return best,P
def decode(S,K=1):
    q=read(mix(S))
    if q is None:return None
    (w,V,T),P=q;n=len(P);null=V[:,:2];one=np.r_[np.ones(n),np.zeros(n-1)];c=null.T@one;v=null@np.array([-c[1],c[0]]);d,e=v[:n],v[n:]                       # the part that is not simply "do nothing"
    d=d-np.mean((d[:-1]+d[1:])/2);e=abs(e);S0=(np.r_[e[0],(e[:-1]+e[1:])/2,e[-1]]);a=e[:-1];b=e[1:];D=np.where(np.arange(n-2)%2==0,a-b,b-a)/(a+b);mu=abs(d[1:-1])/(a+b)*2               # W h/2 and m u h , at the inner places
    return w[:4],D,mu
S,u,R,h=world();S2,u2,R2,_=world(bump=True);print('1. without weight, two worlds with other clocks (near 10: %.4f and %.4f) and other sizes: tables differ by %.0e'%(u[np.argmin(abs(R-10))],u2[np.argmin(abs(R-10))],abs(S-S2).max()))
for m in(.5,1.):
    S,u,R,h=world(m=m);S2,u2,R2,_=world(m=m,bump=True);print('2. with weight %.1f the tables of the two worlds differ by %.0e'%(m,abs(S-S2).max()))
    for nm,(s,u_,R_) in dict(star=(S,u,R),other=(S2,u2,R2)).items():
        q=decode(s)
        if q is None:print('   no chain found');continue
        w,D,mu=q;sg=np.sign(np.median(D));D=D*sg;L=mu/D/2*1.;t=slice(2,-2);ro,uo=R_[1:-1],u_[1:-1]
        if np.corrcoef(mu,uo)[0,1]<np.corrcoef(mu[::-1],uo)[0,1]:mu=mu[::-1];L=L[::-1]
        size=L/m;k=np.median(uo/mu);print('   %s: only one rule of motion leaves the table as it is: %s; size read / size put in: %.4f to %.4f; clocks, up to one common factor: %.4f to %.4f'%(nm,['%.0e'%x for x in w],(size/ro)[t].min(),(size/ro)[t].max(),(mu*k/uo)[t].min(),(mu*k/uo)[t].max()))
S,u,R,h=world(m=1.);S3,u3,_,_=world(m=1.,rate=1.7);print('3. all clocks 1.7 times as fast: tables differ by %.0e  -> this one number needs a second reading'%abs(S-S3).max())
bad=sum(read(mix((lambda q:(q*np.sign(np.arange(80)-39.5))@q.T)(np.linalg.qr(rg.normal(size=(80,80)))[0]))) is None for _ in range(20));print('   tables made at random in which no chain is found: %d of 20'%bad)
print('4. the reviewer: if weight goes along with the room (R b, clocks b, weight / b), the tables of the two worlds differ by',['%.0e'%abs(world(m=m)[0]-world(m=m,bump=True,along=True)[0]).max() for m in(.2,.5,1.,2.)])
for nm,x in(('today',0.),('at the end of the burst',1.155),('when our waves were made',74.)):b=1.02;print('   the edge holds %.3f in 100 more in the second world, %s'%(100*(b*b*(1+x/b/b)/(1+x)-1),nm))
