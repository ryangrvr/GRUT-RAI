"""Keep the original force throughout the first-hit domain. Compare to no regulator."""
from isolate import *
src=Path('cube.c').read_text()
assert src.count('(.006/(B*B))*h2')==1
src=src.replace('mass[v]=m+', '''Real gate=0;
                if(h2>400){
                    Real u=h2>=1600?1:(sqrtf(h2)-20.f)*.05f;
                    gate=u*u*(3.f-2.f*u);
                }
                mass[v]=m+''').replace('(.006/(B*B))*h2','(.006/(B*B))*gate*h2')
Path('gated.c').write_text(src)
subprocess.run('gcc -O3 -march=native -ffast-math -fopenmp-simd -fPIC -shared gated.c -lm -o gated.so'.split(),check=True)
gated=ctypes.CDLL(str(Path('gated.so').resolve())).evolve
gated.argtypes=kernel.argtypes;gated.restype=kernel.restype
def compare(s):
    n,L,dt=72,24,.02
    t=np.arange(4001)*dt
    a=initial(n,L,s,19.27)[0].astype(np.float32)
    b=table(n,L,dt,80)
    c=hill(172.10).copy()
    data=[]
    for fun,B in ((hit,0),(gated,200)):
        v=a.copy()
        out=np.zeros(8003)
        flag=fun(n,L,4000,dt,b.ctypes.data,v[0].ctypes.data,v[1].ctypes.data,c.ctypes.data,out.ctypes.data,B,4)
        assert flag in (-1,0) and np.isfinite(v).all() and np.isfinite(out).all()
        tr=out[:-1].reshape(-1,2)[:int(out[-1])+1]
        data.append((tr,flag))
    (r,rf),(g,gf)=data
    assert (r[:,0].max()>=20)==(rf==-1)
    size=min(len(r),len(g))
    delta=np.max(abs(r[:size]-g[:size]))
    return [s,t[len(r)-1] if rf else -1,r[:,0].max(),delta,gf,*report(t[:len(g)],g[:,0],gf),g[:,1].max()]
if __name__=='__main__':
    law(24);hill(172.10);table(72,24,.02,80)
    with mp.get_context('fork').Pool(6) as p:
        save('gated','seed unstabilized_first unstabilized_peak max_trace_difference code verdict first last peak late_min late_max final global_peak',p.imap_unordered(compare,range(1,9)))
    with open('gated.csv') as f:header,*rows=csv.reader(f)
    save('gated',' '.join(header),sorted(rows))
