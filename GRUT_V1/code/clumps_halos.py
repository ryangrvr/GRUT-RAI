"""4. The looser clumps: bodies with their own gravity, from our own unevenness, once with and once without ordinary matter that falls along.   python clumps_halos.py [particles per side] [seed]
Lengths in waves of the edge (2 pi / k*), y = size of space, 1 when light and matter weigh the same."""
import sys,json,time,os;os.environ.setdefault('NUMBA_NUM_THREADS','4')
import numpy as np,scipy.fft as F,numba as nb
from scipy.integrate import solve_ivp
from clumps_weight import dark,Om
from clumps_fall import units,aeq,rho0,fd
from yardstick_burst import k6
Ms=1.98847e30
def uneven(D,n=900):                                                 # unevenness of the density from two waves of the field; half of arXiv 1504.02102, since swing and height are independent (arXiv 2203.10100, footnote 44)
    lk=np.log(D['K']);x=np.linspace(lk[0],lk[-1],n);d=x[1]-x[0];a=np.exp(x);f=np.exp(np.interp(x,lk,np.log(D['P'])));Q,R=np.meshgrid(a,a,indexing='ij');ff=f[:,None]*f[None]/(Q*R)**3;out=[]
    for k in D['K']:ok=(R>abs(Q-k))&(R<Q+k);out.append(k*k/8*np.sum(np.where(ok,(k*k-Q*Q-R*R)**2*ff,0))*d*d)
    return np.array(out)
def growth(f,ys):                                                    # slow growth of a long wave, if only the share f of all matter falls
    s=solve_ivp(lambda y,u:[u[1],-(2+3*y)/(2*y*(1+y))*u[1]+1.5*f*u[0]/(y*(1+y))],(1e-4,max(ys)*1.001),[1+1.5*f*1e-4,1.5*f],rtol=1e-9,atol=1e-12,dense_output=True);return s.sol(np.array(ys))[0]
@nb.njit(fastmath=True,cache=True)
def put(x,L,N,g):
    g[:]=0;c=N/L
    for i in range(x.shape[0]):
        a=x[i,0]*c;b=x[i,1]*c;d=x[i,2]*c;i0=int(a);j0=int(b);k0=int(d);u=a-i0;v=b-j0;w=d-k0;i0%=N;j0%=N;k0%=N;i1=(i0+1)%N;j1=(j0+1)%N;k1=(k0+1)%N
        g[i0,j0,k0]+=(1-u)*(1-v)*(1-w);g[i1,j0,k0]+=u*(1-v)*(1-w);g[i0,j1,k0]+=(1-u)*v*(1-w);g[i0,j0,k1]+=(1-u)*(1-v)*w;g[i1,j1,k0]+=u*v*(1-w);g[i1,j0,k1]+=u*(1-v)*w;g[i0,j1,k1]+=(1-u)*v*w;g[i1,j1,k1]+=u*v*w
@nb.njit(parallel=True,fastmath=True,cache=True)
def pull(x,p,L,N,g,f):                                              # force = difference of the pull between neighbours, shared out as the bodies were
    c=N/L;h=f*c/2
    for i in nb.prange(x.shape[0]):
        a=x[i,0]*c;b=x[i,1]*c;d=x[i,2]*c;i0=int(a);j0=int(b);k0=int(d);u=a-i0;v=b-j0;w=d-k0
        for s in range(8):
            o=s&1;q=(s>>1)&1;r=(s>>2)&1;W=(u if o else 1-u)*(v if q else 1-v)*(w if r else 1-w);I=(i0+o)%N;J=(j0+q)%N;K=(k0+r)%N
            p[i,0]-=h*W*(g[(I+1)%N,J,K]-g[I-1,J,K]);p[i,1]-=h*W*(g[I,(J+1)%N,K]-g[I,J-1,K]);p[i,2]-=h*W*(g[I,J,(K+1)%N]-g[I,J,K-1])
@nb.njit(cache=True)
def groups(x,L,b):                                                  # friends of friends
    n=x.shape[0];M=int(L/b);head=-np.ones(M*M*M,np.int64);nxt=-np.ones(n,np.int64);par=np.arange(n);c=M/L;cell=np.empty((n,3),np.int64)
    def find(i):
        while par[i]!=i:par[i]=par[par[i]];i=par[i]
        return i
    for i in range(n):
        for a in range(3):cell[i,a]=int(x[i,a]*c)%M
        q=(cell[i,0]*M+cell[i,1])*M+cell[i,2];nxt[i]=head[q];head[q]=i
    for i in range(n):
        for a in range(-1,2):
            for d in range(-1,2):
                for e in range(-1,2):
                    j=head[((cell[i,0]+a)%M*M+(cell[i,1]+d)%M)*M+(cell[i,2]+e)%M]
                    while j>=0:
                        if j<i:
                            s=0.
                            for t in range(3):
                                z=abs(x[i,t]-x[j,t]);z=min(z,L-z);s+=z*z
                            if s<b*b:
                                u=find(i);v=find(j)
                                if u!=v:par[max(u,v)]=min(u,v)
                        j=nxt[j]
    for i in range(n):par[i]=find(i)
    return par
def run(D,f,n,seed,zs,L=60.,mesh=3,yi=.05,steps=170,TH=4):
    N=n*mesh;r=np.random.default_rng(seed);k=2*np.pi*np.fft.fftfreq(n,L/n);kz=k[:n//2+1].copy();K2=k[:,None,None]**2+k[None,:,None]**2+kz[None,None,:]**2;K2[0,0,0]=1;K=np.sqrt(K2);P=uneven(D);amp=np.sqrt(np.exp(np.interp(np.log(K/2/np.pi),np.log(D['K']),np.log(P)))*2*np.pi**2/K**3*(n/L)**3);g=F.rfftn(r.normal(size=(n,)*3))*amp;g[0,0,0]=0
    d0=growth(f,[yi,yi*1.001]);vel=(d0[1]-d0[0])/(yi*.001);q=np.stack(np.meshgrid(*[(np.arange(n)+.5)*L/n]*3,indexing='ij'),-1).reshape(-1,3);S=np.stack([F.irfftn(1j*w*g/K2,s=(n,)*3).ravel() for w in(k[:,None,None],k[None,:,None],kz[None,None,:])],-1);x=((q+d0[0]*S)%L).astype(np.float64);p=vel*S*yi*np.sqrt(1+yi)
    kk=2*np.pi*np.fft.fftfreq(N,L/N);kr=(kk[:,None,None]**2+kk[None,:,None]**2+kk[None,None,:N//2+1]**2).astype(np.float32);kr[0,0,0]=1;G=np.empty((N,)*3,np.float32);yz=[1/(1+z)/aeq for z in zs];ed=np.unique(np.concatenate([np.geomspace(yi,max(yz),steps),yz]));out=[];A=lambda y:2*np.sqrt(1+y);B=lambda y:np.log((np.sqrt(1+y)-1)/(np.sqrt(1+y)+1))
    for y,y2 in zip(ed[:-1],ed[1:]):
        ym=np.sqrt(y*y2);x+=p*(B(ym)-B(y));x%=L;put(x,L,N,G);G*=N**3/n**3;ph=F.irfftn(F.rfftn(G,workers=TH)/kr*np.float32(-1.5*f),s=(N,)*3,workers=TH);pull(x,p,L,N,ph,A(y2)-A(y));x+=p*(B(y2)-B(ym));x%=L
        for z,yy in zip(zs,yz):
            if abs(y2/yy-1)<1e-9:
                par=groups(x,L,.2*L/n);c=np.bincount(par);c=c[c>=40]*(L/n)**3;out.append((z,np.sort(c)));
    return out
if __name__=='__main__':
    n=int(sys.argv[1]) if len(sys.argv)>1 else 96;seed=int(sys.argv[2]) if len(sys.argv)>2 else 1;D=dark(90.,1.3);m=D['m'];ku,M1=units(m);lam=2*np.pi/D['ks'];M0=rho0*Om['d']*lam**3/Ms;MJ=4*np.pi/3*rho0*Om['d']*(np.pi/(3*fd)**.25/ku)**3/Ms;P=uneven(D);i=np.argmax(P);print('weight %.2e eV ; dark matter in a cube of one wave %.2e suns ; unevenness: largest %.3f at %.1f k*, long waves %.3f (k/k*)^3'%(m,M0,P[i],D['K'][i],np.mean((P/D['K']**3)[4:14])))
    zs=(30.,15.,10.);ys=[1/(1+z)/aeq for z in zs];g1,g2=growth(1.,ys),growth(fd,ys);print('light and matter weigh the same at 1+z = %.0f ; only %.3f of all matter falls. Growth of long waves up to 1+z = 31, 16, 11: all matter falls %s, only the dark %s'%(1/aeq,fd,np.round(g1),np.round(g2)));R={}
    # on paper: share of mass in clumps above M (Press and Schechter), most common clump
    for nm,g in(('all matter falls',g1),('only the dark falls',g2)):
        mm=np.geomspace(1e-1,1e6,700);rr=(3*mm/4/np.pi)**(1/3);W=lambda u:3*(np.sin(u)-u*np.cos(u))/u**3;lk=np.log(D['K']);sg=np.array([np.sqrt(np.trapezoid(P*W(2*np.pi*D['K']*q)**2,lk)) for q in rr]);pk=[]
        for a in g:nu=1.686/a/sg;h=np.sqrt(2/np.pi)*nu*np.exp(-nu*nu/2)*np.abs(np.gradient(np.log(nu),np.log(mm)));pk.append(mm[np.argmax(h)]*M0)
        R['paper '+nm]=pk;print('   on paper, %-20s: most mass in clumps of %s suns at z = 30, 15, 10'%(nm,' '.join('%.1e'%q for q in pk)))
    t=time.time()
    for nm,f in(('all matter falls',1.),('only the dark falls',fd)):
        o=run(D,f,n,seed,zs)
        for z,c in o:
            tot=60.**3;md=np.interp(.5,np.cumsum(c)/c.sum(),c);h,e=np.histogram(np.log10(c*M0),bins=np.arange(-9,-4,.25),weights=c/tot);j=np.argmax(h);R['%s z%.0f'%(nm,z)]=dict(half=md*M0,peak=10**(e[j]+.125),share=c.sum()/tot,n=len(c));print('   bodies, %-20s z = %2.0f: %5d clumps with %.0f in 100 of the dark matter ; half of it in clumps heavier than %.1e suns = %.2f Earths ; most common (by mass) about %.1e   (%.0f s)'%(nm,z,len(c),100*c.sum()/tot,md*M0,md*M0/3.003e-6,10**(e[j]+.125),time.time()-t),flush=True)
    json.dump(R,open('clumps_halos_%d_%d.json'%(n,seed),'w'),indent=1,default=float)
