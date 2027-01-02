"""Independent linear transfer check. Tests the 3D time integrator against a single
exact lattice mode, plus stationary-point curvature and fixed-seed grid matching."""
import numpy as np
from scipy.integrate import solve_ivp
from box import w,law,initial,table,kern
def linear(dt):
    N=32;L=16;T=16;dx=L/N
    bg=table(N,L,dt,T).copy()
    bg[:,3]=w.cm(np.arange(len(bg))*dt)*np.exp(3*w.bg(np.arange(len(bg))*dt)[2])
    bg[:,5]=1.
    c=np.zeros(3)
    q=np.array([2,-2,1])*(2*np.pi/L)
    k2=np.sum(4*np.sin(q*dx/2)**2*(1+np.sin(q*dx/2)**2/3))/dx**2
    def fun(t,v):
        a=np.exp(w.bg(t)[2]);y=w.y(t)
        return [v[1]/a**3/y,-(a*y*k2+a**3*w.cm(t))*v[0]]
    ref=solve_ivp(fun,[0,T],[1.,.3],rtol=1e-11,atol=1e-13,method='DOP853').y[0,-1]
    state=np.zeros((2,4,N,N,N+4))
    wave=np.cos(np.einsum('i,ijkl->jkl',q,np.indices((N,N,N))*dx))
    state[0,0,:,:,2:-2]=wave
    state[1,0,:,:,2:-2]=.3*wave
    out=np.zeros(2*len(bg)+1)
    code=kern(64)(N,L,len(bg)-1,dt,bg.ctypes.data,state[0].ctypes.data,state[1].ctypes.data,c.ctypes.data,out.ctypes.data)
    assert code==0
    return np.max(abs(state[0,0,:,:,2:-2]-ref*wave))
errors=[linear(dt) for dt in (.1,.05,.025)]
print('mode sup errors',errors,'ratios',np.array(errors[:-1])/errors[1:])
assert min(np.array(errors[:-1])/errors[1:])>3.8
for L in (16,24,32):
    vec,amp,a,G,sigma=law(L)
    k=vec*(2*np.pi/L)
    hmax=-np.inf
    for seed in range(1,9):
        z=np.random.default_rng(seed).normal(size=(4,2,len(a)))
        z[:,0]+=(np.array([19.27,0,0,0])-z[:,0]@a)[:,None]*a
        z[0,1]-=(G@z[0,1])@G
        # Hessian of vector norm at fixed origin, including gradients of transverse parts.
        b=np.repeat(k,2,axis=0)
        grad=(z[:,1]*a)@b
        hess=-(b.T*(z[0,0]*a))@b+grad[1:].T@grad[1:]/19.27
        hmax=max(hmax,np.linalg.eigvalsh(hess).max())
    print('L, largest Hessian eigenvalue across 8',L,hmax)
    assert hmax<0
v=initial(32,16,2,19.27)[0][:,:,:,:,2:-2]
u=initial(48,16,2,19.27)[0][:,:,:,:,2:-2]
err=np.max(abs(v[:,:,::2,::2,::2]-u[:,:,::3,::3,::3]))
print('matched common nodes',err)
assert err<1e-12
