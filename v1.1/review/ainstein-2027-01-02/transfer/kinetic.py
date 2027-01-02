"""Candidate top population on homogeneous GRUT backgrounds. Units as in gravity/.
No external heat table. f counts occupation per internal state for t and anti-t."""
import numpy as np, math as m, csv
from sphere import w,eps,prim
B=m.sqrt(2/3);C=m.hypot(w.e,1); G=12; b=.105
def simulate(p0,N,dt,width,blocked=1,end=12.,qmax=4.):
    q=(np.arange(N)+.5)*(qmax/N)
    dq=G*q*q*(qmax/N)/(2*np.pi**2)
    def rhs(z,measure=False):
        X,v,F,p,A=z[:5];f=z[12:]
        a=m.exp(A);beta=m.sinh(B*(X+w.x0)); cp=m.hypot(beta,1.)
        y=cp/C;yx=B*beta/C;D=.5*w.sm*(w.e-beta);Dx=-.5*w.sm*B*cp
        u=y*F*F; mass=b*u
        l=.5*m.log(u+1e-6)
        lam=w.c[0]+l*(w.c[1]+l*w.c[2])
        V=.5*(D*u+prim(u)-prim0)
        rhoF=.5*y*p*p+V
        E=np.sqrt((q/a)**2+mass)
        measureq=dq/a**3
        particles=measureq*f
        rhoT=particles@E; Mt=b*(particles@(1/E))
        pressureT=(rhoT-u*Mt)/3
        H=m.sqrt((.5*v*v+w.A*(beta-w.e)**2+eps*(rhoF+rhoT))/3)
        # Shape centered at p_star. Normalize by the energy put into initially empty modes.
        raw=rate=miss=0.; fdot=np.zeros_like(f)
        if D>4*mass:
            raw=3*.21/(16*np.pi)*m.sqrt(D)*(1-4*mass/D)**1.5
            star=.5*a*m.sqrt(D-4*mass)
            if star*(1+width)>qmax:raise ValueError('momentum cutoff')
            W=np.maximum(0.,1.-abs(q/star-1)/width)
            Z=(measureq*E)@W
            if Z>0.:
                shape=W*(1-f)**2 if blocked else W
                rate=raw*((measureq*E)@shape)/Z
                fdot=(y*p*p*raw/Z)*shape
            else:miss=raw
        # mass change causes reversible work in addition to irreversible production
        R=.5*((Dx*u+(D+lam*u+Mt)*yx*F*F)-yx*p*p)
        work=.5*Mt*(yx*v*F*F+2*y*F*p)
        if measure:
            return rhoF,rhoT,Mt,pressureT,H
        dz=np.empty_like(z)
        dz[:5]=v,-3*H*v-2*w.A*(beta-w.e)*B*cp-eps*R,p,-(3*H+yx*v/y+rate)*p-(D+lam*u+Mt)*F,H
        # integral balances, all on the Higgs scale
        dz[5:12]=y*p*p*rate,y*p*p*raw,work,3*H*(rhoT+pressureT),3*H*y*p*p,v*R,y*p*p*miss
        dz[12:]=fdot
        return dz
    prim0=prim(0.)
    z=np.zeros(N+12);z[:5]=w.X,w.V,0.,p0,0.
    start=rhs(z,True)[0];errF=errT=peakM=maxf=0.; minf=1.
    for i in range(round(end/dt)):
        a=rhs(z);b1=rhs(z+.5*dt*a);c=rhs(z+.5*dt*b1);d=rhs(z+dt*c)
        z+=(dt/6)*(a+2*b1+2*c+d)
        r,t,M,pt,H=rhs(z,True)
        prod,raw,work,redT,redF,pump,miss=z[5:12]
        errF=max(errF,abs(r+t-start+redF+redT-pump))
        errT=max(errT,abs(t+redT-prod-work))
        maxf=max(maxf,z[12:].max());minf=min(minf,z[12:].min())
        peakM=max(peakM,M)
    assert np.isfinite(z).all()
    return [p0,N,dt,width,blocked,end,prod,raw,prod/raw,work,t,pt/t,M,peakM,maxf,minf,
            errF/start,errT/prod,miss/raw,m.exp(z[4]),z[2]]
if __name__=='__main__':
    with open('kinetic.csv','w') as out:
        writer=csv.writer(out)
        writer.writerow('p0 N dt width blocking end injected empty_rate_integral ratio work rhoT Pratio M2 peakM2 maxf minf err_sector err_top missed a F'.split())
        for p0 in (.5,1.,2.):
            for case in [(256,.01,.25),(512,.01,.25),(512,.005,.25),(1024,.005,.25),
                         (1024,.005,.125),(1024,.005,.5),(1024,.005,.25,0)]:
                row=simulate(p0,*case);writer.writerow(row);out.flush()
