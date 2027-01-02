"""Record actual first crossing step at every site, and compare the same six axial probes on all grids."""
from measure import *
lat=C.CDLL(str(Path(__file__).resolve().parent/'latch3.so')).evolve
lat.argtypes=kernel.argtypes+[C.c_double,C.c_void_p,C.c_int];lat.restype=C.c_int
def case(job):
    N,cut,dt=job;L=16
    bg=table(N,L,dt,36);m=len(bg)-1
    x=np.fft.fftfreq(N)*N*L/N
    r=np.sqrt(x[:,None,None]**2+x[None,:,None]**2+x[None,None,:]**2)
    state=initial(N,L,1,19.27)[0].astype(np.float32)
    first=np.full((N,N,N+4),-1,np.int32)
    out=np.empty(2*(m+1)+1)
    c=np.ascontiguousarray(rare.hill(172.52))
    code=lat(N,L,m,dt,bg.ctypes.data,state[0].ctypes.data,state[1].ctypes.data,c.ctypes.data,out.ctypes.data,200.,4,cut,first.ctypes.data,0)
    assert code==0 and np.isfinite(out).all() and np.isfinite(state).all()
    first=first[:,:,2:-2]
    t=np.arange(m+1)*dt
    eta=cumulative_trapezoid(np.exp(-w.bg(t)[2]),t,initial=0)
    inside=(r<=.75+1e-9)&(first>=0)
    bound=np.min(eta[first[inside]]+3-r[inside])
    assert bound<eta[-1]
    when=np.interp(bound,eta,t)
    z=round(3*N/L)
    h=np.array([first[i,0,0] for i in [z,-z]]+[first[0,i,0] for i in [z,-z]]+[first[0,0,i] for i in [z,-z]])
    assert h.min()>=0
    return [N,cut,dt,out[:-1].max(),when,np.median(h*dt),*np.round(h*dt,6),np.count_nonzero(eta[h]<bound)]
if __name__=='__main__':
    law(16)
    jobs=[(n,c,d) for n,d in [(32,.02),(48,.02),(64,.02),(48,.01),(96,.02)] for c in (10000,20)]
    with mp.get_context('fork').Pool(5) as pool,open('stations.csv','w') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('N cut dt peak inner_bound median Xplus Xminus Yplus Yminus Zplus Zminus earlier'.split())
        for row in pool.imap(case,jobs):out.writerow(row);f.flush()
