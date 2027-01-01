"""5. How uneven is the dark matter along the line of sight to a star that a cluster of galaxies magnifies, at 10 to 10,000 times the distance to the sun? After arXiv 1908.01773.   python clumps_flicker.py"""
import numpy as np,json
from clumps_weight import dark,Om,Ms
from clumps_fall import units,aeq,rho0,fd
from clumps_halos import uneven,growth
pc=3.0857e16;AU=1.495979e11;G=6.6743e-11;c=2.99792458e8;yr=3.156e7
D=dark(90.,1.3);P=uneven(D);lam=2*np.pi/D['ks'];r0=rho0*Om['d']/Ms*pc**3;L=lam/pc;M1=r0*L**3                                  # suns per cubic parsec, parsec, suns
tail=np.mean((P/D['K']**3)[4:14]);M0=4*np.pi/3*(np.pi)**3*rho0*(Om['d']+Om['b'])/Ms/((24*np.pi**2/5)/(2*np.pi**2*tail)*D['ks']**3);print('first scale as in their eq. 1 and 2: M0 = %.1e suns. Their main case: 1e-10 / h = 1.5e-10 suns'%M0)
Sc=c**2/(4*np.pi*G*1e9*pc)/Ms*pc**2;print('surface density that matters at 1 Gpc: %.0f suns per square parsec'%Sc);kap=.8
mm=np.geomspace(1e-2,1e6,300)*M1;rr=(3*mm/4/np.pi/r0)**(1/3)/L;W=lambda u:3*(np.sin(u)-u*np.cos(u))/u**3;sg=np.array([np.sqrt(np.trapezoid(P*W(2*np.pi*D['K']*q)**2,np.log(D['K']))) for q in rr])
ys=np.geomspace(.3,2e3,900)
def curve(f,zf,cut=True,nu0=.84):                                     # clumps of mass M, common at redshift zf; each became firm when its mass stood nu0 times above the usual (half of them earlier)
    g=growth(f,ys);gf=np.interp(1/(1+zf)/aeq,ys,g);nu=1.686/gf/sg;df=np.sqrt(2/np.pi)*nu*np.exp(-nu*nu/2)*np.abs(np.gradient(np.log(nu),np.log(mm)))
    yc=np.interp(1.686/(nu0*1.0*sg)/1.,g,ys);yc=np.minimum(yc,1/(1+zf)/aeq);zc=1/(yc*aeq);rs_=200/3*64/(np.log(5)-.8)*r0*zc**3;r2=(3*mm/(4*np.pi*200*r0*zc**3))**(1/3);rs=r2/4
    # torn apart by the stars between the galaxies (3e-5 suns per cubic parsec, 5e9 years): share that is left
    P_=5.13*3e-5*5e9*yr*np.sqrt(3*G*Ms/pc**3/(4*np.pi*200*r0*zc**3));left=np.exp(-P_) if cut else 1.
    q=np.geomspace(2*np.pi/(3e5*AU/pc),2*np.pi/(3*AU/pc),60);x=np.geomspace(1e-4,4,500);pr=1/(x*(1+x)**2)*x**2;nr=np.trapezoid(pr,x);u=np.array([[np.trapezoid(pr*np.sinc(a*b*x/np.pi),x)/nr for a in q] for b in rs]);I=np.trapezoid((df*left*mm)[:,None]*u**2,np.log(mm),axis=0);return 2*np.pi/q*pc/AU,np.sqrt(q*q/2/np.pi*kap/Sc*I),np.average(left if cut else np.ones_like(mm),weights=df),np.average(zc,weights=df)
out={}
for nm,f,cut in(('all matter falls, nothing torn apart (as they have it)',1.,False),('only the dark falls, stars tear apart',fd,True)):
    for zf in(0.,1.,2.):
        r,d,l,z=curve(f,zf,cut);v=[np.interp(-a,-r,d) for a in(10,100,1000,1e4)];w=(r>=10)&(r<=1e4);out['%s z%.0f'%(nm,zf)]=dict(at=v,largest=d[w].max(),smallest=d[w].min());print('%-56s z_f = %.0f: unevenness at 10, 100, 1000, 10000 AU: %s ; largest %.1e ; left whole %.2f ; became firm at about z = %.0f'%(nm,zf,' '.join('%.1e'%a for a in v),d[w].max(),l,z))
json.dump(out,open('clumps_flicker.json','w'),indent=1,default=float)
