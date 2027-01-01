"""How two things are joined when the parts are doubled."""
import numpy as np
def conj(a):b=-a;b[0]=a[0];return b
def mul(a,b,g=-1):
    n=len(a)//2
    if n==0:return a*b
    p,q,c,d=a[:n],a[n:],b[:n],b[n:];return np.concatenate([mul(p,c)+g*mul(conj(d),q),mul(d,p)+mul(q,conj(c))])
