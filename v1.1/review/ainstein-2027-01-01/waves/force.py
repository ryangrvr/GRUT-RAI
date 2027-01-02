"""At first hit project the discrete force along the field. Branch off an isolated-site control."""
from boxrun import *
from box import initial,law
def inspect(job):
    N,L,s,dt,kind=job
    if kind=='early':
        nu=22/direction(L,8,.25,'raw')[1]
        v=init(N,L,8,.25,'raw',nu,s)
    else:v=initial(N,L,s,19.27)[0].astype(np.float32)
    b=table(N,L,dt,28)
    c=w.c.copy()
    def step(i,j):
        out=np.zeros(2*(j-i+1)+1)
        flag=ev(N,L,j-i,dt,b[i:].ctypes.data,v[0].ctypes.data,v[1].ctypes.data,c.ctypes.data,out.ctypes.data,0,4)
        assert flag in (0,-1)
        return out[:-1].reshape(-1,2)[:int(out[-1])+1]
    start=0 if kind=='early' else round(21/dt)
    if start:assert step(0,start)[:,1].max()<20
    for i in range(start,round(25/dt)):
        h=step(i,i+1)[-1,0]
        if h>=20:break
    else:raise RuntimeError('No crossing')
    j=i+1
    y,g,z,m,lim,damp,kick,drift=b[j]
    f=v[0,:,:,:,2:-2]
    r=np.unravel_index(np.argmax(np.sum(f*f,axis=0)),f.shape[1:])
    get=lambda d: f[(slice(None),*tuple((np.array(r)+d)%N))].astype(float)
    U=get(0);P=v[1,:,r[0],r[1],r[2]+2].astype(float)
    h2=y*(U@U)
    assert abs(h2**.5-h)<1e-4 and h2>lim
    near=sum(get(d)+get(-d) for d in np.eye(3,dtype=int))
    far=sum(get(2*d)+get(-2*d) for d in np.eye(3,dtype=int))
    curvature=-g*(U@(16*near-far-90*U))/(z*(U@U))
    lam=lambda x:np.polynomial.polynomial.polyval(.5*np.log(x+1e-6),c)
    local=-m/z-lam(h2)*h2
    # Same update for a detached site with laplacian set to zero only after the hit.
    end=j+round(2/dt)
    top=0.;t100=-1
    for k in range(j,end+1):
        y,_,z,m,lim,damp,kick,drift=b[k]
        h2=y*(U@U);top=max(top,h2**.5)
        if h2>=10000:t100=k*dt;break
        dam=damp if h2<lim else 1.
        P=dam*P-(1+dam)*.5*kick*(m+z*lam(h2)*h2)*U
        U=U+drift*P
    tr=step(j,end)
    return [*job,j*dt,h,curvature,local,curvature/local,t100,top,tr[:,0].max(),tr[-1,0],(j+len(tr)-1)*dt]
if __name__=='__main__':
    law(16);direction(8,8,.25,'raw')
    jobs=[(48,8,s,.025,'early') for s in range(9)]+[(64,8,1,.0125,'early'),(64,16,1,.025,'late'),(48,16,1,.025,'late')]
    with mp.get_context('fork').Pool(4) as p:
        write('forces','N L seed dt kind first h minus_spatial local ratio detached_t100 detached_peak coupled_peak coupled_final coupled_end',p.imap(inspect,jobs))
