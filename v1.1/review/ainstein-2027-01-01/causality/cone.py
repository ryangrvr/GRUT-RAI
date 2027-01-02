"""Radial causal-stencil solver for angularly averaged first component."""
from radial_limit import project
from box import w,wt,rare
import numpy as np, ctypes as ct,csv, multiprocessing as mp
from pathlib import Path
from scipy.integrate import cumulative_trapezoid,solve_ivp
from scipy.interpolate import PchipInterpolator
lib=ct.CDLL(str(Path(__file__).resolve().parent/'radial.so')).solve
lib.argtypes=[ct.c_int]*4+[ct.c_double]*2+[ct.c_void_p]*6
lib.restype=ct.c_int
times=np.linspace(0,37,74001)
eta=cumulative_trapezoid(np.exp(-w.bg(times)[2]),times,initial=0)
def background(t):
    x,v,A=w.bg(t);a=np.exp(A);y=w.y(t);q=np.sqrt(2/3)*(x+w.x0)
    H=np.sqrt((v*v/2+w.A*(np.sinh(q)-w.e)**2)/3)
    D=a*(2*H+np.sqrt(2/3)*np.tanh(q)*v)
    m=w.cm(t)/y
    b=np.stack([np.sqrt(y),D,.0125*a*np.sqrt(abs(m)),m*a*a+wt[(t/.25).astype(int)],a*a,abs(m)/.42],axis=1)
    return np.ascontiguousarray(b)
def integrate(r,t,b,c,f,v,pulse,amp,save):
    out=np.zeros((len(t),2));u=np.zeros((len(t),save))
    args=[np.ascontiguousarray(x,dtype=float) for x in [b,c,f,v,out,u]]
    ret=lib(len(r),len(t)-1,save,pulse,r[1],amp,*[x.ctypes.data for x in args])
    if ret:raise ArithmeticError(('Newton failure' if ret>0 else 'field stop',ret,r[1]))
    return out,u
def simulate(job):
    seed,d,B,mt=job
    r=np.arange(round(20/d)+1)*d
    e=np.arange(int(np.interp(36,times,eta)/d)+1)*d
    t=PchipInterpolator(eta,times)(e)
    b=background(t)
    c=np.r_[rare.hill(mt),.006/B**2]
    F,P=project(seed,r).T
    f,v=r*F,r*P/w.y(0)
    f[-1]=v[-1]=0
    idx=round(np.interp(20,times,eta)/d)
    args=(r,t,b,c,f,v,idx)
    save=round(5/d)+1
    base,U=integrate(*args,0.,save)
    twin,V=integrate(*args,.01,save)
    delta=np.abs(U-V)[:,1:]*b[:,0:1]/r[None,1:save]
    outside=0; inside=0
    for j in range(len(t)):
        # At j=idx the state is still shared. Support extends by at most d per step.
        lim=.75+max(0,j-idx)*d
        k=0 if j<=idx else int(np.floor(lim/d+1.e-7))
        if k<save-1: outside=max(outside,delta[j,k:].max())
        if k:inside=max(inside,delta[j,:k].max())
    assert outside==0 and inside>0
    R=base[:,1]
    # outermost radial threshold. Use a direct node at r = 3 for arrival.
    def hit(mask):
        ix=np.flatnonzero(mask);return ix[0] if len(ix) else -1
    def time(n):return t[n] if n>=0 else -1
    a=hit(R>=1);h=hit(R>=3*R[a]) if a>=0 else -1
    s=(R[h]-R[a])/(e[h]-e[a]) if h>a>=0 else -1
    i=round(3/d)
    node=abs(U[:,i])*b[:,0]/r[i]
    cone=hit(e>=e[idx]+r[i]-.75)
    arrival=hit(delta[:,i-1]>=.01)
    mark=hit(node>=20)
    result=[*job,t[idx],base[:,0].max(),R[-1],time(hit(R>0)),time(a),time(h),s,time(cone),time(arrival),time(mark),delta[:,i-1].max(),outside,inside]
    records=[[ *job,t[j],e[j],R[j],base[j,0],node[j],delta[j,i-1],.75+e[j]-e[idx]] for j in np.unique(np.searchsorted(t,np.arange(20,35.91,.1))) if j<len(t)]
    return result,records
def batch(name,jobs,n=4):
    with mp.get_context('fork').Pool(n) as pool,open(name+'.csv','w') as f,open(name+'_trace.csv','w') as g:
        a=csv.writer(f,lineterminator='\n');b=csv.writer(g,lineterminator='\n')
        a.writerow('seed dr B mt kick_t peak final_R t20 t1 triple speed cone3 response3 mark3 max_delta3 exterior inside'.split())
        b.writerow('seed dr B mt t eta R peak height3 delta3 cone'.split())
        for row,rec in pool.imap(simulate,jobs):
            print(*row,flush=True);a.writerow(row);b.writerows(rec);f.flush();g.flush()
if __name__=='__main__':
    batch('cone',[(s,d,200,172.52) for d in (.02,.01,.005,.0025) for s in (1,6)])
