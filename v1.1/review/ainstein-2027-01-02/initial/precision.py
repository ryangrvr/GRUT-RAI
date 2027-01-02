"""Avoid subtracting a common time delay by using Rdot directly."""
from clocks import *
def compare():
    r,_=history();t=r.t[-1]
    x,v,N=r.sol(t);h,vp,_,sl=terms(x,v)
    rows=[]
    for k in [Klow]+[H*2.**(-j) for j in range(1,11)]:
        for before in (5,6):
            _,q,p,qr,pr=propagate(k,before)
            frac=(p/q-vp/v-sl*h)/(3*h)
            assert abs(frac-qr/q)<1e-9
            rows.append([k,k/h,before,abs(qr/q),abs(frac),abs(frac)/(k/h)**2])
    write('precision','K ratio before_exit projected direct scaled',rows)
if __name__=='__main__':compare()
