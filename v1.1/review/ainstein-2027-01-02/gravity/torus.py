"""Project only the canonical momenta and preserve all seven linear conditions."""
import numpy as np,csv
from scipy.fft import fftn,ifftn
import box
from sphere import prim,eps,w
L=16
nu=19.27
def neutral(n,seed):
    vec,amp,a,G,_=box.law(L)
    field=box.initial(n,L,seed,nu)[0]
    f,p=field[:,:,:,:,2:-2]
    index=(slice(None),*vec.T)
    def modes(x):
        z=fftn(x,axes=(-3,-2,-1))[index]*(2/n**3)
        return np.stack((z.real,-z.imag),axis=1)
    fm=modes(f);z=modes(p)/amp[:,1]
    # q is the map from unit-normal P coefficients to spatial mean T_0i / eps.
    q=np.einsum('abm,m,mi->iabm',np.stack((fm[:,1],-fm[:,0]),axis=1),amp[:,1]/2,vec*(2*np.pi/L))
    M=q.reshape(3,-1)
    C=np.zeros((7,*z.shape))
    for j in range(4):C[j,j,0]=a[1::2]
    C[4:,0,1]=G[:,1::2]
    C=C.reshape(7,-1)
    N=M-(M@C.T)@np.linalg.solve(C@C.T,C)
    dp=-N.T@np.linalg.solve(N@N.T,M@z.ravel())
    err=np.max(abs(C@dp))
    d=dp.reshape(z.shape)*amp[:,1]
    t=np.zeros_like(p,dtype=complex)
    t[index]=(d[:,0]-1j*d[:,1])*n**3
    p+=ifftn(t,axes=(-3,-2,-1)).real
    return field,M@z.ravel(),np.linalg.norm(dp),np.linalg.norm(d)/np.linalg.norm(z*amp[:,1]),err

def fft(x):return fftn(x,axes=(-3,-2,-1))
def inv(x):return ifftn(x,axes=(-3,-2,-1)).real
def solve(n,seed):
    assert n%2
    out,mom,size,rel,err=neutral(n,seed)
    f,p=out[:,:,:,:,2:-2]
    k=np.array(np.meshgrid(*([np.fft.fftfreq(n)*n*(2*np.pi/L)]*3),indexing='ij'))
    k2=(k*k).sum(0);k2[0,0,0]=1
    df=inv(1j*k[:,None]*fft(f))
    s=(df*p).sum(1)
    res=np.linalg.norm(s.mean((1,2,3)))
    y=w.y(0);u=y*(f*f).sum(0)
    r=.5*((p*p).sum(0)/y+y*(df*df).sum((0,1))+w.cm(0)*u/y+prim(u)-prim(0))
    th0=np.sqrt(3*(w.V**2/2+w.A*(np.sinh(box.rare.k6*(w.X+w.x0))-w.e)**2))
    # dtheta and shear are scaled by eps to keep the residual above roundoff.
    sig2=0.;eye=np.eye(3)[:,:,None,None,None]
    shat=fft(s)
    for _ in range(4):
        b=3*r+1.5*eps*sig2
        dtheta=b/(np.sqrt(th0*th0+eps*b)+th0)
        src=shat+2j/3*k*fft(dtheta)
        W=-(src-.25*k*(k*src).sum(0)/k2)/k2
        W[:,0,0,0]=0
        g=1j*k[:,None]*W[None]
        sig=inv(g+g.swapaxes(0,1)-2/3*eye*np.einsum('ii...->...',g))
        sig2=(sig*sig).sum((0,1))
    ham=((2*th0+eps*dtheta)*dtheta)/3-.5*eps*sig2-r
    div=inv((1j*k[:,None]*fft(sig)).sum(0)-2j/3*k*fft(dtheta))-s
    # Tidal curvature and initial derivative of the TT expansion, scaled by eps.
    grad=y*np.einsum('ia...,ja...->ij...',df,df)
    theta=th0+eps*dtheta
    electric=theta*sig/3-eps*np.einsum('ia...,ja...->ij...',sig,sig)-.5*grad
    electric-=eye*np.einsum('ii...->...',electric)/3
    curl=np.empty_like(sig)
    for i in range(3):
        j,l=(i+1)%3,(i+2)%3
        curl[i]=inv(1j*(k[j]*fft(sig[l])-k[l]*fft(sig[j])))
    magnetic=.5*(curl+curl.swapaxes(0,1))
    proj=eye-k[:,None]*k[None,:]/k2
    acc=fft(grad-theta*sig)
    tmp=np.einsum('ia...,aj...->ij...',proj,acc)
    tt=np.einsum('ia...,aj...->ij...',tmp,proj)
    tt-=.5*proj*np.einsum('ii...->...',tt)
    tt[:,:,0,0,0]=0
    rms=lambda x: eps*np.sqrt((x*x).sum((0,1)).mean())
    return [n,seed,*mom,np.linalg.norm(mom),size,rel,err,res,eps*np.max(abs(dtheta)),eps*np.sqrt(sig2.max()),
            abs(ham).max()/abs(r).max(),abs(div).max()/abs(s).max(),abs(np.einsum('ii...->...',sig)).max(),
            rms(electric),rms(magnetic),rms(inv(tt)),abs(np.einsum('i...,ij...->j...',k,tt)).max()/abs(tt).max(),
            abs(np.einsum('ii...->...',tt)).max()/abs(tt).max()]
if __name__=='__main__':
    with open('torus.csv','w') as f:
        writer=csv.writer(f)
        writer.writerow('N seed sx sy sz norm cost relative_dP condition_error neutral_error max_dtheta max_shear ham div trace electric magnetic tt_rate tt_div tt_trace'.split())
        for n in (33,49):
            for seed in range(1,9):
                row=solve(n,seed);writer.writerow(row);f.flush()
                print(row,flush=True)
