"""The sign table of the numbers that see themselves again and again."""
import numpy as np
def table(n):                                                  # sign table by doubling: (a,b)(c,d) = (ac - d*b, da + bc*)
    S=np.ones((1,1),int)
    while len(S)<n:
        m=len(S);c=-np.ones(m,int);c[0]=1;T=np.zeros((2*m,2*m),int);T[:m,:m]=S;T[:m,m:]=S.T;T[m:,:m]=S*c[None];T[m:,m:]=-(S.T*c[None]);S=T
    return S
