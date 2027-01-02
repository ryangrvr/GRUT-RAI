"""Finite-time amplitude bound for a test scalar at k=1/6, without damping or heat."""
from patch import B,write,np,solve_ivp
from shake import start
from scipy.integrate import simpson

def row(e):
    A,x0,X,V=start(e)
    def coeff(x,v):
        b=np.sinh(B*(x+x0))
        return np.sqrt((.5*v*v+A*(b-e)**2)/3),2*A*(b-e)*B*np.hypot(1,b),v**2/(6*(1+b*b))
    q=2*np.pi/16
    def rhs(t,y):
        x,v,N,f,p,r,s=y
        H,dU,W=coeff(x,v)
        a=np.exp(N)
        w2=q*q-a*a*W
        return v,-3*H*v-dU,H,p/a,-w2*f/a,s/a,-w2*r/a
    # Fundamental matrix gives real and imaginary parts of a positive-frequency mode.
    sol=solve_ivp(rhs,(0,80),[X,V,0.,1.,0.,0.,-q],method='DOP853',rtol=1e-12,atol=1e-14,dense_output=True)
    assert sol.success
    t=np.linspace(0,80,32001)
    x,v,N,f,p,g,r=sol.sol(t)
    a=np.exp(N);W=coeff(x,v)[2]
    mix=abs(((f+1j*g)-1j*(p+1j*r)/q)/2)
    I=simpson(a*W,x=t);I2=simpson((a*W)[::2],x=t[::2])
    limit=np.sinh(I/(2*q))
    assert abs(I2/I-1)<1e-8 and max(mix)<limit
    assert max(abs((g*p-f*r)/q-1))<1e-8
    return [e,max(W),max(W*a*a),I,I2,limit,mix[-1],max(mix),limit**2,e*e*I]
if __name__=='__main__':
    write('bounds','e max_W max_a2W integral half_grid limit final_abs_mix peak_abs_mix limit_squared e2_integral',map(row,[75,80,90,100,110,120,130,140]))
