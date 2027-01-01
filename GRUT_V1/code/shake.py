"""Does the Higgs relation survive the shaking after the burst?   python shake.py N k [mt alpha_s seed L tend mixed parts waves]     (needs gcc)"""
import sys,os,subprocess,io,contextlib,json
import numpy as np
from scipy.integrate import solve_ivp
with contextlib.redirect_stdout(io.StringIO()):from burst_hill import run
Mp=2.435e18;k6=np.sqrt(2/3);HERE=os.path.dirname(os.path.abspath(__file__));EXE=os.path.join(os.environ.get('TMPDIR','/tmp'),'shake_grid_%d'%os.getuid())
def build():
    if not os.path.exists(EXE) or os.path.getmtime(EXE)<os.path.getmtime(HERE+'/shake_grid.c'):subprocess.run(['gcc','-O3','-march=native','-ffast-math','-o',EXE,HERE+'/shake_grid.c','-lm'],check=True)
def start(e):                                                       # the swing alone until the growth stops speeding up; units 1/m, Planck mass
    A=1/(2*(1+e*e)*k6**2);x0=np.arcsinh(e)/k6;U=lambda x:A*(np.sinh(k6*(x+x0))-e)**2;Ux=lambda x:2*A*(np.sinh(k6*(x+x0))-e)*k6*np.cosh(k6*(x+x0))
    def f(t,y):H=np.sqrt((y[1]**2/2+U(y[0]))/3);return [y[1],-3*H*y[1]-Ux(y[0])]
    ev=lambda t,y:y[1]**2-U(y[0]);ev.terminal=True;s=solve_ivp(f,(0,400),[-4.2,0.],events=ev,rtol=1e-10,atol=1e-12);return A,x0,s.y[0,-1],s.y[1,-1]
def go(N,k,mt=172.52,al=.1180,seed=1,L=20.,tend=25.,e=90.,parts=4,kcut=8.,m=3.3e13,dt=None,free=False):
    build();A,x0,X0,V0=start(e);sm=6*k*e/(1+e*e)*1.;mu,q=run(mt-.57,al);u=np.log(mu/m);w=(mu>1e10)&(mu<1e17);c=np.polyfit(u[w],q[4][w],2)                    # lam(h) = c0 + c1 ln h + c2 ln^2 h, h in m
    if free:c=0*c                                                   # no meeting of the Higgs relation with itself: for the check against single waves
    rg=np.random.default_rng(seed);kk=2*np.pi*np.fft.fftfreq(N,L/N);K=np.sqrt(kk[:,None,None]**2+kk[None,:,None]**2+(2*np.pi*np.fft.rfftfreq(N,L/N))[None,None,:]**2)
    y=np.cosh(k6*(X0+x0))/np.cosh(k6*x0);b=np.sinh(k6*(X0+x0));mh2=.5*sm*(e-b);dat=[np.array([A,e,sm,(m/Mp)**2,x0,c[2],c[1],c[0],X0,V0],dtype=np.float64).tobytes()]
    for i in range(5):                                              # lowest state for waves up to kcut: canonical u = sqrt(y) f, or y s
        om=np.sqrt(K**2+(mh2 if i<4 else 0)+1e-12);cut=(K>0)&(K<kcut);amp=np.where(cut,1/np.sqrt(2*om),0)*np.sqrt(N**6/L**3)
        z=lambda:np.fft.rfftn(rg.normal(size=(N,)*3))/N**1.5;f=np.fft.irfftn(amp*z(),s=(N,)*3,axes=(0,1,2));p=np.fft.irfftn(amp*om*z(),s=(N,)*3,axes=(0,1,2));Y=np.sqrt(y) if i<4 else y;f,p=(0*f,0*p) if parts<=i<4 else (f,p);dat+=[(f/Y).astype(np.float32).tobytes(),(p*Y).astype(np.float32).tobytes()]
    dt=dt or .1*L/N*1.;r=subprocess.run([EXE,str(N),str(L),str(tend),str(dt),str(seed)],input=b''.join(dat),capture_output=True).stdout.decode().split('\n');rows=np.array([[float(x) for x in l.split()] for l in r if l and l[0].isdigit()]);end=[l for l in r if l and l[0] in'FS'][-1:];return rows,(end or ['?'])[0]
if __name__=='__main__':
    a=sys.argv;N,k=int(a[1]),float(a[2]);x=[float(q) for q in a[3:]];kw=dict(zip(('mt','al','seed','L','tend','e','parts','kcut'),x));kw['seed']=int(kw.get('seed',1));rows,end=go(N,k,**kw)
    if '-v' in os.environ.get('SHOW',''):
        for l in rows[::2]:print('  t %4.0f  a %6.2f  swing %+.4f  Higgs %.2e  dark %.2e  h_rms %.3f  h_max %.2f  uneven %.1e'%(l[0],l[1],l[2],l[4],l[5],l[6],l[7],l[8]))
    print('N %d k %.2f mt %.2f al %.4f seed %d L %.0f mixed %.0f parts %.0f waves to %.0f: %s | share in Higgs %.1e, in dark wave %.1e, room x%.1f'%(N,k,kw.get('mt',172.52),kw.get('al',.118),kw['seed'],kw.get('L',20),kw.get('e',90),kw.get('parts',4),kw.get('kcut',8),end,rows[-1,4],rows[-1,5],rows[-1,1]))
