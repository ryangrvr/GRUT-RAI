"""The Higgs relation shaken with all four carriers on the grid: the three of the weak force and the one that belongs to y (electricity).   python shake_all.py N k g gy [seed start top mt L tend]   g = 0, gy = 0: without them ; start = 1: carriers begin with the smallest unrest, 0: at rest ; top: loss of the Higgs relation into top quarks, per beat (3 y^2/16 pi x its own beat = about 0.02)   (needs gcc)"""
import sys,os,subprocess,numpy as np
from shake import start,k6,Mp,run
HERE=os.path.dirname(os.path.abspath(__file__));EXE=os.path.join(os.environ.get('TMPDIR','/tmp'),'shake_all_%d'%os.getuid())
def go(N,k,g,gy=0.,seed=1,quiet=0,top=0.,mt=172.52,L=20.,tend=25.,al=.1180,e=90.,m=3.3e13,kcut=8.,wave=0.,cfl=.1,base=None,snap=-1.,snapfile='/dev/null',y2top=0.):
    if not os.path.exists(EXE) or os.path.getmtime(EXE)<os.path.getmtime(HERE+'/shake_all.c'):subprocess.run(['gcc','-O3','-march=native','-ffast-math','-o',EXE,HERE+'/shake_all.c','-lm'],check=True)
    A,x0,X0,V0=start(e);sm=6*k*e/(1+e*e);mu,q=run(mt-.57,al);u=np.log(mu/m);w=(mu>1e10)&(mu<1e17);c=np.polyfit(u[w],q[4][w],2);rg=np.random.default_rng(seed);dx=L/N;k1=2*np.pi*np.fft.fftfreq(N,dx);kv=np.array(np.meshgrid(k1,k1,k1,indexing='ij'));K=np.sqrt((kv**2).sum(0));cut=(K>0)&(K<kcut);K1=np.where(K>0,K,1)
    y=np.cosh(k6*(X0+x0))/np.cosh(k6*x0);mh2=.5*sm*(e-np.sinh(k6*(X0+x0)));om=np.sqrt(K**2+mh2);
    def nz():                                                       # chance, wave by wave. base: the chance of a coarser grid, so that finer grids begin with the same waves
        if base is None or base==N:return np.fft.fftn(rg.normal(size=(N,)*3))*np.sqrt(N**3/L**3)
        q=np.fft.fftn(rg.normal(size=(base,)*3))*np.sqrt(base**3/L**3)*(N/base)**3;o=np.zeros((N,)*3,complex);j=np.fft.fftfreq(base,1/base).astype(int);h=abs(j)<base//2;j=j[h];o[np.ix_(j,j,j)]=q[np.ix_(h,h,h)];return o
    nz=nz
    f=np.empty((N,N,N,4));p=np.empty((N,N,N,4))
    for i in range(4):f[...,i]=np.fft.ifftn(np.where(cut,1/np.sqrt(2*om),0)*nz()).real/np.sqrt(y);p[...,i]=np.fft.ifftn(np.where(cut,np.sqrt(om/2),0)*nz()).real*np.sqrt(y)
    d=(1-np.exp(-1j*kv*dx))/dx;d2=(abs(d)**2).sum(0);d2[0,0,0]=1;AA=np.zeros((3,3,N,N,N));EE=np.zeros((3,3,N,N,N))
    if g>0:
        F,W=np.moveaxis(f,-1,0),np.moveaxis(p,-1,0);C=-g/2*(-W[0]*F[1:]+W[1:]*F[0]-np.cross(F[1:],W[1:],axis=0))
        for s in range(3):
            if quiet:
                for X,am in((AA,1/np.sqrt(2*K1)),(EE,np.sqrt(K1/2))):z=np.array([np.where(cut,am,0)*nz() for _ in range(3)]);z-=d.conj()*(d*z).sum(0)/d2;X[:,s]=np.fft.ifftn(z,axes=(1,2,3)).real
        # each place has to give out as much as its charge says, with the turning by the links: solve, look what is left, solve again
        mul=lambda a,b:np.stack([a[0]*b[0]-(a[1:]*b[1:]).sum(0),*(a[0]*b[1:]+b[0]*a[1:]-np.cross(a[1:],b[1:],axis=0))]);cj=lambda a:np.stack([a[0],-a[1],-a[2],-a[3]]);UU=[]
        for i in range(3):a=AA[i]*(-g*dx/2);n=np.linalg.norm(a,axis=0)+1e-30;UU.append(np.stack([np.cos(n),*(a*np.sin(n)/n)]))
        C-=C.mean(axis=(1,2,3),keepdims=True)
        for _ in range(14):
            R=C.copy()
            for i in range(3):u=np.roll(UU[i],1,i+1);z=np.roll(EE[i],1,i+1);z=mul(mul(cj(u),np.stack([0*z[0],*z])),u)[1:];R+=(EE[i]-z)/dx
            left=np.sqrt((R**2).sum()/(C**2).sum());rr=np.fft.fftn(-R,axes=(1,2,3));rr[:,0,0,0]=0;EE+=np.fft.ifftn(d.conj()[:,None]*rr[None]/d2,axes=(2,3,4)).real
        if os.environ.get('SHOW'):print('   charge balance at the start, share left: %.1e'%left)
    TH=np.zeros((3,N,N,N));EY=np.zeros((3,N,N,N))
    if gy>0:
        kx=np.stack([-f[...,3],-f[...,2],f[...,1],f[...,0]],-1);rho=gy/2*(kx*p).sum(-1);rho-=rho.mean();rr=np.fft.fftn(rho);rr[0,0,0]=0;EY=np.fft.ifftn(d.conj()*rr[None]/d2,axes=(1,2,3)).real      # each place gives out as much as its charge says
        if quiet:
            for X,am in((TH,1/np.sqrt(2*K1)),(EY,np.sqrt(K1/2))):z=np.array([np.where(cut,am,0)*nz() for _ in range(3)]);z-=d.conj()*(d*z).sum(0)/d2;X+=np.fft.ifftn(z,axes=(1,2,3)).real
        if wave:f=f*0;p=p*0;EY=EY*0;TH=TH*0;TH[1]=wave*np.cos(2*np.pi*3*np.arange(N)/N)[:,None,None]                   # one small wave of it alone, for the check
    dat=[np.array([A,e,sm,(m/Mp)**2,x0,c[2],c[1],c[0],X0,V0]).tobytes(),f.astype(np.float32).tobytes(),p.astype(np.float32).tobytes()]
    for q_ in range(3):
        a=np.moveaxis(AA[q_],0,-1)*(-g*dx/2);n=np.linalg.norm(a,axis=-1)+1e-30;dat+=[np.concatenate([np.cos(n)[...,None],a*(np.sin(n)/n)[...,None]],-1).astype(np.float32).tobytes(),np.moveaxis(EE[q_],0,-1).astype(np.float32).tobytes()]
    for q_ in range(3):dat+=[(TH[q_]*(-gy*dx/2)).astype(np.float32).tobytes(),EY[q_].astype(np.float32).tobytes()]
    r=subprocess.run([EXE,str(N),str(L),str(tend),str(cfl*dx),str(g),str(top),str(gy),str(snap),snapfile,str(y2top)],input=b''.join(dat),capture_output=True).stdout.decode().split('\n');rows=np.array([[float(x) for x in l.split()] for l in r if l and l[0].isdigit()]);return rows,' '.join(l for l in r if l and l[0] in'FSG')
if __name__=='__main__':
    a=sys.argv;N,k,g,gy=int(a[1]),float(a[2]),float(a[3]),float(a[4]);o=[float(x) for x in a[5:]];kw=dict(zip(('seed','quiet','top','mt','L','tend'),o));kw['seed']=int(kw.get('seed',1));rows,end=go(N,k,g,gy,**kw)
    if os.environ.get('SHOW'):
        for l in rows[::3]:print('   t %4.0f room x%.2f swing %+.3f h_rms %.3f h_max %.2f | carriers: electric %.2e magnetic %.2e'%tuple(l))
    print('N %d k %.2f g %.2f gy %.2f seed %d carriers %s, top %.2f: %s | largest h %.1f, carriers at the end %.1e, electric %.1e'%(N,k,g,gy,kw['seed'],'with unrest' if kw.get('quiet') else 'at rest',kw.get('top',0),end,rows[:,4].max(),rows[-1,5]+rows[-1,6],rows[-1,7]+rows[-1,8]))
