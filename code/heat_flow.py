"""Question 2 of v1.1/HEAT.md: the energy without a break, from the end of the burst to an even warmth.   python heat_flow.py
First the swing alone, as on the grid. From beat 60 on its average, which thins out like matter and decays: into Higgs pairs (strength (1-6k)^2) and into dark waves (strength 1). Light and matter grow warm from the pairs. The dark waves only thin out.
Known effects taken along: pairs are made more easily where there are some already (1 + 2n at half the weight of the swing) ; a warm Higgs weighs something (root of (3 g^2+gy^2)/16 + y^2/4 + lam/2, times T), which narrows the way ; kinds that count: 106.75."""
import io,contextlib,numpy as np
from scipy.integrate import solve_ivp
with contextlib.redirect_stdout(io.StringIO()):
    import shake_numbers as sn
    from shake import start,k6,Mp
g=106.75
def world(e,k,effects=True):
    w=sn.world(e,k);m=w['m'];one=k6**2*m**3/(128*np.pi*Mp**2);GH0=4*one*(6*k-1)**2;GW=4*one*e*e/(1+e*e)
    A,x0,X,V=start(e)                                                     # units: weight of the swing = 1, M = 1
    f=lambda t,y:[y[1],-3*np.sqrt((y[1]**2/2+A*(np.sinh(k6*(y[0]+x0))-e)**2)/3)*y[1]-2*A*(np.sinh(k6*(y[0]+x0))-e)*k6*np.cosh(k6*(y[0]+x0)),np.sqrt((y[1]**2/2+A*(np.sinh(k6*(y[0]+x0))-e)**2)/3)]
    s=solve_ivp(f,(0,70),[X,V,0.],rtol=1e-10,atol=1e-14,dense_output=True);t=np.linspace(57,63,2000);rho=lambda t:s.sol(t)[1]**2/2+A*(np.sinh(k6*(s.sol(t)[0]+x0))-e)**2;r60=np.mean(rho(t)*np.exp(3*(s.sol(t)[2]-s.sol(60.)[2])));N60=s.sol(60.)[2]
    gh,gw=GH0/m,GW/m;mt2=(3*.55**2+.425**2)/16+.45**2/4+.0;Mm=Mp/m                 # all in units of m ; energies in m^2 M^2
    T=lambda rR:(max(rR,1e-300)*30/np.pi**2/g)**.25*np.sqrt(1/Mm)*Mm             # T/m from energy in m^2 M^2
    def rate(rR):
        if not effects:return gh
        x=T(rR);n=1/np.expm1(min(.5/max(x,1e-9),700.));q=1-4*mt2*x*x;return gh*(1+2*n)*np.sqrt(max(q,0.))
    def F(N,y):
        p,rR,rW=np.exp(-3*(N-N60))*np.exp(y[0]),np.exp(-4*(N-N60))*y[1],np.exp(-4*(N-N60))*y[2];H=np.sqrt((p+rR+rW)/3);R=rate(rR);return [-(R+gw)/H,R*p/H*np.exp(4*(N-N60)),gw*p/H*np.exp(4*(N-N60)),]
    Nend=N60+30;so=solve_ivp(F,(N60,Nend),[np.log(r60),0.,0.],method='LSODA',rtol=1e-10,atol=[1e-10,1e-14,1e-14],dense_output=True);N=np.linspace(N60,Nend,60001);y=so.sol(N);p=np.exp(y[0]-3*(N-N60));rR=y[1]*np.exp(-4*(N-N60));rW=y[2]*np.exp(-4*(N-N60));TT=np.array([T(q) for q in rR])*m
    i=np.argmin(abs(np.log(np.maximum(p,1e-300)/np.maximum(rR+rW,1e-300)))[10:])+10;dN=sn.F*rW[-1]/rR[-1];H=np.sqrt((p+rR+rW)/3);first=abs(np.gradient(np.log(p+rR+rW),N)+3*(p+4/3*(rR+rW))/(p+rR+rW))[50:-50].max()
    # how far the room grows from the end of the burst until a given warmth: ln(size x warmth), here and by the formula of the book. What is missing there is added to the steps of the burst that we see
    X=np.log(np.exp(N[-1])*TT[-1]);Tf=w['heat'];q=k6;bq=np.sinh(q*w['q']);H2=(w['H']/Mp)**2;lU=lambda z:2*q*np.cosh(q*z)/(np.sinh(q*z)-e);from scipy.optimize import brentq;qe=brentq(lambda z:lU(z)**2/2-1,np.arcsinh(e)/q-8,np.arcsinh(e)/q-1e-3);re=4/3*3*H2*((np.sinh(q*qe)-e)/(bq-e))**2;rr=np.pi**2/30*g*(Tf/Mp)**4;Xb=np.log(re/rr)/3+np.log(Tf);steps=Xb-X
    return dict(k=k,Tbook=Tf,Tmatch=(np.pi**2*g/90)**-.25*np.sqrt((GH0+GW)*Mp)*(GH0/(GH0+GW))**.25,Teq=TT[i],Tmax=TT.max(),dN=dN,dNbook=sn.F/(6*k-1)**2*e*e/(1+e*e),Neq=N[i],first=first,steps=steps,w=w)
if __name__=='__main__':
    print('   k     heat in the book   here, when the swing and the warmth are equal   highest warmth | surplus of neutrinos: book, here without effects, here with them | energy law kept to')
    for k in(1.13,1.3,1.5,1.55,1.6,1.8):
        a=world(90.,k,False);b=world(90.,k,True);print('   %.2f  %.2e GeV      %.2e GeV   %.1e GeV | %.5f  %.5f  %.5f | %.0e   -> kinds of neutrinos %.4f, book %.4f'%(k,b['Tbook'],b['Teq'],b['Tmax'],b['dNbook'],a['dN'],b['dN'],b['first'],3.044+b['dN'],3.044+b['dNbook']))
    print('\nwhat the unbroken history does to the slant: steps of the burst that we see, more than by the formula')
    for e in(77.,90.,113.,3000.):
        b=world(e,1.3);w=b['w'];hi=sn.burst(e,w['heat']*1.3);lo=sn.burst(e,w['heat']/1.3);d=(hi['ns']-lo['ns'])/(hi['N']-lo['N']);print('   e %5.0f: %+.2f steps, slant %.4f -> %.4f'%(e,b['steps'],w['ns'],w['ns']+d*b['steps']))
