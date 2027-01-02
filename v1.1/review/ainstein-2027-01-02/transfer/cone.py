"""Cubic tensor-product interpolation and a local cone comparison, see README.md."""
from peek import var
from focus import *
import itertools
def state(path):
    tag=path.stem.split('_')[1:]
    N,L,seed=map(int,tag[:3]);dt=float(tag[4]);order=int(tag[5])
    d=np.load(path);t=float(d['t']);u,p=d['u'];c=d['c']
    a,z,D,_=var(t)
    return [int(N),int(L),int(seed),tag[3],dt,order,float(tag[-1]),t],u*z,p/z+D*z*u,c
# Cubic Catmull-Rom spline in Bernstein form on each unit cell.
M=np.array([[0,1,0,0],[-1/6,1,1/6,0],[0,1/6,1,-1/6],[0,0,1,0]])
def split(m):
    a,b,c,d=m
    e=(a+3*b+3*c+d)/8
    return np.stack([a,(a+b)/2,(a+2*b+c)/4,e,e,(b+2*c+d)/4,(c+d)/2,d]).reshape(2,4,4)
def stencil(level):
    m=M[None]
    for i in range(level):m=np.concatenate([split(r) for r in m])
    return m
def coefficients(U,P,dx,rmax,level):
    # Enclose each subcell by its lower radial distance. Keep a superset of the closed ball.
    div=2**level;ds=dx/div
    j=int(np.ceil(rmax/ds))
    i=np.indices((2*j,)*3).reshape(3,-1).T-j
    dsq=np.square(np.maximum(i,-1-i)).sum(1)
    mask=dsq*ds**2<=rmax**2+1e-13
    i=i[mask];dist=dsq[mask]**.5*ds
    m=stencil(level)
    Q=[];V=[]
    for b in range(0,len(i),1024):
        ix=i[b:b+1024];offset=ix//div
        transforms=m[ix%div].transpose(1,0,2,3)
        def coeff(f):
            a,c,d=[q[:,None]+np.arange(-1,3) for q in offset.T]
            data=f[a[:,:,None,None],c[:,None,:,None],d[:,None,None,:]]
            return np.einsum('bix,bjy,bkz,bxyz->bijk',*transforms,data,optimize=True)
        q=coeff(U);p=coeff(P)
        g2=0
        for k in (1,2,3):
            # derivative is quadratic in this coordinate. Elevate to cubic to bound p - norm(grad q) jointly.
            a,c,d=np.moveaxis(np.diff(q,axis=k)*3/ds,k,0)
            g2=g2+np.stack((a,(a+2*c)/3,(2*c+d)/3,d),axis=k)**2
        Q.append(q.min(axis=(1,2,3)))
        V.append((p-np.sqrt(g2)).min(axis=(1,2,3)))
    return dist,np.concatenate(Q),np.concatenate(V)
def bounds(t,R,c,q):
    x,v,N=w.bg(t);k=np.sqrt(2/3);b=k*(x+w.x0);a=np.exp(N)
    H=np.sqrt((v*v/2+w.A*(np.sinh(b)-w.e)**2)/3)
    # H never increases. H and the potential bound displacement and acceleration.
    delta=H*np.sqrt(3/w.A);ch=np.sqrt(1+(w.e+delta)**2)
    amax=a/(1-a*H*R)
    cm=.5*w.sm*delta
    xdd=3*np.sqrt(6)*H**2+2*w.A*delta*k*ch
    # D = H + 0.5 k v tanh b >= 0; Ddot >= -3H^2 - 0.5 k |xdd|.
    G=amax**2*(3*H**2+.5*k*xdd+cm)+wt.max()
    hmin=q/amax
    if hmin<=np.sqrt(cm/.42):return None
    lam=-max(np.polynomial.polynomial.polyval(.5*np.log(np.array([hmin**2,100**2])+1e-6),c))
    assert c[2]>0
    return amax,G,lam,hmin
def limit(q,p,A,G,lam,n=2048):
    if p<=0 or lam*q*q<=G:return np.inf
    h=(100*A-q)/n
    u=q+h*np.arange(n)
    return h*np.sum((p*p+(u*u-q*q)*(.5*lam*(u*u+q*q)-G))**(-.5))
def check(job):
    path,lev=job
    info,u,p,c=state(path)
    N,L,s,kind,dt,o,mt,t=info
    dist,lo,v=coefficients(u,p,L/N,.5,lev)
    rows=[]
    for R in np.arange(15,51)*.01:
        m=dist<=R+1e-12
        q=lo[m].min();P=v[m].min()
        wgt=bounds(t,R,c,q)
        if wgt is None:continue
        A,G,lam,hmin=wgt
        T=limit(q,P,A,G,lam)
        rows.append([*info,lev,R,q,P,A,G,lam,hmin,T,R-T])
    return max(rows,key=lambda x:x[-1]) if rows else [*info,lev]+[float('nan')]*9
header='N L seed kind dt order mt t level radius Q P amax G lambda hmin T margin'
if __name__=='__main__':
    jobs=[(f,3) for f in sorted(Path('.').glob('snap*.npz'))]
    with mp.get_context('fork').Pool(4) as p:write('cone',header,p.imap(check,jobs))
