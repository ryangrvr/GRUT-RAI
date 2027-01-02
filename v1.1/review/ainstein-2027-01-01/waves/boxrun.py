from focus import *
src=(Path(os.environ['PYTHONPATH'])/'front.c').read_text()
src=src.replace('Real rad2=4.', 'Real rad2=9.').replace('+(.006/(B*B))*h2','').replace('9*B*B','10000.')
assert '.006' not in src and 'rad2=9.' in src
Path('bare.c').write_text(src)
subprocess.run('gcc -O3 -march=native -ffast-math -fopenmp-simd -shared -fPIC bare.c -o bare.so -lm'.split(),check=True)
ev=ctypes.CDLL(str(Path('bare.so').resolve())).evolve
ev.argtypes=[ctypes.c_int,ctypes.c_double,ctypes.c_int,ctypes.c_double]+[ctypes.c_void_p]*5+[ctypes.c_double,ctypes.c_int]
def run(job):
    N,L,K,t,style,level,seed,dt=job
    nu=level/direction(L,K,t,style)[1] if level else 19.27
    v=init(N,L,K,t,style,nu,seed)
    b=table(N,L,dt,80)
    out=np.zeros(2*len(b)+1);c=w.c.copy()
    flag=ev(N,L,len(b)-1,dt,b.ctypes.data,v[0].ctypes.data,v[1].ctypes.data,c.ctypes.data,out.ctypes.data,0,4)
    assert flag in (0,-1) and np.isfinite(out).all() and np.isfinite(v).all()
    tr=out[:-1].reshape(-1,2)[:int(out[-1])+1];u=np.arange(len(tr))*dt
    return [*job,nu,*assess(u,tr[:,0],tr[:,1],flag)]
def batch(name,jobs):
    for N,L,K,t,s,l,seed,dt in jobs:direction(L,K,t,s);table(N,L,dt,80)
    with mp.get_context('fork').Pool(6) as p:
        write(name,'N L K target style level seed dt nu'+outcome,p.imap(run,jobs))
if __name__=='__main__':
    jobs=[(48,8,8,.25,'raw',22,s,.025) for s in range(9)]
    jobs+=[(48,8,8,.25,'raw',0,s,.025) for s in range(1,5)]
    jobs+=[(n,8,8,.25,'raw',22,s,dt) for n,dt in [(64,.025),(48,.0125)] for s in (0,1)]
    batch('boxes',jobs)
