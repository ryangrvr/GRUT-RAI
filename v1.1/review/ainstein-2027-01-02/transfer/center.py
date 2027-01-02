"""Repeat only up to the first hit. Center the staggered momentum by averaging adjacent half levels."""
from sim import *
import json
from peek import var
def extract(job):
    N,L,s,kind,dt,order,mt=job
    tag='_'.join(map(str,job))
    orig=np.load('snap_'+tag+'.npz')
    t=float(orig['t']);j=round(t/dt)
    ev=kernel()
    v=initial(N,L,s,19.27)[0].astype(np.float32)
    c=rare.hill(mt).copy()
    b=table(N,L,dt,80)
    out=np.zeros(2*(j+1)+1)
    flag=ev(N,L,j,dt,b.ctypes.data,v[0].ctypes.data,v[1].ctypes.data,c.ctypes.data,out.ctypes.data,20.,order)
    assert flag==-1 and int(out[-1])==j
    _,unit,ix=diag(v,L,b[j],c,order)
    def project():
        return np.roll(np.einsum('i,mijkl->mjkl',unit,v[:,:,:,:,2:-2]),tuple(-np.array(ix)),(1,2,3))
    u,p=project()
    np.testing.assert_allclose(np.stack([u,p]),orig['u'],rtol=0,atol=1e-9)
    out=np.zeros(5)
    assert ev(N,L,1,dt,b[j:].ctypes.data,v[0].ctypes.data,v[1].ctypes.data,c.ctypes.data,out.ctypes.data,100.,order)==0
    pn=project()[1]
    a,z,D,_=var(t)
    Q=z*u
    P=p/z+D*Q
    Pc=(p+pn)/(2*z)+D*Q
    # Extra layer either side of every cubic cell touched by the closed ball.
    n=int(np.floor(.45*N/L))+2
    idx=np.arange(-n,n+1)
    data=np.stack([np.rint(100*A[np.ix_(idx,idx,idx)]).astype(int) for A in (Q,P,Pc)])
    return dict(id=tag,t=t,values=data.tolist())
if __name__=='__main__':
    jobs=[]
    for f in sorted(Path('.').glob('snap*.npz')):
        N,L,s,kind,dt,o,mt=f.stem.split('_')[1:]
        if kind not in ('base','grid','fresh'):continue
        jobs.append((int(N),int(L),int(s),kind,float(dt),int(o),float(mt)))
    law(16)
    with mp.get_context('fork').Pool(4) as p,open('patches.jsonl','w') as fp:
        for row in p.imap(extract,jobs):
            print(json.dumps(row,separators=(',',':')),file=fp,flush=True)
