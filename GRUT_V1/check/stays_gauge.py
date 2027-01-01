"""Does the edge of k move if the carriers of the weak force take part? Each wave in the mean of all others, no grid.   ZERO_AND_ONE=<folder zero_and_one_20261230> python stays_gauge.py
Added to research/direction_20270101/stays.py: four parts of W and two of Z (both turnings), which get weight from the Higgs relation and push back on it. What they do in empty space is already in the running strength of the hill, and is taken off."""
import os,sys,numpy as np
for v_ in('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS'):os.environ.setdefault(v_,'1')
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../research/direction_20270101'));from stays import lam,k6
gW,gZ=.28/4,.45/4                                                              # g^2/4 and (g^2+g'^2)/4 at 1e14 GeV
def go(k,on=1,L=lam(172.52,.118),e=90.,parts=4,tend=60.,kmax=8.,nk=160,dt=.01):
    A=1/(2*(1+e*e)*k6**2);x0=np.arcsinh(e)/k6;b=lambda x:np.sinh(k6*(x+x0));Y=lambda x:np.cosh(k6*(x+x0))/np.cosh(k6*x0);U=lambda x:A*(b(x)-e)**2;Ux=lambda x:2*A*(b(x)-e)*k6*np.cosh(k6*(x+x0));sm=6*k*e/(1+e*e);x,v=-4.2,0.
    while v*v<U(x):H=np.sqrt((v*v/2+U(x))/3);v+=1e-3*(-3*H*v-Ux(x));x+=1e-3*v
    q=np.linspace(kmax/nk/2,kmax-kmax/nk/2,nk);w=q*q*(kmax/nk)/(2*np.pi**2);y=Y(x);om=np.sqrt(q*q+.5*sm*(e-b(x)));f=1/np.sqrt(2*om*y)+0j;pf=-1j*om*f*y;a=1.;t=0.;h2=y*parts*np.sum(w*abs(f)**2)
    B=[];M=[(gW,4),(gZ,2)]
    for g,_ in M:o=np.sqrt(q*q+g*h2);z=1/np.sqrt(2*o)+0j;B.append([z,-1j*o*z])   # carriers in conformal measure: A, dA/d(conformal time)
    while t<tend:
        y=Y(x);h2=y*parts*np.sum(w*abs(f)**2);l=.5*np.log(h2+1e-6);la=L[2]+l*(L[1]+l*L[0]);push=0.
        for (g,n),(z,_) in zip(M,B):push+=on*g*n*np.sum(w*(abs(z)**2-1/(2*np.sqrt(q*q+a*a*g*h2))))/a**2
        mass=.5*sm*(e-b(x))+la*(parts+2)/parts*h2+push;pf-=dt*(a*y*q*q+a**3*y*mass)*f
        for (g,n),c in zip(M,B):c[1]-=dt/a*(q*q+a*a*g*h2)*c[0];c[0]+=dt/a*c[1]
        H=np.sqrt((v*v/2+U(x))/3);v+=dt*(-3*H*v-Ux(x));a*=np.exp(.5*dt*H);x+=dt*v;f+=dt*pf/(a**3*Y(x));a*=np.exp(.5*dt*H);t+=dt
        if not h2<1e6:return 'falls %.0f'%t
    return 'stays (%.2f, push %.1e)'%(np.sqrt(h2),push)
if __name__=='__main__':
    print('   k    without carriers             with W and Z')
    for k in(1.3,1.5,1.55,1.6,1.65,1.7,1.8,2.,2.3):print('%5.2f  %-28s %s'%(k,go(k,0),go(k)),flush=True)
    print('carriers three times as strongly tied (to see which way they push):',[(k,go(k,3)) for k in(1.5,1.6,1.8)])
