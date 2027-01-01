"""One order, two stars: what the looks make by themselves, and whether there is a five in it.   python order_looks.py"""
import itertools as it,math
from collections import Counter
import numpy as np
from islands_table import table
# 2. what the looks make ----------------------------------------------------------------------------------------------------------------------------------------------
def renamings(n):                                                 # exchanges of the parts, with sign, that leave the table alone
    T=table(n);XO=np.arange(n)[:,None]^np.arange(n);cnt=0;orders=Counter();res=[]
    def ext(M,b):                                                 # M: part -> (sign, part) for parts < b; add part b
        nonlocal cnt
        if b==n:res.append(M);return
        used={v[1] for v in M.values()}
        for p in range(1,n):
            if p in used:continue
            for s in(1,-1):
                N=dict(M);N[b]=(s,p);ok=True
                for a in range(1,b):
                    x,y=M[a];N[a^b]=(x*s*int(T[y,p])*int(T[a,b]),y^p)
                if len({v[1] for v in N.values()})<2*b:continue
                k=2*b;P=np.array([N[a][1] for a in range(k)]);Q=np.array([N[a][0] for a in range(k)]);ok=(T[np.ix_(P,P)]*Q[:,None]*Q==Q[XO[:k,:k]]*T[:k,:k]).all() and (P[XO[:k,:k]]==P[:,None]^P).all()
                if ok:ext(N,2*b)
    ext({0:(1,0)},1);return res
def order(M):
    k=1;P=M;n=len(M);idt={a:(1,a) for a in range(n)}
    while P!=idt:P={a:(P[a][0]*M[P[a][1]][0],M[P[a][1]][1]) for a in P};k+=1
    return k
fac=lambda n:' x '.join('%d^%d'%(p,e) for p in(2,3,5,7,11,13) for e in[next(e for e in range(40) if n%p**(e+1))] if e)
for n in(4,8,16,32):
    R=renamings(n);print('2. %2d parts: with their opposites %d = 2^%d things, each comes back after 1, 2 or 4 steps; exchanges that leave the rules alone: %d = %s; one that comes back after five: %s'%(n,2*n,int(math.log2(2*n)),len(R),fac(len(R)),any(order(M)%5==0 for M in R)),flush=True)
c=0;five=0;pair=np.zeros((6,6),int)
for a in(0,2,4):pair[a,a+1]=1;pair[a+1,a]=-1
for p in it.permutations(range(6)):
    q=pair[np.ix_(p,p)]
    if not (abs(q)==abs(pair)).all():continue
    for s in it.product((1,-1),repeat=6):
        z=q*np.outer(s,s)
        if (z==pair).all() or (z==-pair).all():c+=1
print('   nine changes: all alike as to doing one after the other, so their even exchanges, doubled, are %d, and any five of them give 120. But color ties six of them into three pairs; exchanges that keep this: %d = %s, no five'%(math.factorial(9),c,fac(c)))
