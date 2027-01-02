"""All snapshots are taken before the kick at t. Code runs from packet directory."""
from focus import *
from box import initial,law
from scipy.fft import fftn
def build():
    s=(Path(os.environ['PYTHONPATH'])/'front.c').read_text()
    s=s.replace('Real rad2=4.', 'Real rad2=9.').replace('+(.006/(B*B))*h2','').replace('9*B*B','B*B')
    assert '.006' not in s and s.count('>=B*B')==2
    Path('run.c').write_text(s)
    subprocess.run('gcc -O3 -march=native -ffast-math -fopenmp-simd -shared -fPIC run.c -o run.so -lm'.split(),check=True)
def kernel():
    ev=ctypes.CDLL(str(Path('run.so').resolve())).evolve
    ev.argtypes=[ctypes.c_int,ctypes.c_double,ctypes.c_int,ctypes.c_double]+[ctypes.c_void_p]*5+[ctypes.c_double,ctypes.c_int]
    return ev
@lru_cache(8)
def freq(N,L,order):
    k=2*np.pi*np.fft.fftfreq(N,L/N)
    q=(np.sin(k*L/(2*N))*2*N/L)**2
    if order==4:q*=1+q*(L/N)**2/12
    total=lambda d:d[:,None,None]+d[None,:,None]+d[None,None,:]
    return total(k*k),total(q)
def diag(v,L,row,c,order):
    y,g,z,m,lim,damp,kick,drift=row
    F=v[0,:,:,:,2:-2].astype(float)
    N=F.shape[-1]
    ix=np.unravel_index(np.sum(F*F,axis=0).argmax(),F.shape[1:])
    vec=F[(slice(None),*ix)];A=np.linalg.norm(vec);unit=vec/A
    h=A*np.sqrt(y)
    a=(z/y)**(1/3)
    u=np.einsum('i,ijkl->jkl',unit,F)
    u=np.roll(u,tuple(-np.array(ix)),(0,1,2))
    U=fftn(u)/N**3
    k2,sym=freq(N,L,order)
    high=k2>4
    spatial=sym*U.real/(a*a*A)
    inward=spatial.sum();short=spatial[high].sum()
    local=-m/z-np.polynomial.polynomial.polyval(.5*np.log(h*h+1e-6),c)*h*h
    near=sum(u[tuple(d)]+u[tuple(-d)] for d in np.eye(3,dtype=int))
    far=sum(u[tuple(2*d)]+u[tuple(-2*d)] for d in np.eye(3,dtype=int))
    real=-g*((16*near-far-90*A) if order==4 else (12*near-72*A))/(z*A)
    assert abs(real-inward)<1e-8
    return [h,inward,short,local,inward/local,short/inward,np.sum(abs(U[high])**2)/np.sum(abs(U)**2),np.sum(U.real[high])/A,*ix],unit,ix
def simulate(job):
    N,L,seed,kind,dt,order,mt=job
    tmax=80
    if kind=='focus':
        nu=22/direction(L,8,.25,'raw')[1]
        initv=init(N,L,8,.25,'raw',nu,seed)
    else:initv=initial(N,L,seed,19.27)[0].astype(np.float32)
    ev=kernel()
    B=table(N,L,dt,tmax)
    c0=rare.hill(mt).copy()
    results=[]
    for mode in (['full','no_self','no_loss','linear'] if kind=='base' else ['full']):
        v=initv.copy();b=B.copy();c=c0.copy()
        if mode in ['no_self','linear']:c[:]=0
        if mode in ['no_loss','linear']:b[:,5]=1.
        def step(i,j,guard):
            out=np.zeros((j-i+1)*2+1)
            flag=ev(N,L,j-i,dt,b[i:].ctypes.data,v[0].ctypes.data,v[1].ctypes.data,c.ctypes.data,out.ctypes.data,guard,order)
            assert flag in (-1,0) and np.isfinite(out).all() and np.isfinite(v).all()
            return out[:-1].reshape(-1,2)[:int(out[-1])+1],flag
        if mode=='full':
            tr,flag=step(0,len(b)-1,20)
            j=len(tr)-1
            ref=j
        else:
            tr,flag=step(0,ref,100)
            j=len(tr)-1
        info,unit,ix=diag(v,L,b[j],c,order)
        assert abs(tr[-1,1]-info[0])<.001
        if mode=='full' and flag:
            assert tr[-1,0]>=20
            u=np.einsum('i,mijkl->mjkl',unit,v[:,:,:,:,2:-2])
            u=np.roll(u,tuple(-np.array(ix)),(1,2,3))
            np.savez('snap_'+'_'.join(map(str,job))+'.npz',u=u,t=j*dt,h=info[0],row=b[j],center=v[0,:,ix[0],ix[1],ix[2]+2],c=c)
            more,flag=step(j,len(b)-1,100)
            tr=np.vstack((tr[:-1],more))
        elif mode!='full' and j<len(b)-1 and not flag:
            more,flag=step(j,len(b)-1,100)
            tr=np.vstack((tr[:-1],more))
        results.append([*job,mode,j*dt,*info,*assess(np.arange(len(tr))*dt,tr[:,0],tr[:,1],flag)])
    return results
header='N L seed kind dt order mt mode snapshot h inward above2 local ratio force_share power_share height_share i j k'+outcome
def run(name,jobs,workers=5):
    build()
    for N,L,s,kind,dt,o,mt in jobs:
        if kind=='focus':direction(L,8,.25,'raw')
        else:law(L)
        table(N,L,dt,80)
    with mp.get_context('fork').Pool(workers) as p:
        write(name,header,(r for rows in p.imap_unordered(simulate,jobs) for r in rows))
    with open(name+'.csv') as f:lines=list(csv.reader(f))[1:]
    write(name,header,sorted(lines))
if __name__=='__main__':
    jobs=[(48,16,s,'base',.025,4,172.52) for s in range(1,9)]
    jobs+=[(48,8,s,'focus',.025,4,172.52) for s in (1,2)]
    jobs+=[(N,16,s,'grid',d,o,172.52) for N,d,o in [(64,.025,4),(96,.025,4),(64,.0125,4),(64,.025,2)] for s in (1,7)]
    run('primary',jobs,6)
