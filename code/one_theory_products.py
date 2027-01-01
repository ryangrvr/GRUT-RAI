"""Every product of two left-overs that needs no size: is one missing in the law?   python one_theory_products.py
One had not been named before: the change of size W times the lopsided part of the turning R_[ab]. Its form of motion is looked at in all 24 numbers of the turning, with any amount of W x W beside it.
(The curvature holds no time derivative of w_0. The lengthwise twist does. Leaving w_0 out makes the product look harmless. That was my first, wrong try.)"""
import numpy as np,itertools as it
et=np.diag([-1.,1,1,1]);pr=list(it.combinations(range(4),2));n=24
def parts(x):                                                        # x: d/dt of w_m^{ab}, m = 0..3
    w=np.zeros((4,4,4))
    for m in range(4):
        for j,(a,b) in enumerate(pr):w[m,a,b]=x[6*m+j];w[m,b,a]=-x[6*m+j]
    wl=np.einsum('mab,bc->mac',w,et);T=np.einsum('bac->abc',wl)-np.einsum('cab->abc',wl);v=np.einsum('aab->b',T);R=np.zeros((4,4,4,4))
    for i in(1,2,3):R[0,i]=wl[i];R[i,0]=-wl[i]                          # R_{0i}^a_c
    Ric=np.einsum('cacb->ab',R);A=(Ric-Ric.T)/2;W=np.zeros((4,4));W[0,1:]=v[1:]/3;W[1:,0]=-v[1:]/3;return W,A
up=lambda M:et@M@et
def form(f):
    I=np.eye(n);q=lambda x:f(*parts(x));d=[q(e) for e in I];return np.array([[(q(I[i]+I[j])-d[i]-d[j])/2 for j in range(n)] for i in range(n)])
WW=form(lambda W,A:-(W*up(W)).sum());WA=form(lambda W,A:-(W*up(A)).sum());ev=np.linalg.eigvalsh
print('size x size            : %d plus, %d minus. Healthy'%((ev(WW)>1e-9).sum(),(ev(WW)<-1e-9).sum()))
print('size x lopsided turning: a form of its own: %s'%(np.linalg.matrix_rank(np.array([WW.ravel(),WA.ravel()]),tol=1e-9)==2))
worst=[(ev(s*WA+m*WW)[0],s,m) for s in(1,-1) for m in np.geomspace(1e-4,1e4,33)];print('   with any amount of size x size beside it, of 66 tried, without a negative direction: %d ; the best of them still has %.1e'%(sum(w>-1e-9 for w,_,_ in worst),max(w for w,_,_ in worst)))
print('   on paper: with p and s for its two kinds of numbers, W = (p+s)/3 and A = c s. Then m W^2 + W A has the determinant -c^2/36, whatever m is. It is never healthy')
print('\nall products of two left-overs with the fourth power of a length, and what becomes of them:')
for a,b in (('inner x inner, for each force','the law of light and of the other forces'),('turning x turning, 10','3 healthy: R^2, RX, X^2. The other 7 have a negative direction'),('turning x relation, 2','R|H|^2 and X|H|^2'),('relation x relation, 1','|H|^4'),('step of the relation x itself','|DH|^2'),('size x size','W^2, the dark waves'),('size x lopsided turning','has a negative direction: out'),('inner x size, and inner x lopsided turning','inner x size is healthy, and assumption 16 sets it to zero. Inner x lopsided turning has a negative direction: out'),('twist x twist','only the second power: needs a size, out')):print('   %-44s -> %s'%(a,b))
