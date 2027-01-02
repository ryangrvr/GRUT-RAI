"""First-hit controls for two disagreements at L=24. No post-hit inference."""
from cubes import *
from pathlib import Path
import ctypes,subprocess
src=Path('cube.c').read_text()
src=src.replace('(.006/(B*B))','(B>0?.006/(B*B):0.)').replace('9*B*B','400.')
assert 'B>0?' in src and src.count('400.')==2
Path('hit.c').write_text(src)
subprocess.run('gcc -O3 -march=native -ffast-math -fopenmp-simd -fPIC -shared hit.c -lm -o hit.so'.split(),check=True)
hit=ctypes.CDLL(str(Path('hit.so').resolve())).evolve
hit.argtypes=kernel.argtypes;hit.restype=kernel.restype
def run(job):
    s,dt,B=job
    n=72;steps=round(36/dt)
    v=initial(n,24,s,19.27)[0].astype(np.float32)
    b=table(n,24,dt,36)
    c=hill(172.10).copy()
    out=np.zeros(2*(steps+1)+1)
    flag=hit(n,24,steps,dt,b.ctypes.data,v[0].ctypes.data,v[1].ctypes.data,c.ctypes.data,out.ctypes.data,B,4)
    assert flag in (-1,0) and np.isfinite(out).all() and np.isfinite(v).all()
    tr=out[:-1].reshape(-1,2)
    assert (tr[:,0].max()>=20)==(flag==-1)
    return [*job,flag==-1,dt*out[-1],tr[:,0].max(),tr[:,1].max()]
if __name__=='__main__':
    law(24);hill(172.10)
    for dt in (.05,.02,.01):table(72,24,dt,36)
    with mp.get_context('fork').Pool(6) as p:
        save('isolate','seed dt B hit end max_local max_global',p.imap(run,[(s,dt,B) for dt in (.05,.02,.01) for B in (0,200) for s in (1,8)]))
