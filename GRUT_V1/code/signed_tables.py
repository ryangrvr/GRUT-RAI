"""The octonions, by doubling three times."""
import numpy as np
def double(M):
    n=len(M);C=np.diag([1]+[-1]*(n-1)).astype(float);T=np.zeros((2*n,)*3);m=lambda a,b:np.einsum('i,j,ijk',a,b,M)
    for i in range(2*n):
        for j in range(2*n):
            x,y=np.eye(2*n)[i],np.eye(2*n)[j];a,b,c,d=x[:n],x[n:],y[:n],y[n:];T[i,j]=np.r_[m(a,c)-m(C@d,b),m(d,a)+m(b,C@c)]
    return T
A8=double(double(double(np.ones((1,1,1)))))
