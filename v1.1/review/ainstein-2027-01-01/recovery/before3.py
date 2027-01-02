from cubes import *
def prepare(n):
    dt=.02
    v=init(n,dt,1)
    bg=table(n,16,dt,26)
    tr=evolve(v,bg,0,1050,n,16,dt)
    assert tr.max()<20
    np.save('pre%d.npy'%n,v[:,:,:,:,2:-2])
def case(job):
    n,N,L=job;dt=.02
    z=np.load('pre%d.npy'%n)
    b=table(N,L,dt,26)
    x=np.fft.fftfreq(N)*L
    xyz=np.array(np.meshgrid(x,x,x,indexing='ij'));r=np.linalg.norm(xyz,axis=0)
    v=np.zeros((2,4,N,N,N+4),np.float32)
    for m in range(2):
        for f in range(4): v[m,f,:,:,2:-2]=map_coordinates(z[m,f],xyz*n/16,order=3,mode='grid-wrap')
    assert np.max(abs(v[:,:,0,0,2]-z[:,:,0,0,0]))<1.e-5
    rows=[]
    for R in (.45,.55):
        u=v.copy()
        u[:,:,:,:,2:-2]*=.5+.5*np.cos(np.pi*np.clip(2*r/R-1,0,1))
        tr=evolve(u,b,1050,1300,N,L,dt)[:,1]
        ids=np.flatnonzero(tr>=20)
        rows.append([*job,R,tr[0],tr.max(),21+dt*ids[0] if len(ids) else -1,21+dt*ids[-1] if len(ids) else -1,tr[-1]])
    return rows
if __name__=='__main__':
    law(16);hill(172.52)
    with mp.get_context('fork').Pool(4) as p:
        p.map(prepare,[64,96])
        jobs=[(64,N,3.2) for N in (64,96,128)]+[(96,96,3.2)]
        save('before3','source N side edge start peak first last final',(row for rows in p.imap(case,jobs) for row in rows))
