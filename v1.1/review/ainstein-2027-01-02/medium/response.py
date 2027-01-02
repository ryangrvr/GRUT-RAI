"""Coupled canonical scalar extension of the pinned scalar branch. Branch units throughout."""
import ctypes, subprocess, os, sys, csv, multiprocessing as mp
from pathlib import Path
from functools import lru_cache
from box import w, table, initial, law, rare
from focus import assess, outcome, write
import numpy as np
def build():
    s=(Path(os.environ['PYTHONPATH'])/'front.c').read_text()
    def sub(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,a
        s=s.replace(a,b)
    sub('Real rad2=4.', 'Real rad2=9.')
    sub('9*B*B','B*B',2)
    sub('    int code=0;', '''    Real *source=calloc(V,sizeof(Real));
    if(!source){free(mass);free(damping);return -2;}
    const Real mu=c[3],g0=c[4],shift=c[5],speed2=c[6];
    int code=0;''')
    sub('bg+it*8','bg+it*9')
    sub('h<4','h<5',2)
    sub('mass[v]=m+z*(l0+l*(l1+l2*l)+(.006/(B*B))*h2)*h2;', '''Real field=f[4*V+v];
                source[v]=(z/y)*mu*(.5f*g0*h2-mu*field);
                mass[v]=m+z*((l0+l*(l1+l2*l)+shift)*h2-g0*mu*field);''')
    sub('Real dam=damping[v];','''if(h==4){
                        q[v]+=kick*((speed2*g/y)*lap+source[v]);
                        continue;
                    }
                    Real dam=damping[v];''')
    sub('u[v]+=drift*q[v];','u[v]+=(h==4?(Real)b[8]:drift)*q[v];')
    sub('free(mass);free(damping);return code;', 'free(source);free(mass);free(damping);return code;')
    Path('couple.c').write_text(s)
    for bits in (32,64):
        subprocess.run(['gcc','-O3','-march=native','-ffast-math','-fopenmp-simd','-shared','-fPIC','couple.c','-o',f'm{bits}.so','-lm']+(['-DFP64'] if bits==64 else []),check=True)
@lru_cache(None)
def kernel(bits):
    ev=ctypes.CDLL(str(Path('m%d.so'%bits).resolve())).evolve
    ev.argtypes=[ctypes.c_int,ctypes.c_double,ctypes.c_int,ctypes.c_double]+[ctypes.c_void_p]*5+[ctypes.c_double,ctypes.c_int]
    return ev
@lru_cache(None)
def coeff(n,L,dt,end):
    a=table(n,L,dt,end)
    return np.ascontiguousarray(np.c_[a,np.exp(-3*w.bg((np.arange(len(a))+.5)*dt)[2])*dt])
@lru_cache(None)
def quartic():return rare.hill(172.52)
def go(job):
    seed,kind,mu,shift,N,dt,end,bits=job
    L=16
    b=coeff(N,L,dt,end)
    v=np.zeros((2,5,N,N,N+4),dtype='f' if bits==32 else 'd')
    v[:,:4]=initial(N,L,seed,19.27)[0]
    g=0 if kind in ('base','frozen') else np.sqrt(2*shift)
    c=np.r_[quartic(),mu,g,0 if kind=='bare' else shift,0 if kind=='local' else 1.]
    if kind=='matched':
        v[0,4]=g*b[0,0]*np.sum(v[0,:4]**2,axis=0)/(2*mu)
    out=np.zeros(2*len(b)+1)
    ev=kernel(bits)
    flag=ev(N,L,len(b)-1,dt,b.ctypes.data,v[0].ctypes.data,v[1].ctypes.data,c.ctypes.data,out.ctypes.data,100,4)
    assert flag in (-1,0) and np.isfinite(v).all() and np.isfinite(out).all()
    h=out[:-1].reshape(-1,2)[:int(out[-1])+1]
    s=v[0,4,:,:,2:-2]
    return [*job,*assess(dt*np.arange(len(h)),h[:,0],h[:,1],flag),np.max(np.abs(s))]
def run(name,jobs):
    build();law(16);quartic()
    with mp.get_context('fork').Pool(6) as pool:
        write(name,'seed kind mu shift N dt horizon bits'+outcome+' max_abs_s_end',pool.imap_unordered(go,jobs))
    with open(name+'.csv') as f:rows=list(csv.reader(f))[1:]
    write(name,'seed kind mu shift N dt horizon bits'+outcome+' max_abs_s_end',sorted(rows))
if __name__=='__main__':
    jobs=[(s,mode,mu,d,48,.025,80,32) for s in [1,7] for mode,mu,d in [('base',0,0)]+[('frozen',0,d) for d in (.006,.012)]+[(kind,m,d) for kind in ('wave','bare') for m in (.25,1,4) for d in (.006,.012)]]
    run('pilot',jobs)
