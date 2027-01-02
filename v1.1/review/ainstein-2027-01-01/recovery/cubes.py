"""Full box controls, then local 3D zoom using the same source fields before tapering."""
from measure import kernel,table,initial,law,w,rare,np,mp,csv
from box import wt
from recover import warm,report,hill
from scipy.ndimage import map_coordinates
def evolve(v,bg,i,k,N,L,dt,mt=172.52):
    out=np.zeros(2*(k-i+1)+1)
    c=hill(mt).copy()
    code=kernel(N,L,k-i,dt,bg[i:].ctypes.data,v[0].ctypes.data,v[1].ctypes.data,c.ctypes.data,out.ctypes.data,200.,4)
    n=int(out[-1])
    assert np.isfinite(v).all() and np.isfinite(out).all() and code==0
    return out[:-1].reshape(-1,2)
def init(N,dt,seed):
    return initial(N,16,seed,19.27)[0].astype(np.float32)
def parent(job):
    N,dt,seed=job
    v=init(N,dt,seed)
    i=round(21.6/dt)
    bg=table(N,16,dt,80)
    tr=evolve(v,bg,0,i,N,16,dt)
    np.savez('parent%d_%s_%d.npz'%(N,dt,seed),v=v,peak=tr)
    return (job,tr[-1])
def full(job):
    N,dt,s,mode=job
    t=np.arange(round(80/dt)+1)*dt
    b=table(N,16,dt,80).copy()
    i=round(21.6/dt)
    if mode=='early':
        i=0
        v=init(N,dt,s)
        prefix=np.empty((0,2))
    else:
        mem=np.load('parent%d_%s_%d.npz'%(N,dt,s))
        v=mem['v'];prefix=mem['peak'][:-1]
    if mode in ('early','late'):
        a=np.exp(w.bg(t)[2])
        b[i:,3]+=b[i:,2]*(warm-wt[(t[i:]/.25+1.e-9).astype(int)])/a[i:]**2
    if mode=='rest':v[1]=0
    if mode=='undriven':b[i:,3]-=b[i:,2]*w.cm(t[i:])/w.y(t[i:])
    arr=np.vstack((prefix,evolve(v,b,i,len(t)-1,N,16,dt)))
    return [*job,*report(t,arr[:,0]),arr[:,1].max()]
def zoom(job):
    n,N,L,dt=job;i=round(21.6/dt);j=round(26/dt)
    z=np.load('parent%d_%s_1.npz'%(n,dt))['v'][:,:,:,:,2:-2]
    b=table(N,L,dt,26)
    x=np.fft.fftfreq(N)*L
    xyz=np.array(np.meshgrid(x,x,x,indexing='ij'));r=np.linalg.norm(xyz,axis=0)
    idx=xyz*n/16
    v=np.zeros((2,4,N,N,N+4),np.float32)
    for m in (0,1):
        for f in range(4):
            v[m,f,:,:,2:-2]=map_coordinates(z[m,f],idx,order=3,mode='grid-wrap')
    assert np.max(abs(v[:,:,0,0,2]-z[:,:,0,0,0]))<1.e-5
    rows=[]
    for R in (.25,.5):
        u=v.copy()
        u[:,:,:,:,2:-2]*=.5+.5*np.cos(np.pi*np.clip(2*r/R-1,0,1))
        tr=evolve(u,b,i,j,N,L,dt)
        rows.append([*job,R,tr[0,1],tr[:,1].max(),tr[-1,1],tr[-1,0],np.abs(u[0,:,0,0,2]).dot(np.abs(u[0,:,0,0,2]))**.5*b[j,0]**.5])
    return rows
def save(name,header,rows):
    with open(name+'.csv','w') as f:
        wr=csv.writer(f,lineterminator='\n');wr.writerow(header.split())
        for row in rows:wr.writerow(row);f.flush()
if __name__=='__main__':
    law(16);hill(172.52)
    jobs=[(n,.02,1) for n in (32,48,64,96)]+[(48,.02,6),(64,.01,1)]
    for n,d,s in jobs:table(n,16,d,80)
    with mp.get_context('fork').Pool(5) as p:
        for rec in p.imap(parent,jobs):print('parent',rec,flush=True)
        cases=[(n,.02,1,m) for n in (32,48) for m in ('normal','early','late','undriven','rest')]+[(48,.02,6,'normal')]
        save('full','N dt seed mode verdict first last peak late_min3 late_max3 final3 peak_global',p.imap(full,cases))
        focus=[(64,N,2.4,.02) for N in (48,72,96)]+[(96,96,2.4,.02),(64,96,2.4,.01),(64,96,3.2,.02)]
        save('zoom','source N side dt edge start peak end_global end_local3 end_center',(row for rows in p.imap(zoom,focus) for row in rows))
