import numpy as np,ctypes as ct,sys,csv,multiprocessing as mp
from scipy.integrate import cumulative_simpson
import rare
w=rare.World(1.13,172.52)
eps=(rare.M/rare.Mp)**2
a=np.array([w.A,w.e,w.sm,w.x0,*w.c,eps])
lib=ct.CDLL('./radial.so')
ptr=np.ctypeslib.ndpointer(dtype=float,flags='C_CONTIGUOUS')
lib.run.argtypes=[ptr,ct.c_int,ct.c_double,ct.c_double,ptr,ct.c_int,ptr]
lib.run.restype=None
names='height time eta minout maxin excess shear trace dl dm dp dg sm sp sg base steps'.split()
def prim(u):
    z=u+1e-6
    l=.5*np.log(z)
    b,c,d=w.c
    return z*(.5*z*(b+c*(l-.25)+d*(l*l-.5*l+.125))-1e-6*(b+c*(l-.5)+d*(l*l-l+.5)))
def run(args):
    nu,h,dt,rad,live=args
    r=np.arange(round(rad/h)+1)*h
    n=len(r)
    f,p,*_=w.path(580,1.5,r)
    z=np.clip((r-26)/4,0,1)
    window=nu*(1-z**5*(126-420*z+540*z**2-315*z**3+70*z**4))
    f*=window;p*=window
    df=np.convolve(np.pad(f,2,mode='reflect'),[-1.,8.,0.,-8.,1.],'valid')/(12*h)
    y=w.y(0);u=y*f*f
    bg=.5*w.V**2+w.A*(np.sinh(rare.k6*(w.X+w.x0))-w.e)**2
    drho=.5*eps*(y*(p*p+df*df)+w.cm(0)*f*f+prim(u)-prim(0))
    flux=eps*y*p*df
    s=np.zeros((n+1,9))
    s[:,0]=w.X;s[:,1]=w.V;s[:n,2]=f;s[:n,3]=p
    H=np.sqrt(bg/3)
    s[:,6:8]=H
    if live:
        v=np.full(n,H)
        for _ in range(5):
            dW=np.r_[drho[0]/3,cumulative_simpson(r*r*(drho-r*v*flux),x=r)/r[1:]**3]
            v=np.sqrt(bg/3+dW)
        s[:n,6]=(bg+drho-v*v)/(2*v)
        s[:n,7]=v
    out=np.zeros(len(names))
    lib.run(s,n,h,dt,a,live,out)
    assert np.all(np.isfinite(out))
    row=dict(zip('nu dr dt radius live'.split(),args))
    row.update(zip(names,out))
    row['hit']=int(out[0]>=100)
    print(args,out[:2],out[9:12]/out[12:15] if live and nu else "control",flush=True)
    return row
if __name__=='__main__':
    cases=[(nu,h,t,r,l) for nu in (14.41,16,19.27) for h,t,r in
           [(.08,.01,32),(.04,.005,32),(.02,.0025,32),(.04,.0025,32),(.04,.005,40)] for l in (1,0)]
    cases+=[(0,.04,.005,32,1)]
    if len(sys.argv)>1:cases=cases[:int(sys.argv[1])]
    with mp.get_context('fork').Pool(7) as pool,open('runs.csv','w') as out:
        for i,row in enumerate(pool.imap(run,cases)):
            if not i:
                writer=csv.DictWriter(out,fieldnames=row.keys());writer.writeheader()
            writer.writerow(row);out.flush()
