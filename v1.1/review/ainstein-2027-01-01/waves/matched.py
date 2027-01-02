from boxrun import *
from box import initial,law
def run_pair(job):
    N,s,K=job
    L=16;dt=.025
    v=initial(N,L,s,19.27)[0].astype(np.float32)
    if K>2:
        vec,k,idx,cnt,amp=modes(L,K)
        keep=k[idx]>2
        q=vec[keep];A=amp[idx][keep]
        # Keep identical random coefficients for overlapping shells at K=4 and K=8.
        seq=np.lexsort((q[:,2],q[:,1],q[:,0],(q*q).sum(1)))
        q=q[seq];A=A[seq]
        assert abs(q).max()<N//2
        z=np.random.default_rng(20270101+s).normal(size=(len(q),2,4,2))
        for i in range(4):
            for j in range(2):
                c=(z[:,0,i,j]-1j*z[:,1,i,j])*A[:,j]*np.sqrt(2/L**3)*(N**3/2)
                grid=np.zeros((N,N,N),complex)
                grid[tuple(q.T)]=c;grid[tuple(-q.T)]=c.conj()
                v[j,i,:,:,2:-2]+=np.fft.ifftn(grid).real
    b=table(N,L,dt,80)
    out=np.zeros(2*len(b)+1);c=w.c.copy()
    flag=ev(N,L,len(b)-1,dt,b.ctypes.data,v[0].ctypes.data,v[1].ctypes.data,c.ctypes.data,out.ctypes.data,0,4)
    assert flag in (0,-1) and np.isfinite(out).all() and np.isfinite(v).all()
    tr=out[:-1].reshape(-1,2)[:int(out[-1])+1];u=np.arange(len(tr))*dt
    return [*job,flag,*assess(u,tr[:,0],tr[:,1],flag)]
if __name__=='__main__':
    law(16);table(64,16,.025,80);table(96,16,.025,80)
    jobs=[(64,s,K) for s in [1,6,2,3,4,5,7,8] for K in [2,4,8]]+[(96,s,K) for s in (1,6) for K in (2,8)]
    with mp.get_context('fork').Pool(6) as p:write('matched','N seed K flag'+outcome,p.imap(run_pair,jobs))
