"""3. The dark waves fall together: three-part wave with weight and its own gravity, on a grid, from our own unevenness.   python clumps_fall.py N box seed y_end [threads]
Units: a = 1 when light and matter weigh the same (y), k in k_u = sqrt(m a_eq^2 H_eq). kinetic: k^2 / (sqrt2 y sqrt(1+y)) d y ; pull: only the dark part falls (share f of all matter)"""
import sys,json,time,os;os.environ.setdefault('NUMBA_NUM_THREADS','4')
import numpy as np,scipy.fft as F,numba as nb
from scipy.integrate import solve_ivp,quad
from clumps_weight import dark,Om,H0,MeV,T0,Ms,eV,c,hc,Ha,gS,_a
G=6.6743e-11;hb=1.054572e-34;fd=Om['d']/(Om['d']+Om['b'])
rho0=3*(H0*2.99792458e8/hc)**2/(8*np.pi*G);Or=4.18e-5/.6826**2*1.012;aeq=Or/(Om['d']+Om['b']);Heq=np.sqrt(2*(Om['d']+Om['b'])*aeq**-3)*H0   # eV ; light with three kinds of neutrinos and a little more
@nb.njit(parallel=True,fastmath=True,cache=True)
def turn(p,ph,mean):                                                # a wave in the pull: each place turns by its own angle
    n=p.shape[0]
    for i in nb.prange(n):
        for j in range(n):
            for l in range(n):w=ph[i,j,l]-mean;p[i,j,l]*=np.complex64(complex(np.cos(w),np.sin(w)))
@nb.njit(parallel=True,fastmath=True,cache=True)
def go(p,e,f):                                                      # a wave alone: each wave length turns by k^2, a product of three directions
    n=p.shape[0]
    for i in nb.prange(n):
        for j in range(n):
            w=e[i]*e[j]*f
            for l in range(n):p[i,j,l]*=w*e[l]
@nb.njit(parallel=True,fastmath=True,cache=True)
def dense(a,b,c,o):
    n=a.shape[0]
    for i in nb.prange(n):
        for j in range(n):
            for l in range(n):o[i,j,l]=a[i,j,l].real**2+a[i,j,l].imag**2+b[i,j,l].real**2+b[i,j,l].imag**2+c[i,j,l].real**2+c[i,j,l].imag**2
def units(m):                                                       # k_u per metre, dark matter in (1/k_u)^3 in suns
    ku=np.sqrt(m*Heq)*aeq/hc;return ku,rho0*Om['d']/ku**3/Ms
q0=lambda y:np.log((np.sqrt(1+y)-1)/(np.sqrt(1+y)+1))
def drift(D,yi,end=20.):                                            # how far each wave has turned, besides m t, from a = end a* to y = yi (light kinds as they were)
    m=D['m'];x=np.linspace(np.log(D['s']*end),np.log(yi*aeq),3000);a=np.exp(x);H=np.where(a<_a[0],Ha(a),np.sqrt(Or*a**-4+(Om['d']+Om['b'])*a**-3)*H0);u=(D['K']*D['s']*m)[:,None]/a;return np.trapezoid(u*u/(np.sqrt(u*u+m*m)+m)/H,x,axis=1)
def start(D,N,L,seed,yi):
    ku,_=units(D['m']);r=np.random.default_rng(seed);k=2*np.pi*np.fft.fftfreq(N,L/N);K=np.sqrt(k[:,None,None]**2+k[None,:,None]**2+k[None,None,:]**2).astype(np.float32);K[0,0,0]=1;g=F.fftn(r.normal(size=(N,)*3).astype(np.float32),workers=TH)
    lg=np.log(D['K']*D['ks']/ku);am=np.log(np.sqrt(D['P']));fine=np.linspace(lg[0],lg[-1],6000);ph=np.interp(fine,lg,drift(D,yi)/np.exp(2*lg))*np.exp(2*fine)-np.interp(fine,lg,np.unwrap(np.angle(D['psi'])));x=np.log(K);T=np.exp(np.interp(x,lg,am))*K**-1.5*np.exp(-1j*np.interp(x,fine,ph));T[(x>lg[-1])]=0;T[0,0,0]=0;g=(g*T).astype(np.complex64)
    psi=[F.ifftn(1j*g*(q/K).astype(np.float32),workers=TH) for q in(k[:,None,None],k[None,:,None],k[None,None,:])];n=np.sqrt(sum(np.mean(abs(p)**2) for p in psi));return [(p/n).astype(np.complex64) for p in psi],k
def power(d,k,L):                                                   # unevenness of the density against wave length
    N=len(k);K=np.sqrt(k[:,None,None]**2+k[None,:,None]**2+k[None,None,:N//2+1]**2);P=abs(F.rfftn(d,workers=TH))**2/N**6*L**3;b=np.geomspace(2*np.pi/L*.9,k.max(),18);i=np.digitize(K.ravel(),b);w=np.full(K.shape,2.);w[:,:,0]=1;w[:,:,-1]=1;n=np.bincount(i,w.ravel(),20);s=np.bincount(i,(w*P*K**3/2/np.pi**2).ravel(),20);kk=np.bincount(i,(w*K).ravel(),20);ok=(n>0)&(np.arange(20)>0);return kk[ok]/n[ok],s[ok]/n[ok]
# the shape of a single dense core at rest: phi'' + 2 phi'/r = 2(U - g) phi, U'' + 2U'/r = phi^2, phi(0) = 1
def shape():
    f=lambda r,y,g:[y[1],2*(y[2]-g)*y[0]-2*y[1]/r,y[3],y[0]**2-2*y[3]/r]
    lo,hi=0.,2.
    for _ in range(60):
        g=(lo+hi)/2;s=solve_ivp(f,(1e-4,12),[1,0,0,0],args=(g,),rtol=1e-9,atol=1e-11,events=[lambda r,y,g:y[0],lambda r,y,g:y[0]-1.5]);s.t_events
        if len(s.t_events[0]):hi=g
        else:lo=g
    s=solve_ivp(f,(1e-4,6.),[1,0,0,0],args=(lo,),rtol=1e-9,atol=1e-11,dense_output=True);r=np.linspace(1e-4,6.,4000);p=s.sol(r)[0];return np.trapezoid(p*p*r*r,r),np.interp(-.5,-p*p,r)
def cores(psi,y,L,m,Msh,rh):                                        # tops of the density: mass from the height, if the width at half height is that of a core at rest
    rho=sum(abs(p)**2 for p in psi);N=rho.shape[0];ku,M1=units(m);big=rho>30.;top=big.copy()
    for ax in(0,1,2):
        for s in(1,-1):top&=rho>=np.roll(rho,s,ax)
    ii=np.argwhere(top);out=[];dx=L/N;mk=m*eV/c**2
    for i in ii:
        r0=rho[tuple(i)]
        if r0<60:continue
        w=min(8,N//8);q=rho[np.ix_(*[(np.arange(j-w,j+w+1))%N for j in i])];g=np.arange(-w,w+1);R=np.sqrt(g[:,None,None]**2+g[None,:,None]**2+g[None,None,:]**2)*dx;b=np.digitize(R.ravel(),np.arange(0,w*dx,dx*.7));n=np.bincount(b);pr=np.bincount(b,q.ravel())/np.maximum(n,1);rr=np.bincount(b,R.ravel())/np.maximum(n,1);ok=n>0;pr,rr=pr[ok],rr[ok];hw=np.interp(-r0/2,-np.minimum.accumulate(pr),rr)
        rp=r0*rho0*Om['d']/(y*aeq)**3;lam=(4*np.pi*G*rp*hb**2/(mk**2*c**0)/1.)**.25          # central density -> scale: lam^4 = 4 pi G rho hb^2/m^2 (m/s units: velocity^2...)
        l=(4*np.pi*G*rp)**.25*np.sqrt(mk/hb);hwt=rh/l*ku/(y*aeq);Mc=Msh*(hb/(G*mk))*(hb/mk)*l/Ms*1.;out.append((Mc,r0,hw/hwt,hwt/dx))
    return np.array(out).reshape(-1,4)
if __name__=='__main__':
    N,L,seed,ye=int(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]);TH=int(sys.argv[5]) if len(sys.argv)>5 else 4;D=dark(90.,1.3);m=D['m'];ku,M1=units(m);t0=time.time();yi=.02
    MJ=4*np.pi/3*rho0*Om['d']*(np.pi*1./(3*fd)**.25/ku)**3/Ms;Msh,rh=shape();print('weight %.3e eV ; edge scale k* = %.3f, lumps can fall below k = %.2f (ratio %.2f) ; mass that belongs to it %.2e suns ; core at rest: %.4f, half width %.3f ; drift before the start %.1f k^2'%(m,D['ks']/ku,(3*fd)**.25,(3*fd)**.25/(D['ks']/ku),MJ,Msh,rh,np.interp(0,np.log(D['K']*D['ks']/ku),drift(D,yi))))
    psi,k=start(D,N,L,seed,yi);rho=sum(abs(p)**2 for p in psi);kk,pw=power(rho-1,k,L);ks=D['ks']/ku;print('unevenness at the start: '+' '.join('%.2f:%.3f'%(a/ks,b) for a,b in zip(kk,pw))+'  (wave number in k*: strength)');lo=(kk/ks<.7)&(kk>0);print('   long waves: %.2f x (k/k*)^3'%np.mean(pw[lo]/(kk[lo]/ks)**3))
    kr=(k[:,None,None]**2+k[None,:,None]**2+k[None,None,:N//2+1]**2).astype(np.float32);kr[0,0,0]=1;kn=k.max();y=yi;res=[];nxt=[1.,2.,3.,4.,5.,6.,7.];st=0
    N3=np.complex64(1./N**3);rho=np.empty((N,)*3,np.float32);ek=lambda w:np.exp(-1j*w*k*k).astype(np.complex64)
    def alone(w):
        for p in psi:q=F.fftn(p,workers=TH,overwrite_x=True);go(q,ek(w),np.complex64(1));p[...]=F.ifftn(q,workers=TH,overwrite_x=True)
    step=lambda y:min(2.6/(kn*kn/np.sqrt(2)/np.sqrt(1+y)),.04,np.log(min([z for z in nxt if z>y*1.0000001]+[ye])/y))
    while y<ye-1e-9:
        y2=y*np.exp(step(y));kin=(q0(y2)-q0(y))/np.sqrt(2)/2;grav=3*np.sqrt(2)/4*fd*2*(np.sqrt(1+y2)-np.sqrt(1+y))
        if st==0:alone(kin)
        dense(*psi,rho);ph=F.irfftn(F.rfftn(rho,workers=TH)/kr*np.float32(grav),s=(N,)*3,workers=TH)
        for p in psi:turn(p,ph,np.float32(ph.mean()))
        y=y2;out=any(abs(y-z)<1e-6 for z in nxt) or y>=ye-1e-9;st=0 if out else st+1;alone(kin+(0 if out else (q0(y*np.exp(step(y)))-q0(y))/np.sqrt(2)/2))
        if out:
            q=cores(psi,y,L,m,Msh,rh);rho=sum(abs(p)**2 for p in psi);good=q[(q[:,2]>.7)&(q[:,2]<1.4)&(q[:,3]>1.2)] if len(q) else q;tot=L**3*M1;res.append(dict(y=y,cores=good[:,0].tolist() if len(good) else [],all=len(q),coarse=int((q[:,3]<=1.2).sum()) if len(q) else 0,top=float(rho.max()),norm=float(rho.mean())))
            print('   y %.0f (%4.0f s): densest place %.0f times the mean ; tops above 60: %d, of them %d too fine for the grid ; %d have the shape of a core at rest: masses %s suns, together %.1f in 100 of all'%(y,time.time()-t0,rho.max(),len(q),res[-1]['coarse'],len(good),'%.1e to %.1e, middle %.1e'%(good[:,0].min(),good[:,0].max(),np.median(good[:,0])) if len(good) else '-',100*good[:,0].sum()/tot if len(good) else 0),flush=True)
    json.dump(dict(N=N,L=L,seed=seed,m=m,MJ=MJ,res=res),open('clumps_fall_%d_%d.json'%(N,seed),'w'))
