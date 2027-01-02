"""Randomize the spatial phase of each wave, sharing its rotation across fields and momenta."""
from boxrun import *
def paired(job):
    N,L,s,phase=job
    dt=.025
    nu=22/direction(L,8,.25,'raw')[1]
    v=init(N,L,8,.25,'raw',nu,s,phase=phase)
    b=table(N,L,dt,80);c=w.c.copy()
    out=np.zeros(2*len(b)+1)
    flag=ev(N,L,len(b)-1,dt,b.ctypes.data,v[0].ctypes.data,v[1].ctypes.data,c.ctypes.data,out.ctypes.data,0,4)
    assert flag in (0,-1) and np.isfinite(out).all() and np.isfinite(v).all()
    tr=out[:-1].reshape(-1,2)[:int(out[-1])+1]
    return [*job,nu,*assess(np.arange(len(tr))*dt,tr[:,0],tr[:,1],flag)]
if __name__=='__main__':
    direction(8,8,.25,'raw');direction(16,8,.25,'raw')
    jobs=[(96,16,1,p) for p in (False,True)]+[(48,8,s,True) for s in range(1,9)]
    with mp.get_context('fork').Pool(5) as pool:
        write('phase','N L seed shuffled nu'+outcome,pool.imap_unordered(paired,jobs))
    with open('phase.csv') as f:header,*rows=csv.reader(f)
    write('phase',' '.join(header),sorted(rows))
