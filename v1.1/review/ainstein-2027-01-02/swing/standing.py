"""Independent standing-wave check of the kinetic source and resonant residue."""
from test import np,B,w,eps,run,write
def solve(N,steps,k):
    e=w.e;C=np.hypot(1,e);alpha=B*e/C
    L=4*np.pi;T=8.5*np.pi;dt=T/steps
    c=np.r_[eps,w.A,e,6*k*e/(1+e*e),0.,0.,0.,1.,1.]
    tab=np.tile(np.r_[1.,e,C,0.,dt,dt,e,C,0.,1.],(steps+1,1))
    tab[0,4]=dt/2
    v=np.zeros((2,5,N,N,N+4))
    v[0,0,:,:,2:-2]=np.cos(2*np.pi*np.arange(N)/N)[:,None,None]
    run(v,tab,c,L,4)
    z=v[0,4,:,:,2:-2].mean()/eps
    dc=alpha*3*k/8*(1-np.cos(T))
    expected=3*k-.5
    observed=(z-dc)*16/(alpha*T*np.sin(T))
    return N,steps,k,dt,z,dc,observed,expected,abs(expected-observed)
if __name__=='__main__':
    rows=[solve(n,t,k) for n,t in ((12,512),(24,2048),(32,4096)) for k in (0.,1/6,1.13)]
    write('standing','N steps k dt mean_scaled nonresonant residue expected error',rows)
    print(rows[-3:])
