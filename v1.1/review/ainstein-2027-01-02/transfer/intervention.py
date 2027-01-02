"""Branch only diagnostics from a shared state. No cut in the unmodified evolution."""
from cluster import *
from scipy.fft import rfftn,irfftn
def unconditioned(N,s):
    v,amp,d,*_=law(16)
    z=np.random.default_rng(s).normal(size=(4,2,len(d))).reshape(4,2,-1,2)
    coeff=(z[:,0]-1j*z[:,1])*amp*(N**3/2)
    f=np.zeros((2,4,N,N,N+4),np.float32)
    for i in range(4):
        for j in range(2):
            q=np.zeros((N,N,N),complex)
            q[tuple(v.T)]=coeff[i,:,j];q[tuple(-v.T)]=coeff[i,:,j].conj()
            f[j,i,:,:,2:-2]=np.fft.ifftn(q).real
    return f
def trialbranch(job):
    s,mode,nu=job;N=48;dt=.025
    T=140 if mode in ('full','no_drive','no_heat','lowpass') else 80
    W=box.w;b=table(N,16,dt,T).copy();ev=native()
    v=unconditioned(N,s) if mode=='raw' else initial(N,16,s,nu)[0].astype(np.float32)
    c=hill(171.6).copy()
    if mode=='no_self':c[:]=0
    def step(i,j,guard):
        out=np.zeros(2*(j-i+1)+1)
        flag=ev(N,16,j-i,dt,b[i:].ctypes.data,v[0].ctypes.data,v[1].ctypes.data,c.ctypes.data,out.ctypes.data,guard,4)
        assert flag in (0,-1) and np.isfinite(v).all() and np.isfinite(out).all()
        return out[:-1].reshape(-1,2)[:int(out[-1])+1],flag
    tr,flag=step(0,len(b)-1,20);j=len(tr)-1
    restart=-1
    if flag:
        u=np.arange(j,len(b))*dt
        if mode=='no_drive':b[j:,3]-=b[j:,2]*W.cm(u)/W.y(u)
        if mode=='no_heat':b[j:,3]-=b[j:,2]*box.wt[np.floor(u/.25+1.e-9).astype(int)]*np.exp(-2*W.bg(u)[2])
        if mode=='lowpass':
            k2,_=freq(N,16,4)
            for f in v.reshape(8,N,N,N+4):
                q=rfftn(f[:,:,2:-2]);q[k2[:,:,:N//2+1]>4]=0
                f[:,:,2:-2]=irfftn(q)
        more,flag=step(j,len(b)-1,100)
        restart=more[0,0]
        tr=np.vstack((tr,more[1:]))
    t=np.arange(len(tr))*dt
    return [*job,restart,*assess(t,tr[:,0],tr[:,1],flag)],[[s,mode,t[i],*tr[i]] for i in range(len(t)) if mode in ('full','no_drive','no_heat','lowpass','no_self') and (i%20==0 or (i%2==0 and 17<=t[i]<=27))]
if __name__=='__main__':
    change(1.48);law(16);hill(171.6)
    jobs=[(s,m,19.27) for s in (81,82) for m in ('full','no_drive','no_heat','lowpass','no_self')]
    jobs+=[(s,'signal',u) for s in (81,82) for u in (16,18,19,20,21,22)]
    jobs+=[(s,'raw',-1) for s in range(81,89)]
    with mp.get_context('fork').Pool(6) as p:r=p.map(trialbranch,jobs)
    write('branches','seed mode nu restart'+outcome,(row for row,_ in r))
    write('histories','seed mode time core global',(a for _,rows in r for a in rows))
