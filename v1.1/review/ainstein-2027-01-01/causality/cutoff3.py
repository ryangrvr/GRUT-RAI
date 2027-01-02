"""Matched 3D control with local quartic disabled on steps starting above mark."""
from measure import *
cut=C.CDLL(str(Path(__file__).resolve().parent/'cut3.so')).evolve
cut.argtypes=kernel.argtypes+[C.c_double];cut.restype=C.c_int
def case(job):
    N,threshold,dt=job;L=16;T=36;dx=L/N
    bg=table(N,L,dt,T)
    state=np.array(initial(N,L,1,19.27)[0],np.float32,copy=True,order='C')
    c=np.ascontiguousarray(rare.hill(172.52));m=round(.1/dt)
    x=np.fft.fftfreq(N)*N*dx
    r=np.sqrt(x[:,None,None]**2+x[None,:,None]**2+x[None,None,:]**2)
    first=np.full_like(r,np.inf)
    rows=[];peak=0
    out=np.empty(2*(m+1)+1)
    for i in range(0,len(bg)-1,m):
        j=i+m
        status=cut(N,L,m,dt,bg[i:].ctypes.data,state[0].ctypes.data,state[1].ctypes.data,c.ctypes.data,out.ctypes.data,200.,4,threshold**2)
        assert not status and np.isfinite(out).all() and np.isfinite(state).all()
        peak=max(peak,out[:-1].max())
        if peak<20:continue
        high=bg[j,0]*np.sum(state[0,:,:,:,2:-2]**2,axis=0)>=400
        first[high]=np.minimum(first[high],round(j*dt,5))
        def R(n):return dx*(3*n/(4*np.pi))**(1/3)
        rows.append([*job,round(j*dt,5),peak,R(high.sum()),R(np.isfinite(first).sum()),np.max(r[high],initial=0.)])
    assert peak>20
    hits=first[abs(r-3)<1.e-8]
    return [*job,peak,first.min(),np.min(hits),np.median(hits),np.max(hits),*rows[-1][-3:]],rows
if __name__=='__main__':
    law(16)
    jobs=[(n,mm,dt) for n,dt in [(32,.02),(48,.02),(64,.02),(48,.01)] for mm in (10000,20)]
    with mp.get_context('fork').Pool(5) as pool,open('cut3.csv','w') as f,open('cut3log.csv','w') as g:
        a=csv.writer(f,lineterminator='\n');b=csv.writer(g,lineterminator='\n')
        a.writerow('N cutoff dt peak first min3 median3 max3 finalR everR lastOuter'.split())
        b.writerow('N cutoff dt t peak R everR outer'.split())
        for row,log in pool.imap(case,jobs):
            a.writerow(row);b.writerows(log);f.flush();g.flush()
