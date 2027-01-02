"""Fixed-background 3D response test. Use pinned dependencies in replay.sh."""
from measure import kernel,table,initial,law,w,rare,csv,mp,np,cumulative_trapezoid
def run(job):
    N,s,dt,eps,order=job
    L=16;dx=L/N;T=32
    i0=round(20/dt);m=round(.2/dt)
    bg=table(N,L,dt,T)
    eta=cumulative_trapezoid(np.exp(-w.bg(np.arange(len(bg))*dt)[2]),dx=dt,initial=0)
    c=np.ascontiguousarray(rare.hill(172.52))
    def step(v,i,j):
        out=np.empty(2*(j-i+1)+1)
        code=kernel(N,L,j-i,dt,bg[i:].ctypes.data,v[0].ctypes.data,v[1].ctypes.data,c.ctypes.data,out.ctypes.data,200.,order)
        assert code==0 and np.isfinite(out).all() and np.isfinite(v).all()
    x=np.fft.fftfreq(N)*N*dx
    r=np.sqrt(x[:,None,None]**2+x[None,:,None]**2+x[None,None,:]**2)
    base=np.array(initial(N,L,s,19.27)[0],np.float32,order='C',copy=True)
    step(base,0,i0)
    twin=base.copy()
    twin[1,:,:,:,2:-2]*=1+eps*np.maximum(1-(r/.75)**2,0)**3
    dp=np.linalg.norm((twin[1]-base[1])[:,:,:,2:-2],axis=0)
    assert dp[r>=.75].max()==0 and np.array_equal(base[0],twin[0])
    rows=[]
    def outer(m): return r[m].max() if np.any(m) else -1.
    for i in range(i0,len(bg)-1,m):
        j=i+m
        step(base,i,j);step(twin,i,j)
        radius=.75+eta[j]-eta[i0]
        y=bg[j,0]
        F=base[0,:,:,:,2:-2].astype(float);G=twin[0,:,:,:,2:-2].astype(float)
        h=np.sqrt(y*np.sum(F*F,axis=0));g=np.sqrt(y*np.sum(G*G,axis=0))
        d=np.sqrt(y*np.sum((F-G)**2,axis=0))
        ext=r>radius; far=r>radius+.5
        changed=(h>=20)!=(g>=20)
        rows.append([*job,round(j*dt,5),radius,dp.max(),h.max(),g.max(),outer(h>=20),outer(d>=.01),d.max(),d[ext].max(),d[far].max(),changed.sum(),changed[ext].sum(),changed[far].sum(),np.count_nonzero(h>=20),np.count_nonzero(g>=20),d[abs(r-3)<1.e-7].max()])
    return rows
def batch(name,jobs,nw=5):
    law(16)
    for N,s,dt,eps,order in jobs: table(N,16,dt,32)
    with open(name+'.csv','w') as f,mp.get_context('fork').Pool(nw) as pool:
        wr=csv.writer(f,lineterminator='\n')
        wr.writerow('N seed dt eps order t cone dpmax base_h twin_h r20 rDelta01 dmax exterior buffer changed changed_ext changed_buf volume_cells twin_cells delta_r3'.split())
        for rows in pool.imap(run,jobs):
            wr.writerows(rows);f.flush()
            print(rows[-1],flush=True)
if __name__=='__main__':
    jobs=[(N,s,.02,.01,4) for N in (32,48,64) for s in (1,6)]
    jobs.extend([(48,1,.01,.01,4),(32,1,.02,0.,4),(48,1,.02,-.01,4)])
    batch('twins',jobs)
