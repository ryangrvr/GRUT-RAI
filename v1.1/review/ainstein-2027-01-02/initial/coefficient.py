"""Predict the long-mode suppression coefficient from the homogeneous trajectory alone."""
from clocks import history,H,w,terms,np,write
from scipy.integrate import simpson
def coefficient(n):
    r,Nend=history()
    t=np.linspace(0,r.t[-1],n+1)
    x,v,N=r.sol(t);h=terms(x,v)[0]
    return H/(3*(w.V/H)**2)*simpson(np.exp(N-Nend)*(v/h)**2,x=t)
if __name__=='__main__':
    rows=[(n,coefficient(n)) for n in [4096,8192,16384,32768]]
    print(rows)
    write('coefficient','intervals coefficient',rows)
