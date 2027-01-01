"""Does the Higgs relation survive the burst? The same question as SHAKE.md by another method: no grid, no chance. Each wave runs in the mean of all others (Hartree).
ZERO_AND_ONE=<builder's folder> python stays.py"""
import os,sys,io,contextlib,numpy as np;sys.path.insert(0,os.environ['ZERO_AND_ONE'])
with contextlib.redirect_stdout(io.StringIO()):from burst_hill import run
k6=np.sqrt(2/3);Mp=2.435e18;m=3.3e13
def lam(mt,al):
    with contextlib.redirect_stdout(io.StringIO()):mu,q=run(mt-.57,al)
    u=np.log(mu/m);w=(mu>1e10)&(mu<1e17);return np.polyfit(u[w],q[4][w],2)
def go(k,mt=172.52,al=.118,e=90.,parts=4,tend=60.,kmax=8.,nk=160,L=lam(172.52,.118),dt=.01):
    A=1/(2*(1+e*e)*k6**2);x0=np.arcsinh(e)/k6;b=lambda x:np.sinh(k6*(x+x0));Y=lambda x:np.cosh(k6*(x+x0))/np.cosh(k6*x0);U=lambda x:A*(b(x)-e)**2;Ux=lambda x:2*A*(b(x)-e)*k6*np.cosh(k6*(x+x0));sm=6*k*e/(1+e*e)
    x,v=-4.2,0.
    while v*v<U(x):H=np.sqrt((v*v/2+U(x))/3);v+=1e-3*(-3*H*v-Ux(x));x+=1e-3*v                                     # the swing alone until the growth stops speeding up
    q=np.linspace(kmax/nk/2,kmax-kmax/nk/2,nk);w=q*q*(kmax/nk)/(2*np.pi**2);y=Y(x);om=np.sqrt(q*q+.5*sm*(e-b(x)));h=1/np.sqrt(2*om)+0j;p=-1j*om*h                       # h = sqrt(y) f, vacuum at the start; a = 1
    f=h/np.sqrt(y);pf=p*np.sqrt(y);a=1.;t=0.;vac=None;out=[]
    while t<tend:
        y=Y(x);f2=parts*np.sum(w*np.abs(f)**2);h2=y*f2;l=.5*np.log(h2+1e-6);la=L[2]+l*(L[1]+l*L[0]);mass=.5*sm*(e-b(x))+la*(parts+2)/parts*h2                                    # mean of lam h^2 h_i over all waves
        pf-=dt*(a*y*q*q+a**3*y*mass)*f;H=np.sqrt((v*v/2+U(x))/3);v+=dt*(-3*H*v-Ux(x));a*=np.exp(.5*dt*H);x+=dt*v;f+=dt*pf/(a**3*Y(x));a*=np.exp(.5*dt*H);t+=dt
        if not h2<1e6:return 'falls %.1f'%t
    return 'stays (strength now %.1e m)'%np.sqrt(h2)
if __name__=='__main__':
    for k in(1.13,1.3,1.5,1.6,1.7,1.8,2.,2.5):print('k %.2f: %s'%(k,go(k)),flush=True)
    c=lam(172.76,.1179);print('one part, large mixed piece, as in the study (they: 1.5 stays, 1.8 falls near 20):',[ (k,go(k,e=1e4,parts=1,L=c,tend=30.,kmax=16.,nk=320)) for k in(1.5,1.8)])
    for mt in(171.86,173.18):c=lam(mt,.118);print('top quark %.2f:'%mt,[(k,go(k,L=c)) for k in(1.15,1.5,1.8)],flush=True)
