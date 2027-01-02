"""Mode-independent energy estimate and optimal single-mode forcing on the actual background."""
from test import w,np,B,eps,shift,write
from scipy.integrate import cumulative_trapezoid as integ

def history(t):
    X,v,N=w.bg(t); b=np.sinh(B*(X+w.x0))
    H=np.sqrt((.5*v*v+w.A*(b-w.e)**2)/3)
    Uxx=2*w.A*B*B*(1+2*b*b-b*w.e)
    md=.5*w.sm*B*np.hypot(1,b)
    return np.exp(N),H,Uxx,md

def envelope(dt):
    t=np.arange(round(80/dt)+1)*dt
    a,H,M,D=history(t)
    g=.5*(np.hypot(3*H,1-M)-3*H)
    p=np.exp(integ(g,t,initial=0));G=p*integ(1/p,t,initial=0)
    for T in [21.55,25,80]:
        i=round(T/dt); d=D[:i+1].max()
        yield [dt,T,p[i],G[i],eps*G[i],d,.5*eps*d*d*G[i],.006/(.5*eps*d*d*G[i])]

def optimal(N,L,T,dt):
    # All distinct 4th-order stencil symbols up to permutations and reflections.
    q=4*(N/L*np.sin(np.pi*np.arange(N//2+1)/N))**2
    q*=1+q*(L/N)**2/12
    from itertools import combinations_with_replacement
    triples=np.array(list(combinations_with_replacement(range(len(q)),3)))
    sym=q[triples].sum(1)
    t=np.arange(round(T/dt))*dt
    a,_,m,_=history(t)
    drift=dt*np.exp(-3*w.bg(t+dt/2)[2])
    kick=a**3*dt;kick[0]*=.5
    def backward(sym,save=False):
        u=np.ones_like(sym);v=np.zeros_like(sym);gain=np.zeros_like(sym)
        push=np.zeros(len(t))
        for j in range(len(t)-1,-1,-1):
            v+=drift[j]*u
            coeff=v*kick[j]
            if save:push[j]=np.sign(coeff[0])
            gain+=abs(coeff)
            u-=(sym/(a[j]*a[j])+m[j])*coeff
        return gain,push
    gains,_=backward(sym)
    winner=gains.argmax()
    _,pulse=backward(sym[winner:winner+1],True)
    z=p=0.
    for j in range(len(t)):
        p+=kick[j]*(pulse[j]-(sym[winner]/a[j]**2+m[j])*z)
        z+=drift[j]*p
    assert abs(z-gains[winner])<1e-9
    return [N,T,dt,len(sym),*triples[winner],np.sqrt(sym[winner]),gains[winner],gains[0],z]

if __name__=='__main__':
    write('bounds','dt T free_gain source_gain scaled_gain max_abs_Dprime direct_coeff ratio_to_trial',
          [r for dt in [.002,.001,.0005] for r in envelope(dt)])
    write('optimal','N T dt triples i j k K_eff max_gain uniform_gain replay',
          (optimal(N,16,T,dt) for N in (48,64) for T in (21.55,25,80) for dt in (.025,.0125)))
