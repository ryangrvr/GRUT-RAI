"""Is there order inside endless disorder, and how large can it be?   python islands.py
The numbers that see themselves again and again: 1, 2, 4, 8, 16, 32 ... parts. From 16 on two somethings can give nothing. e_i e_j = sign(i,j) e_(i xor j)."""
import json
import numpy as np
def table(n):                                                  # sign table by doubling: (a,b)(c,d) = (ac - d*b, da + bc*)
    S=np.ones((1,1),int)
    while len(S)<n:
        m=len(S);c=-np.ones(m,int);c[0]=1;T=np.zeros((2*m,2*m),int);T[:m,:m]=S;T[:m,m:]=S.T;T[m:,:m]=S*c[None];T[m:,m:]=-(S.T*c[None]);S=T
    return S
r=np.random.default_rng(3);out={}
def mul(S,x,y):n=len(S);k=np.arange(n)[:,None]^np.arange(n)[None];return np.bincount(k.ravel(),(S*np.outer(x,y)).ravel(),n)
S=table(8);x,y=r.normal(size=(2,8));assert abs(np.linalg.norm(mul(S,x,y))-np.linalg.norm(x)*np.linalg.norm(y))<1e-12
print('what a single thing can establish by itself, in 2^k parts: x*x is made of 1 and x only, and sizes fit there');
for n in(16,64,256):
    S=table(n);x=r.normal(size=n);e=np.eye(n)[0];q=mul(S,x,x);d=q-(2*x[0]*x-(x@x)*e);y=.3*e+1.7*x;print('   %3d parts: %.0e, %.0e'%(n,abs(d).max(),abs(np.linalg.norm(mul(S,x,y))-np.linalg.norm(x)*np.linalg.norm(y))))
def ordered(S,E):                                              # do sizes fit on the span of the parts E (closed under xor)?
    E=np.array(E);s=S[np.ix_(E,E)];k=len(E)
    for a in range(k):
        for b in range(a):
            for c in range(k):
                for d in range(c):
                    if E[a]^E[c]==E[b]^E[d] and E[a]^E[c]!=E[a]^E[d]:
                        if s[a,c]*s[b,d]+s[a,d]*s[b,c]!=0 and E[a]^E[d]==E[b]^E[c]:return False
    return True
def groups(n,dim):                                             # all sets of 2^dim parts that are closed and contain the 1
    seen=set()
    def go(G,d,start):
        if d==0:seen.add(G);return
        for v in range(start,n):
            if v not in G and v==min(v^g for g in G):go(tuple(sorted(G+tuple(v^g for g in G))),d-1,v+1)
    go((0,),dim,1);return seen
print('islands made of whole parts:  in all | sets of 4 with order | sets of 8 with order | sets of 16')
for n in(8,16,32,64):
    S=table(n);row=[]
    for d in(2,3,4):
        if 2**d>n or(n==64 and d==4):row.append('-');continue
        g=groups(n,d);k=sum(ordered(S,G) for G in g);row.append('%d of %d'%(k,len(g)));out[f'{n},{2**d}']=[int(k),len(g)]
    print('   %3d parts: %s'%(n,' | '.join(row)),flush=True)
print('two things taken at random: do sizes still fit?')
for n in(8,16,32,64,256):
    S=table(n);v=[abs(np.linalg.norm(mul(S,a/np.linalg.norm(a),b/np.linalg.norm(b)))-1) for a,b in r.normal(size=(300,2,n))];print('   %3d parts: off by %.3f on the average'%(n,np.mean(v)))
json.dump(out,open('islands.json','w'),indent=1)
