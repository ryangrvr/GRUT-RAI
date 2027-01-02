"""Post-plan interventions on the identical checkpoint; no model selection."""
from measure import *
def step(state,bg,c,N,i,j):
    out=np.empty(2*(j-i+1)+1)
    status=kernel(N,16,j-i,.02,bg[i:].ctypes.data,state[0].ctypes.data,state[1].ctypes.data,c.ctypes.data,out.ctypes.data,200,4)
    assert not status and np.isfinite(state).all()
def main(N):
    dt=.02; dx=16/N
    t0=21.6; m=round(t0/dt)
    T=34; bg=table(N,16,dt,T)
    c=np.ascontiguousarray(rare.hill(172.52))
    x=(np.arange(N)-N//2)*dx
    rr=np.sqrt(x[:,None,None]**2+x[None,:,None]**2+x[None,None,:]**2)
    t=np.arange(len(bg))*dt
    eta=cumulative_trapezoid(np.exp(-w.bg(t)[2]),dx=dt,initial=0)
    base=np.array(initial(N,16,1,19.27)[0],np.float32,order='C',copy=True)
    step(base,bg,c,N,0,m)
    def height(v,i):
        return np.fft.fftshift(np.sqrt(bg[i,0]*np.sum(v[0,:,:,:,2:-2]**2,axis=0)))
    h0=height(base,m)
    assert h0.max()>=20
    # Smoothly remove field and momentum over the inner region. Outside 0.85 unchanged.
    mask=.5-.5*np.cos(np.pi*np.clip((rr-.35)/.5,0,1))
    rows=[]
    for mode in ['normal','local_only','remove_core']:
        state=base.copy()
        b=bg.copy()
        if mode=='local_only': b[m:,1]=0
        if mode=='remove_core':state[:,:,:,:,2:-2]*=np.fft.ifftshift(mask)
        for u in range(m,len(b)-1,10):
            j=u+10;step(state,b,c,N,u,j)
            h=height(state,j)
            lab,n=label(h>=20)
            ids=np.unique(lab[rr<2]);ids=ids[ids>0]
            R=outer=outside=0
            if len(ids):
                sizes=np.bincount(lab.ravel())
                region=lab==ids[sizes[ids].argmax()]
                R=dx*(3*region.sum()/(4*np.pi))**(1/3)
                outer=rr[region].max()
                outside=(rr[region]>.85+eta[j]-eta[m]).mean()
            rows.append([N,mode,round(t[j],2),eta[j]-eta[m],R,outer,h.max(),outside,n])
    return rows
if __name__=='__main__':
    law(16)
    with mp.get_context('fork').Pool(3) as p,open('intervention.csv','w') as file:
        out=csv.writer(file,lineterminator='\n')
        out.writerow('N mode t delta_eta R outer max_h fraction_beyond_core_cone components'.split())
        for rows in p.imap(main,[32,48,64]):
            out.writerows(rows);file.flush()
            for row in rows:
                if row[2] in (30.6,34.):print(*row,flush=True)
