"""One periodic spatial Fourier mode and particles with 3 momentum components.
Controlled dilute test (zero shell width), no Pauli factors. y=D=k=1, lambda=0."""
import numpy as np,csv
b=.105
def basis(x):
    a=2**.5*np.cos(x);c=2**.5*np.sin(x)
    return np.stack((a,c)),np.stack((-c,a))
def run(dt,nodes,back,sign=1,stop=6.):
    grid=np.arange(nodes)*2*np.pi/nodes
    B,dB=basis(grid)
    A=np.array([.6,0.,0.,sign*.6*2**.5])
    s=np.empty((2,0)) # x, p_parallel
    wt=pt2=np.empty(0)
    def moments(A,s):
        F=A[:2]@basis(s[0])[0]
        totE=.5*(2*(A[:2]@A[:2])+A[2:]@A[2:])+wt@np.sqrt(pt2+s[1]**2+b*F*F)
        totP=A[0]*A[3]-A[1]*A[2]+wt@s[1]
        return np.array([totE,totP])
    def ode(A,s):
        R,dR=basis(s[0])
        F=A[:2]@R
        inv=1/np.sqrt(pt2+s[1]**2+b*F*F)
        c=b*F*inv
        field=np.empty(4);field[:2]=A[2:]
        field[2:]=-2*A[:2]-back*(R@(wt*c))
        return field,np.stack((s[1]*inv,-c*(A[:2]@dR)))
    def integrate(A,s,h):
        a,r=ode(A,s);c,t=ode(A+h/2*a,s+h/2*r)
        d,u=ode(A+h/2*c,s+h/2*t);e,v=ode(A+h*d,s+h*u)
        return A+h/6*(a+2*c+2*d+e),s+h/6*(r+2*t+2*u+v)
    start=moments(A,s);err=np.zeros(2);kickerr=np.zeros(2)
    injected=np.zeros(2)
    for _ in range(round(stop/dt)):
        A,s=integrate(A,s,dt/2)
        before=moments(A,s)
        F=A[:2]@B;grad=A[:2]@dB
        rate=3*.21/(16*np.pi)*np.maximum(1-4*b*F**2,0.)**1.5
        vel=A[2:].copy()
        for it in range(10):
            v=.5*(A[2:]+vel)@B
            lam=np.maximum(0,v**2-grad**2)
            coeff=rate*np.sqrt(lam)*np.sign(v)
            vel=A[2:]-dt*(B@coeff)/nodes
        A[2:]=vel
        injected+=dt*np.array([coeff@v,-coeff@grad])/nodes
        # E*=1/2 per particle, boost antipodal momenta to grid coordinates.
        j=(lam>0)&(rate>0)
        rest=np.sqrt(.25-b*F[j]**2)
        lor=abs(v[j])/np.sqrt(lam[j]);speed=-grad[j]/v[j]
        px=lor*(np.array([[1.],[-1.]])*rest/np.sqrt(3)+.5*speed)
        s=np.hstack((s,np.array([np.tile(grid[j],2),px.ravel()])))
        pt2=np.r_[pt2,np.tile(2*rest**2/3,2)]
        wt=np.r_[wt,np.tile(dt*rate[j]*lam[j]/nodes,2)]
        kickerr=np.maximum(kickerr,abs(moments(A,s)-before))
        A,s=integrate(A,s,dt/2)
        err=np.maximum(err,abs(moments(A,s)-start))
    energy=wt@np.sqrt(pt2+s[1]**2+b*(A[:2]@basis(s[0])[0])**2)
    return [dt,nodes,back,sign,*injected,energy,wt@s[1],*kickerr,*(err/abs(injected))]
if __name__=='__main__':
    with open('moving.csv','w') as f:
        writer=csv.writer(f)
        writer.writerow('dt nodes reciprocal sign injected_E injected_P final_E final_P kick_E kick_P rel_E rel_P'.split())
        for case in [(.08,16,1),(.04,16,1),(.02,16,1),(.02,32,1),(.02,16,1,-1),(.02,16,0)]:
            writer.writerow(run(*case));f.flush()
