"""Worst pointwise focusing at each first hit, finite lattice, double precision."""
from test import *
from instrument import build as instrument
from scipy.fft import dctn
def l1_setup(N):
    # Unnormalized DCT-I extends the real even Fourier symbol by reflection.
    q=4*(N/16*np.sin(np.pi*np.arange(N//2+1)/N))**2
    q*=1+q*(16/N)**2/12
    sym=q[:,None,None]+q[None,:,None]+q[None,None,:]
    wts=np.full(len(q),2.);wts[0]=wts[-1]=1
    W=wts[:,None,None]*wts[None,:,None]*wts[None,None,:]/N**3
    def norm(r):return np.sum(abs(dctn(r,type=1))*W)
    test=np.cos(sym)
    indices=np.minimum(np.arange(N),N-np.arange(N))
    assert abs(norm(test)-np.sum(abs(np.fft.ifftn(test[np.ix_(indices,indices,indices)]))))<1.e-10
    return sym,norm
@lru_cache(None)
def sensor():
    f=ct.CDLL(str(Path('observe.so').resolve())).run
    f.argtypes=kernel().argtypes
    return f
def inspect(r):
    N,s,dt=int(r['N']),int(r['seed']),float(r['dt'])
    T=float(r['first']);nt=round(T/dt)
    v=np.zeros((2,5,N,N,N+4));v[:,:4]=initial(N,16,s,19.27)[0]
    b=bg(dt,80)
    l=fit(172.52).copy();l[0]+=shift
    c=np.r_[eps,w.A,w.e,w.sm,l,1.,1.]
    out=np.zeros((nt+1,9))
    code=sensor()(N,16.,nt,b.ctypes.data,c.ctypes.data,v[0].ctypes.data,v[1].ctypes.data,out.ctypes.data,4)
    assert code==nt and np.isfinite(out).all()
    assert abs(out[-1,1]-float(r['sample_global']))<1e-6
    assert out[:-1,1].max()<20<=out[-1,1]
    sym,norm=l1_setup(N)
    u=np.ones_like(sym);v=np.zeros_like(sym)
    total=np.zeros(5);gain=0.
    for j in range(nt-1,-1,-1):
        a,beta,_,_,kick,d=b[j,:6]
        Uxx=2*w.A*B*B*(1+2*beta*beta-w.e*beta)
        kv=norm(v+.5*d*u)
        v+=d*u
        kp=norm(v)
        total[:4]+=kp*out[j,4:8];total[4]+=kv*out[j,8]
        gain+=kp*kick*a**3
        u-=kick*(a*sym+a**3*Uxx)*v
    actual=out[-1,2]
    zmax=total.sum()
    assert 0<actual<=zmax<.001
    mmax=.5*w.sm*B*np.cosh(abs(np.arcsinh(b[nt,1]))+B*zmax)*zmax
    return [s,N,dt,T,gain,*total,zmax,actual,mmax,out[-1,3]]
if __name__=='__main__':
    instrument();law(16);fit(172.52);sensor()
    rows=[]
    for file in ('main','refine'):
        with open(file+'.csv') as f:rows.extend(x for x in csv.DictReader(f) if x['mode']=='full' and x['label']=='stop')
    with mp.get_context('fork').Pool(5) as pool:
        write('focus_bound','seed N dt T point_gain direct normalization gradient nonlinear velocity bound_z actual_z bound_D actual_D',pool.imap(inspect,rows))
