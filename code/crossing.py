"""Ways over the gap between 6 questions and the first world that lasts (v1.1/CROSSING.md).   python crossing.py edges e  |  python crossing.py
'edges e' looks for the edges at one value of the mixed piece and writes them to crossing_edges.json ; without a word the ways are scored from that file."""
import sys,os,json,io,contextlib,numpy as np
from scipy.optimize import brentq
with contextlib.redirect_stdout(io.StringIO()):
    import yardstick_burst as y
    import bridge_start as s
k=s.k;ln2=np.log(2);hub=14.4e9;m_,l_=.314,.686;XC=brentq(lambda x:x-(27/4*m_**2*l_)**(1/3),.1,3);XM=.0015     # XC: more curvature than this, and a world falls back before the growth of empty space takes over
def edges(e):
    B=y.burst(e,1e15);H,qs=B['H']/y.M,B['q'];u=3*H*H/(np.sinh(k*qs)-e)**2;h=lambda b:u*(b-e)**2;n=lambda b:s.bits(h(b))
    share=lambda b:2*(np.log(hub)-(s.go(b,e)[0]-B['N'])-np.log(np.sqrt(3/h(b))*H/.05*3.2616e6))                   # log of the curvature share today
    lo,hi=-2.5*e,-e
    for _ in range(42):
        mi=(lo+hi)/2
        if s.go(mi,e)[0]>3:hi=mi
        else:lo=mi
    f=lambda b,x:share(b)-np.log(x);a=[brentq(f,hi*(1-1e-8),-1.2*e,args=(x,),xtol=1e-11,rtol=1e-14) for x in(XC,XM)];z=[brentq(f,0,.2*e,args=(x,),xtol=1e-11,rtol=1e-14) for x in(XC,XM)]
    return dict(e=e,last=n(a[0]),flat=n(a[1]),top=n(z[0]),topflat=n(z[1]),per=(n(a[1])-n(a[0]))/n(a[0]),b=a+z)
if __name__=='__main__':
    if len(sys.argv)>2:
        d=edges(float(sys.argv[2]));print(json.dumps(d));sys.exit()
    D=sorted(json.load(open('crossing_edges.json')),key=lambda d:d['e']);E=np.array([d['e'] for d in D]);ip=lambda key:(lambda e:np.exp(np.interp(e,E,np.log([d[key] for d in D]))))
    from scipy.interpolate import CubicSpline
    ip=lambda key:(lambda e,c=CubicSpline(E,np.log([d[key] for d in D])):np.exp(c(e)));last,flat,top,topflat,per=[ip(q) for q in('last','flat','top','topflat','per')]
    for d in D:print('e %5.0f: lasts from %.3e questions ; curvature can no longer be seen from %.1e more on ; lasts up to %.3e, and there it is flat enough up to %.1e less'%(d['e'],d['last'],d['flat']-d['last'],d['top'],d['top']-d['topflat']))
    print('\n1. the second reviewer: pages that are written in a burst of 62 steps');sV=2*np.pi**2/45*4*np.pi/3/(2*np.pi)**3
    for nm,g in(('the twelve carriers alone',24),('everything light',106.75)):print('   %-26s %.2f questions in one horizon, renewed 3 times at each step: %4.0f in all'%(nm,g*sV/ln2,3*62*g*sV/ln2))
    print('   but the world has to last as well, and for that it needs %.1e to %.1e. So the least number is above 1e10: by the gate the silence stands'%(last(75.),last(140.)))
    print('\n2. let the count of questions choose, among the worlds that never fall back');e=100.
    print('   each question more halves the chance : the most likely one has %.3e questions, curvature share today %.2f. One that is flat enough is less likely by 2^-%.0e'%(last(e),XC,flat(e)-last(e)))
    print('   each question more doubles the chance: the most likely one has %.3e questions, curvature share today %.2f. One that is flat enough is less likely by 2^-%.0e'%(top(e),XC,top(e)-topflat(e)))
    print('   without asking that it lasts, the second rule takes the world at rest, %.0e questions: empty from the start, no burst, no matter'%(384*np.pi**2*8.5e118/ln2))
    print('\n3. let it grow by a rule, and take the first world that lasts');es=np.linspace(75,140,400)
    def first(rule,n):
        if rule=='a':return np.ceil(n)
        if rule=='b':m=np.ceil((-1+np.sqrt(1+4*n))/2);return m*(m+1)
        if rule=='c':
            m=np.floor(np.cbrt(3*n))-2
            while m*(m+1)*(m+2)/3<n:m+=1
            return m*(m+1)*(m+2)/3
        m=6.
        while m<n:m*=2
        return m
    for rule,nm in(('a','one look, one question'),('b','one times itself, like an edge'),('c','one times itself, like a room'),('d','the whole times itself')):
        ok=[];st=[]
        for e in es:n0=last(e);n1=first(rule,n0);ok.append(n0*(1+per(e))<=n1<=topflat(e));st.append((n1-n0)/n0)
        print('   %s %-32s first lasting world lies on average %.1e of itself above the edge ; not curved today in %3.0f of 100'%(rule,nm,np.mean(st),100*np.mean(ok)))
    print('   needed above the edge: %.1e of itself at e = 75, %.1e at e = 140'%(per(75.),per(140.)))
    st=6.;j=0
    while st<last(100.):st*=2;j+=1
    print('   by the last rule it takes %d steps from 6 to %.2e. And from other beginnings than 6, for every number from 1 to 1000 and all 400 values: not curved in %.2f of 100'%(j,st,100*np.mean([[per(e)*last(e)+last(e)<=(lambda q:q*2**np.ceil(np.log2(last(e)/q)))(float(q))<=topflat(e) for e in es] for q in range(1,1001)])))
    print('\n4. does it go on by itself once it runs? A world with all it contains can hold 24 pi^2 M^4 / (all that is in it, per room)')
    from scipy.integrate import solve_ivp
    e=100.;b0=-e;q0=np.arcsinh(b0)/k;U0=(b0-e)**2;U=lambda q:(np.sinh(k*q)-e)**2/U0;dU=lambda q:2*(np.sinh(k*q)-e)*k*np.cosh(k*q)/U0
    so=solve_ivp(lambda t,v:[v[1],-3*v[3]*v[1]-dU(v[0]),v[3],(U(v[0])-v[1]**2)/3-v[3]**2,4*np.pi*v[3]*v[1]**2*(3/(v[1]**2/2+U(v[0])))**1.5/(1/(2*np.pi)*((v[1]**2/2+U(v[0]))/3)**.5)],(0,2500),[q0,0,0,0,0],method='LSODA',rtol=1e-10,atol=1e-12,t_eval=np.linspace(0,2500,4000))
    rho=so.y[1]**2/2+U(so.y[0]);S=24*np.pi**2/rho;d=S-S[0];i=np.where((d>1e-3*S[0]))[0];print('   what rolls away against what the room gains, from the first moment through %.0f steps: they differ by %.0e at most'%(so.y[2,-1],abs(so.y[4][i]/d[i]-1).max()))
    Mp=2.435e18;r=lambda T,g:np.pi**2/30*g*(T/Mp)**4;L=384*np.pi**2*8.5e118/ln2;n_=lambda r_:24*np.pi**2/r_/ln2
    for nm,v in(('after the sixth look',6),('the first that lasts',last(100.)),('when the patterns we see were made',s.bits(3*(y.burst(100.,1e15)['H']/Mp)**2)),('first heat, 1e15 GeV',n_(r(1e15,106.75))),('things become heavy, 160 GeV',n_(r(160,106.75))),('atoms, 0.26 eV',n_(r(.26e-9,3.36)*(1+3400/1090.))),('today',L*l_),('at rest, and there it stands still',L)):print('      %-38s %.0e questions'%(nm,v))
