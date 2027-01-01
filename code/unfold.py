"""Nothing, seeing itself: how far does it unfold?   python unfold.py
Start with one thing that gives itself back: 1 x 1 = 1. To see itself, a thing is set beside its own mirror image: (a, b). There is one way to join
such pairs that keeps the old things as they were, with a sign s that is free: (a,b)(c,d) = (ac + s d*b, da + bc*).
Asked at each step: can two somethings joined give nothing?"""
import itertools,json
import numpy as np
def double(M,C,s):
    n=len(M);T=np.zeros((2*n,)*3);m=lambda a,b:np.einsum('i,j,ijk',a,b,M);E=np.eye(2*n)
    for i in range(2*n):
        for j in range(2*n):a,b,c,d=E[i][:n],E[i][n:],E[j][:n],E[j][n:];T[i,j]=np.r_[m(a,c)+s*m(C@d,b),m(d,a)+m(b,C@c)]
    return T,np.block([[C,np.zeros((n,n))],[np.zeros((n,n)),-np.eye(n)]])
def nothing(M):                                              # two somethings e_i +- e_j and e_k +- e_l whose product is nothing (or a proof by rank that there are none)
    n=len(M);c=0;first=None
    P=[(i,j,t) for i in range(n) for j in range(i+1,n) for t in(1,-1)];V=np.array([np.eye(n)[i]+t*np.eye(n)[j] for i,j,t in P])
    if n==1:return 0,None
    Q=np.einsum('pi,qj,ijk->pqk',V,V,M);z=np.argwhere(abs(Q).max(2)<1e-12);return len(z),(tuple(P[z[0][0]]),tuple(P[z[0][1]])) if len(z) else None
def props(M,C):
    n=len(M);r=np.random.default_rng(1);x,y,z=r.normal(size=(3,n));m=lambda a,b:np.einsum('i,j,ijk',a,b,M);e=lambda a,b:np.allclose(a,b);w=max(abs(np.linalg.norm(m(a,b))-np.linalg.norm(a)*np.linalg.norm(b)) for a,b in r.normal(size=(200,2,n)))
    return dict(mirror=e(C@x,x),order=e(m(x,y),m(y,x)),group=e(m(m(x,y),z),m(x,m(y,z))),sizes=w<1e-9)
L=[(np.ones((1,1,1)),np.eye(1),'')];out={}
print('parts | signs of the mirrors | two somethings that give nothing')
for step in range(4):
    N=[]
    for M,C,h in L:
        for s,k in((-1,'-'),(1,'+')):
            T,D=double(M,C,s);z,ex=nothing(T);N.append((T,D,h+k));out[h+k]=int(z)
            if h.strip('-')=='':print('%5d | %-20s | %s'%(len(T),h+k,'never' if z==0 else 'yes, for instance e%d%+de%d with e%d%+de%d'%(ex[0][0],ex[0][2],ex[0][1],ex[1][0],ex[1][2],ex[1][1])))
    L=[x for x in N if out[x[2]]==0] or N
print('once a mirror has a plus, does it ever get better? ',all(out[k]>0 for k in out if '+' in k))
M,C=np.ones((1,1,1)),np.eye(1)
print('what is still so: its own mirror image | order does not matter | grouping does not matter | sizes fit')
for s in range(6):
    p=props(M,C);print('%4d parts:'%len(M),' '.join('%5s'%('yes' if p[k] else 'no') for k in('mirror','order','group','sizes')))
    if s<5:M,C=double(M,C,-1)
json.dump(out,open('unfold.json','w'),indent=1)
