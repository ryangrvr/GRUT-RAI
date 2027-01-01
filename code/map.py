"""Where each part comes from, and when it comes into play.   python map.py"""
import json
import numpy as np
from scipy.integrate import quad,cumulative_trapezoid
from scipy.optimize import brentq
MP=1.2209e19;hb=6.582e-25;yr=3.15576e7;T0=2.7255*8.617333e-14;v=246.22;GF=1.16638e-5;mZ=91.19;import sys;NEW=len(sys.argv)>1;V1='v1' in sys.argv;q=json.load(open('sky_3.106.json' if V1 else 'sky_burst.json' if NEW else 'sky_3.185.json'))['oldest light and galaxies']['q'];ob,oc,H0=q[:3];h=H0/100;N=3.106 if V1 else 3.044 if NEW else 3.185  # 'python map.py burst': with the beginning of BURST.md ; 'python map.py v1': GRUT 1, the dark waves as the extra light instead of the halves without force
kinds=[('top',172.6,12),('Higgs',125.2,1),('Z',91.2,3),('W',80.4,6),('bottom',4.18,12),('tau',1.777,4),('charm',1.27,12),('strange',.0935,12),('muon',.10566,4),('down',.0047,12),('up',.0022,12),('electron',.000511,4)];bos={'Higgs','Z','W'}
def th(m,T,b,k):                                                 # density (k=0) or pressure (k=1) of one state in units of T^4
    x=m/T
    if x>40:return 0.
    s=1 if not b else -1;f=(lambda y:y*y*np.sqrt(y*y+x*x)/(np.exp(np.sqrt(y*y+x*x))+s)) if k==0 else (lambda y:y**4/3/np.sqrt(y*y+x*x)/(np.exp(np.sqrt(y*y+x*x))+s));return quad(f,1e-6,60,limit=100)[0]/2/np.pi**2
Tq=.1565;quarks={'top','bottom','charm','strange','down','up'}
def gg(T):                                                       # weights of the plasma for density and for entropy
    r=p=0.;l=np.pi**2/90;free=1/(1+np.exp(-(T-Tq)/.012))
    for n,m,g in kinds:
        w=free if n in quarks else 1.
        if T>200:m=0.
        r+=w*g*th(m,T,n in bos,0);p+=w*g*th(m,T,n in bos,1)
    r+=2*3*l+16*free*3*l;p+=2*l+16*free*l;return r,p,T
Ts=np.concatenate([np.geomspace(MP,3e2,60),np.geomspace(2.9e2,5e-3,260),np.geomspace(4.9e-3,2e-5,120)]);R=np.array([gg(T)[:2] for T in Ts]);nu=6*7/8*np.pi**2/30;Td=2e-3
s4=(R[:,0]+R[:,1])*Ts**3;n_=np.diff(np.log(s4))/np.diff(np.log(Ts));p4=np.empty(len(Ts));p4[-1]=R[-1,1]*Ts[-1]**4  # the push has to follow from the order, dp = s dT, or energy would come from nothing where things change over
for k in range(len(Ts)-2,-1,-1):p4[k]=p4[k+1]+(s4[k]*Ts[k]-s4[k+1]*Ts[k+1])/(n_[k]+1)
R=np.array([(s4*Ts-p4)/Ts**4,p4/Ts**4]).T
ent=R[:,0]+R[:,1];s_tot=(ent+np.where(Ts>Td,4/3*nu,0))*Ts**3;iD=np.argmin(abs(Ts-Td));a=np.empty(len(Ts))
up=Ts>=Ts[iD];a[up]=(s_tot[up]**(-1/3));sD=(ent[iD]*Ts[iD]**3);a[~up]=a[iD]*(sD/(ent[~up]*Ts[~up]**3))**(1/3);Tn=np.where(up,Ts,Ts[iD]*a[iD]/a)
gR=106.75;fR=.062/.141 if V1 else 1.;TR=Ts*np.where(True,1,1);TR=Ts[0]*a[0]/a;rho=R[:,0]*Ts**4+nu*Tn**4+fR*nu*TR**4                       # nu_R: there from the start, on their own
aT0=a[-1]*Ts[-1]/T0;a=a/aT0;late=np.geomspace(a[-1]*1.0001,1,3000);h2=8.0992e-47                              # GeV^4 per h^2
Og=2.473e-5;Orad=Og*(1+N*7/8*(4/11)**(4/3));Om=ob+oc+.06/93.14;OL=h*h-Om-Orad
al=np.concatenate([a,late]);Tl=np.concatenate([Ts,T0/late]);rl=np.concatenate([rho+ (ob+oc)*h2/a**3+OL*h2,(Orad/late**4+Om/late**3+OL)*h2]);H=np.sqrt(8*np.pi/3*rl)/MP;t=cumulative_trapezoid(1/H,np.log(al),initial=0)*hb+hb/2/H[0];looks=3*np.log2(al/al[0]);room=3/np.log(2)*H
L=lambda T,y:float(np.exp(np.interp(-np.log(T),-np.log(Tl),np.log(y))));tt=lambda T:L(T,t);lk=lambda T:float(np.interp(-np.log(T),-np.log(Tl),looks));rm=lambda T:L(T,room);ev=[]
def say(s):return '%.1e s'%s if s<100 else ('%.0f s'%s if s<4e3 else ('%.3g years'%(s/yr)))
def add(n,T,why,kn=None,tol=None):x=tt(T);ok='' if kn is None else ('fits' if 1/tol<=x/kn<=tol else 'DOES NOT FIT');ev.append(dict(name=n,T=T,t=x,looks=lk(T),known=kn,ok=ok));print('   %-46s T=%.1e GeV  t=%-12s look %3.0f  %s %s'%(n,T,say(x),lk(T),ok,why))
print('finest warmth: t=%.1e s; age today %.2f thousand million years, %.0f looks'%(t[0],t[-1]/yr/1e9,looks[-1]))
b=np.array([41/10,-19/6,-7]);inv=np.array([.6*(1-.2312)*127.95,.2312*127.95,1/.118]);alp=lambda i,T:1/(inv[i]-b[i]/2/np.pi*np.log(T/mZ))
def rate(i,T):                                                   # number of partners that feel it x cross-section
    n=[.0913*90,.0913*48,.0913*72+.1218*16][i]*T**3;c=[.12,3/16.,2/9.][i];return n*4*np.pi*alp(i,T)**2*c/(20*T*T)*np.log(1/alp(i,T))
Tin=[brentq(lambda x:np.log(rate(i,np.exp(x))/rm(np.exp(x))),np.log(1e9),np.log(1e18)) for i in range(3)]
print('1. at the finest warmth each force acts so often while the room doubles once:',{n:'%.0e'%(rate(i,MP*.9)/rm(MP*.9)) for i,n in((2,'strong'),(1,'weak'),(0,'electric (y)'))},'-> no force is in play')
gr=lambda T:.1218*96*T**3*4*np.pi*(9*T*T/MP**2)**2/(20*T*T);Tg=brentq(lambda x:np.log(gr(np.exp(x))/rm(np.exp(x))),np.log(1e17),np.log(MP));print('   gravity between two single things: goes out of play at about %.1f of the finest warmth, look %.0f; its strength there is %.1f, so this is only a guess'%(np.exp(Tg)/MP,lk(np.exp(Tg)),9*np.exp(2*Tg)/MP**2))
print('2. comes into play:')
for i,n in((2,'strong force'),(1,'weak force'),(0,'electric force (y)')):add(n,np.exp(Tin[i]),'comparing is fast enough')
for n,m in(('top',172.6),('bottom',4.18),('tau',1.777),('charm',1.27),('muon',.10566),('strange',.0935),('down',.0047),('up',.0022),('electron',.000511)):
    y2=2*(m/v)**2;add('told apart by its weight-to-be: '+n,float(np.exp(brentq(lambda x:np.log(.0137*y2*np.exp(x)/rm(np.exp(x))),np.log(1e2),np.log(1e18)))),'its link acts fast enough')
y2=2*(5e-11/v)**2;print('   neutrino halves without force: act at most %.0e times while the room doubles (at 160 GeV) -> never'%(.0137*y2*160/rm(160)))
add('things become heavy',153.4,'overload thin enough',1e-11,3)
def as3(T):
    x=8.4746;mu=mZ
    for m,nf in((4.18,5),(1.27,4),(0,3)):
        lo=max(m,T);x+= (11-2*nf/3)/2/np.pi*np.log(lo/mu);mu=lo
        if T>=m:break
    return x
Tc=brentq(lambda T:as3(T)-1,.12,3.);add('color closes itself off: protons',Tc,'strong force has become as strong as can be',2e-5,10)
Gw=lambda T:1.27*GF**2*T**5;add('weak force goes out of play: neutrinos free',float(np.exp(brentq(lambda x:np.log(Gw(np.exp(x))/rm(np.exp(x))),np.log(1e-4),np.log(.1)))),'too slow again',1.,10)
hs=json.load(open('reality_v1.json' if V1 else 'reality.json'));Th=float(np.exp(np.interp(np.log(hs['helium_s']),np.log(t),np.log(Tl))));add('helium',Th,'nuclei hold',225.,3)
zeq=Om/Orad-1;add('heavy things outweigh light: gravity can gather',T0*(1+zeq),'light thins out faster',51000*yr,3);add('atoms: electric force holds, light free',T0*(1+hs['z']),'cool enough',373000*yr,3)
import camb
p=camb.set_params(ombh2=ob,omch2=oc,H0=H0,tau=q[3],As=np.exp(q[4])*1e-10,ns=q[5],nnu=N,mnu=.06);zs=[0,10,15,20,25,30,35,40];p.set_matter_power(redshifts=zs,kmax=400.);res=camb.get_results(p);kh,z_,pk=res.get_matter_power_spectrum(minkh=1e-4,maxkh=390,npoints=700);Mm=1e6;rc=2.775e11*Om/h/h;Rr=(3*Mm*h/4/np.pi/rc)**(1/3);xx=kh*Rr;W=3*(np.sin(xx)-xx*np.cos(xx))/xx**3;sg=[np.sqrt(np.trapezoid(pk[i]*kh**3/2/np.pi**2*W*W,np.log(kh))) for i in range(len(z_))];z1=float(np.interp(-3.29,-1.686/np.array(sg)[::1],z_) if False else np.interp(1.686/3.29,np.array(sg)[::-1],np.array(z_)[::-1]))
add('gravity holds: first stars (z=%.0f)'%z1,T0*(1+z1),'1 in 1000 has fallen together',1.5e8*yr,3);zac=(2*OL/Om)**(1/3)-1;add("space's own growth takes over",T0*(1+zac),'all else is thin enough',7.7e9*yr,3)
print('3. fit: %d of 8'%sum(e['ok']=='fits' for e in ev))
P_=R[:,1]*Ts**4+nu*Tn**4/3+fR*nu*TR**4/3;w_=P_/rho;dE=np.diff(np.log(rho))+3*np.diff(np.log(a))+1.5*(w_[1:]+w_[:-1])*np.diff(np.log(a));tot=float(dE.sum());part=lambda lo,hi:float(dE[(Ts[1:]<=hi)&(Ts[1:]>lo)].sum())
print('   nothing lost? energy that appears (+) or disappears (-) for no reason, as a share of what is there: %+.3f over the whole hot time'%tot,'| by stretches:',{n:'%+.4f'%part(l,h) for n,l,h in(('above 300 GeV',290,1e20),('heavy',50,290),('to 1 GeV',1,50),('protons',.05,1),('to 1 MeV',1e-3,.05),('below',1e-9,1e-3))})
sh=[];
for nm,T in(('finest warmth',MP),('forces in play',1e13),('heavy',153.),('protons made',.1),('helium',7e-5),('equal',T0*(1+zeq)),('atoms',T0*(1+hs['z'])),('first stars',T0*(1+z1)),('today',T0)):
    aa=float(np.exp(np.interp(-np.log(T),-np.log(Tl),np.log(al))));tot=float(np.exp(np.interp(-np.log(T),-np.log(Tl),np.log(rl))));m_=(ob+oc)*h2/aa**3/tot;l_=OL*h2/tot;nr=(fR*3*7/8*(4/11)**(4/3)*Og*(10.75/106.75)**(4/3) if T<.05 else np.nan)*h2/aa**4/tot;sh.append((nm,1-m_-l_,ob/(ob+oc)*m_,oc/(ob+oc)*m_,l_));print('   %-15s light and what is as fast %.4f | ordinary matter %.4f | dark %.4f | space itself %.4f'%(nm,1-m_-l_,ob/(ob+oc)*m_,oc/(ob+oc)*m_,l_))
fine=[];
for x in np.geomspace(1e-7,1,400):
    to=(Orad/x**4+Om/x**3+OL);fine.append([float(np.interp(np.log(x),np.log(al),t))/yr,(Orad/x**4+.06/93.14/x**3)/to,ob/x**3/to,oc/x**3/to,OL/to])
json.dump(dict(fine=fine,nothing_lost=tot,events=ev,shares=sh,looks=float(looks[-1]),age=float(t[-1]/yr),Tin=[float(np.exp(x)) for x in Tin]),open('map_v1.json' if V1 else 'map_burst.json' if NEW else 'map.json','w'),indent=1)
