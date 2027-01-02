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
def transform():
    m=np.array([[[0,6,0,0],[-1,6,1,0],[0,1,6,-1],[0,0,6,0]]],np.int64)
    for i in range(3):m=np.concatenate([split(r) for r in m])
    d=6*8**3
    assert np.all(m.sum(2)==d) and abs(m).sum(2).max()<=2*d
    return m,d**3
def verify(row):
    M,D=transform()
    N,L=map(int,row['id'].split('_')[:2])
    assert N in (48,64,96) and L==16
    rate=N*8//L # number of subcells per unit distance
    U=np.array(row['values'],np.int64)
    assert U.min()>=-60000 and U.max()<=60000
    # Tensor transform size bounded by 8 D max|U|. Derivative numerator bounded by 6 rate times this.
    assert 6*rate*8*D*60000<2**63
    j=9*rate//20+1
    i=np.indices((2*j,)*3).reshape(3,-1).T-j
    i=i[(20**2*(np.maximum(i,-1-i)**2).sum(1)) <= (rate*9)**2]
    n=U.shape[1]//2
    assert U.shape==(3,2*n+1,2*n+1,2*n+1)
    lowerQ=10**8
    lowerV=[10**8]*2
    for b in range(0,len(i),900):
        ix=i[b:b+900];offset=ix//8+n
        assert offset.min()>=1 and offset.max()<=2*n-2
        transforms=M[ix%8].transpose(1,0,2,3)
        a,c,d=[q[:,None]+np.arange(-1,3) for q in offset.T]
        def coeff(A):
            data=A[a[:,:,None,None],c[:,None,:,None],d[:,None,None,:]]
            return np.einsum('bix,bjy,bkz,bxyz->bijk',*transforms,data,optimize=True)
        q=coeff(U[0]);lowerQ=min(lowerQ,int(q.min())//D)
        grad2=0
        for k in (1,2,3):
            e,f,g=np.moveaxis(np.diff(q,axis=k),k,0)
            z=rate*np.stack((3*e,e+2*f,2*f+g,3*g),axis=k)
            upper=(abs(z)+D-1)//D
            assert upper.max()<10**8
            grad2=grad2+upper**2
        for m in (0,1):
            low=coeff(U[m+1])//D
            # Squared comparison controls the exact integer claim. Floating point only estimates a lower bound for reporting.
            assert low.min()>=2700 and np.all((low-2700)**2>=grad2),row['id']
            v=int(np.floor(np.min(low-np.sqrt(grad2))))
            while np.any((low-v)**2<grad2) or v>low.min():v-=1
            lowerV[m]=min(lowerV[m],v)
    assert lowerQ>=5000,row['id']
    return [row['id'],len(i),lowerQ/100,*[v/100 for v in lowerV]]
def upper_time():
    # q'' = l q^3 - G q, start at 50 with speed 27, end at 445.
    l=F(585,100000);G=F(41,10);n=4096;step=F(395,n)
    assert l*50**2>G
    tot=0
    for i in range(n):
        q=50+i*step
        v2=27**2+(q*q-2500)*(l*(q*q+2500)/2-G)
        # ceil(10^12 / sqrt(v2)), computed only with integers
        tot+=math.isqrt((10**24*v2.denominator-1)//v2.numerator)+1
    t=step*tot/10**12
    assert t<F(9,20)
    return t
if __name__=='__main__':
    assert __debug__
    print('Upper time',float(upper_time()), flush=True)
    rows=[json.loads(s) for s in Path('patches.jsonl').read_text().splitlines()]
    assert len({r['id'] for r in rows})==len(rows)==22
    with open('enclosure.csv','w') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(['id','cells','Q_lower','P_minus_gradient_lower','centered_minus_gradient_lower'])
        for row in rows:
            x=verify(row);print(x,flush=True);out.writerow(x);f.flush()
