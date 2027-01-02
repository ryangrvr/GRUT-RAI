"""The limiting coefficient is calculated directly on the e -> infinity background."""
import numpy as np
from scipy.integrate import solve_ivp
import csv
B=np.sqrt(2/3); q=2*np.pi/16
def limit(tol,q=q):
    def rhs(t,z):
        x,v,N=z[:3];d=np.exp(B*x);a=np.exp(N)
        U=.75*(d-1)**2; H=np.sqrt((.5*v*v+U)/3)
        return v,-3*H*v-1.5*B*d*(d-1),H
    def end(t,z):
        return z[1]**2-.75*(np.exp(B*z[0])-1)**2
    end.terminal=True;end.direction=1
    z=solve_ivp(rhs,(0,400),[-4.2,0,0],method='DOP853',events=end,rtol=tol,atol=tol*.01)
    assert z.status==1
    x,v=z.y[:2,-1]
    def quadrature(t,z):
        F=np.exp(z[2]-2*B*z[0])*z[1]**2/6
        return [*rhs(t,z),np.exp(-z[2]),F,F*np.cos(2*q*z[3]),F*np.sin(2*q*z[3])]
    p=solve_ivp(quadrature,(0,80),[x,v,0,0,0,0,0],method='DOP853',rtol=tol,atol=tol*.01)
    assert p.success
    I,J,K=p.y[-3:,-1]
    return tol,I,np.hypot(J,K)/(2*q)
if __name__=='__main__':
    with open('limit.csv','w') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(['tolerance','area_coefficient','mix_coefficient'])
        for tol in (1e-9,1e-11,1e-13):out.writerow(limit(tol))
