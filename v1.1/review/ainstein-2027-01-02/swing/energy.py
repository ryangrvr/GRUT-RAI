"""Lossless static test with independent lattice energy and time reversal."""
from test import np,w,B,run,write
def case(dt):
    N=12;T=4.;nt=round(T/dt)
    eps=1.e-5;lam=.03;C=np.hypot(1,w.e)
    coeff=np.r_[eps,w.A,w.e,w.sm,lam,0.,0.,1.,1.]
    v=np.zeros((2,5,N,N,N+4))
    f=v[0,:4,:,:,2:-2];p=v[1,:4,:,:,2:-2]
    z=v[0,4,:,:,2:-2];q=v[1,4,:,:,2:-2]
    i,j,k=np.indices((N,N,N))*(2*np.pi/N)
    f[0]=1.3+.3*np.cos(i+j);f[2]=np.cos(k)
    p[1]=np.sin(i);p[2]=.4*np.cos(i+k)
    z[:]=.0001*np.cos(i-k);q[:]=.0001*np.sin(j)
    tab=np.tile(np.r_[1.,w.e,C,0.,dt,dt,w.e,C,0.,1.],(nt+2,1))
    tab[0,4]=dt/2;tab[-2,4:6]=[dt/2,0.]
    def energy():
        beta=np.sinh(B*(z+w.x0)); y=np.cosh(B*(z+w.x0))/C
        r=y*np.sum(f*f,axis=0)
        EF=(p*p).sum(0)/(2*y)+w.sm*(w.e-beta)*r/4+lam*r*r/4
        EX=q*q/2+w.A*(beta-w.e)**2
        for axis in range(3):
            for d,c in [(1,4/3),(2,-1/12)]:
                EX+=.5*c*(z-np.roll(z,d,axis))**2
                EF+=.25*c*(y+np.roll(y,d,axis))*((f-np.roll(f,d,axis+1))**2).sum(0)
        return np.array([EF.mean(),EX.mean()/eps])
    start=v.copy();E0=energy()
    a=run(v,tab,coeff,N,4)
    E1=energy();v[1]*=-1
    run(v,tab,coeff,N,4);v[1]*=-1
    err=np.max(abs(v[:,:,:,:,2:-2]-start[:,:,:,:,2:-2]))
    return [dt,*E0,*E1,abs(E1.sum()/E0.sum()-1),err,a[:,2].max()]
if __name__=='__main__':
    rows=[case(dt) for dt in (.05,.025,.0125,.00625)]
    write('energy','dt F_start X_start F_end X_end rel_error reverse max_dx',rows)
    for a,b in zip(rows,rows[1:]):assert 3.9<a[5]/b[5]<4.1
    assert max(r[6] for r in rows)<1e-11
