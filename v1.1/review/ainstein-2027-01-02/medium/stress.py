from response import *
def stress(job):
    seed,mode,nu,N,dt=job
    b=coeff(N,16,dt,80)
    v=np.zeros((2,5,N,N,N+4),dtype='f')
    v[:,:4]=initial(N,16,seed,nu)[0]
    c=np.r_[quartic(),.25,np.sqrt(.012) if mode=='wave' else 0.,.006,1.]
    out=np.zeros(2*len(b)+1)
    flag=kernel(32)(N,16,len(b)-1,dt,b.ctypes.data,v[0].ctypes.data,v[1].ctypes.data,c.ctypes.data,out.ctypes.data,100,4)
    assert flag in (-1,0) and np.isfinite(v).all() and np.isfinite(out).all()
    h=out[:-1].reshape(-1,2)[:int(out[-1])+1]
    return [*job,*assess(dt*np.arange(len(h)),h[:,0],h[:,1],flag)]
if __name__=='__main__':
    build();law(16);quartic()
    jobs=[(s,m,u,48,.025) for s in (1,7) for u in (22,25,30,40) for m in ('wave','frozen')]
    with mp.get_context('fork').Pool(6) as pool:
        write('stress','seed kind nu N dt'+outcome,pool.imap_unordered(stress,jobs))
