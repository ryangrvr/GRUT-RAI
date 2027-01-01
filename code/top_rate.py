"""How fast does the Higgs relation lose energy into top quarks, and is 0.05 per beat really more than that? The known rate 3 y^2/16 pi x its own beat, along the swing, and only while a pair of top quarks weighs less than the beat.   python top_rate.py"""
import io,contextlib,numpy as np
from scipy.integrate import solve_ivp
with contextlib.redirect_stdout(io.StringIO()):from shake import start,k6
e=90.;y=.458;A,x0,X,V=start(e)
U=lambda x:A*(np.sinh(k6*(x+x0))-e)**2
s=solve_ivp(lambda t,q:[q[1],-3*np.sqrt((q[1]**2/2+U(q[0]))/3)*q[1]-2*A*(np.sinh(k6*(q[0]+x0))-e)*k6*np.cosh(k6*(q[0]+x0)),np.sqrt((q[1]**2/2+U(q[0]))/3)],(0,60),[X,V,0],rtol=1e-9,atol=1e-12,dense_output=True);t=np.linspace(0,60,60001);x=s.sol(t)[0]
for k in(1.4,1.55,1.7):
    m2=.5*6*k*e/(1+e*e)*(e-np.sinh(k6*(x+x0)));
    for h in(.3,.6):
        w=np.sqrt(abs(m2)+3*.01*h*h);open_=(y*h/np.sqrt(2)*2<w);G=3*y*y/16/np.pi*w*open_;print('k %.2f, relation %.1f: mean rate per beat, beats 0-5 %.3f, 5-15 %.3f, 15-30 %.3f, 30-60 %.3f ; largest %.3f'%(k,h,*[G[(t>=a)&(t<b)].mean() for a,b in((0,5),(5,15),(15,30),(30,60))],G.max()))
