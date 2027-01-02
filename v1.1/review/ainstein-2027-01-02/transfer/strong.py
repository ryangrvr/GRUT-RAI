"""Integer check of the rounded local initial-data inequalities and ODE crossing time.
Depends only on NumPy and the Python standard library. No solver or file downloads."""
from pathlib import Path
import json, csv, math
from fractions import Fraction as F
import numpy as np
def split(m):
    a,b,c,d=m
    mid=a+3*b+3*c+d
    return np.stack([8*a,4*(a+b),2*(a+2*b+c),mid,mid,2*(b+2*c+d),4*(c+d),8*d]).reshape(2,4,4)
def transform(level):
    m=np.array([[[0,6,0,0],[-1,6,1,0],[0,1,6,-1],[0,0,6,0]]],np.int64)
    for i in range(level):m=np.concatenate([split(r) for r in m])
    d=6*8**level
    assert np.all(m.sum(2)==d) and abs(m).sum(2).max()<=2*d
    return m,d**3
def verify(row):

    N,L=map(int,row['id'].split('_')[:2])
    assert N in (48,64,96) and L==16
    level=3 if N==96 else 4
    div=2**level
    M,D=transform(level)
    radius=44 if N==64 and "_7_grid_" in row['id'] else 48
    rate=N*div//L # number of subcells per unit distance
    U=np.array(row['values'],np.int64)
    assert U.min()>=-60000 and U.max()<=60000
    # Tensor transform size bounded by 8 D max|U|. Derivative numerator bounded by 6 rate times this.
    assert 8*D*60000<2**63
    j=radius*rate//100+1
    i=np.indices((2*j,)*3).reshape(3,-1).T-j
    i=i[(100**2*(np.maximum(i,-1-i)**2).sum(1)) <= (rate*radius)**2]
    n=U.shape[1]//2
    assert U.shape==(3,2*n+1,2*n+1,2*n+1)
    lowerQ=10**8
    lowerV=[10**8]*2
    for b in range(0,len(i),900):
        ix=i[b:b+900];offset=ix//div+n
        assert offset.min()>=1 and offset.max()<=2*n-2
        transforms=M[ix%div].transpose(1,0,2,3)
        a,c,d=[q[:,None]+np.arange(-1,3) for q in offset.T]
        def coeff(A):
            data=A[a[:,:,None,None],c[:,None,:,None],d[:,None,None,:]]
            return np.einsum('bix,bjy,bkz,bxyz->bijk',*transforms,data,optimize=True)
        q=coeff(U[0]);lowerQ=min(lowerQ,int(q.min())//D)
        # Reduce before differencing to avoid int64 overflow. Each scaled ordinate has error in [0,1).
        scale=D//32768
        q=q//32768
        assert D==32768*scale and 6*rate*8*60000*scale < 2**63
        grad2=0
        for k in (1,2,3):
            e,f,g=np.moveaxis(np.diff(q,axis=k),k,0)
            z=rate*np.stack((3*e,e+2*f,2*f+g,3*g),axis=k)
            upper=(abs(z)+3*rate+scale-1)//scale
            assert upper.max()<10**8
            grad2=grad2+upper**2
        for m in (0,1):
            low=coeff(U[m+1])//D
            # Squared comparison controls the exact integer claim. Floating point only estimates a lower bound for reporting.
            assert low.min()>0
            v=int(np.floor(np.min(low-np.sqrt(grad2))))
            while np.any((low-v)**2<grad2) or v>low.min():v-=1
            lowerV[m]=min(lowerV[m],v)
    assert lowerQ>=4500 and min(lowerV)>0
    return [row['id'],len(i),level,radius/100,lowerQ/100,*[v/100 for v in lowerV]]
# Exact left sums. Use integer numerators over a common denominator at all grid points.
def upper_time(q,p):
    l=F(58,10000);G=F(42,10);n=65536;step=(4500-q)/n
    assert l*q*q>G and p>0
    # q(i)^2 - q^2 = (2 q i h + i^2 h^2), v² = p² + (l q²-G) diff + l/2 diff²
    d=l*q*q-G
    co=[p*p,d*2*q*step,(d+2*l*q*q)*step**2,2*l*q*step**3,l*step**4/2]
    den=math.lcm(*(z.denominator for z in co))
    a,b,c,e,f=[int(z*den) for z in co]
    tot=0
    for i in range(n):
        v2=a+i*(b+i*(c+i*(e+i*f)))
        tot+=math.isqrt((10**24*den-1)//v2)+1
    return step*tot/10**12
if __name__=='__main__':
    assert __debug__
    rows=[json.loads(s) for s in Path('patches.jsonl').read_text().splitlines()]
    assert len({r['id'] for r in rows})==len(rows)==22
    import multiprocessing as mp
    with open('strong.csv','w') as f,mp.get_context('fork').Pool(5) as pool:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('id cells level radius Q raw centered time margin'.split())
        for x in pool.imap(verify,rows):
            T=upper_time(F(str(x[4])),F(str(min(x[5:7]))))
            margin=F(str(x[3]))-T
            assert margin>0
            out.writerow([*x,float(T),float(margin)]);f.flush()
            print(x[0],float(margin),flush=True)
