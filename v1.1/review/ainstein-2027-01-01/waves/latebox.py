from boxrun import *
from bound import optimal
def verify(job):
    N,t,s=job
    L=16;dt=.025
    row,d=optimal(L,8,t,0,1)
    nu=row[7]
    v=init(N,L,8,t,'joint',nu,s,d/nu)
    b=table(N,L,dt,80);c=w.c.copy()
    out=np.zeros(2*len(b)+1)
    flag=ev(N,L,len(b)-1,dt,b.ctypes.data,v[0].ctypes.data,v[1].ctypes.data,c.ctypes.data,out.ctypes.data,0,4)
    assert flag in (0,-1) and np.isfinite(out).all() and np.isfinite(v).all()
    tr=out[:-1].reshape(-1,2)[:int(out[-1])+1]
    return [*job,nu,*assess(np.arange(len(tr))*dt,tr[:,0],tr[:,1],flag)]
if __name__=='__main__':
    evolve_linear(16,8)
    jobs=[(N,t,s) for N in (64,96) for t,s in [(21.5,0),(22.,0),(21.5,1)]]
    with mp.get_context('fork').Pool(6) as p:write('latebox','N target seed nu'+outcome,p.imap(verify,jobs))
