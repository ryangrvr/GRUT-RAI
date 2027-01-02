"""Test reciprocal signs on a periodic static background with constant quartic and zero loss."""
from response import np,build,kernel,write
def check(dt):
    N=12;L=12;mu=1.0;g=np.sqrt(.024);delta=.012;lam=.015
    c=np.array([lam,0.,0.,mu,g,delta,1.])
    v=np.zeros((2,5,N,N,N+4))
    u=v[0,:,:,:,2:-2];p=v[1,:,:,:,2:-2]
    x,y,z=np.indices((N,N,N))*2*np.pi/N
    u[0]=2+np.cos(x+y);u[2]=np.sin(z)
    p[1]=np.cos(x)
    def lap(f):
        return sum((-np.roll(f,2,j)+16*np.roll(f,1,j)-30*f+16*np.roll(f,-1,j)-np.roll(f,-2,j))/12 for j in (1,2,3))
    def fields():
        h2=(u[:4]**2).sum(0)
        D=mu*u[4]-g*h2/2
        force=lap(u)
        force[:4]-=(lam*h2-g*D)*u[:4]
        force[4]-=mu*D
        V=(-.5*(u*lap(u)).sum(0)+lam*h2**2/4+D**2/2).mean()
        return V,force
    V,F=fields();E=V+.5*np.mean((p*p).sum(0))
    nt=round(6/dt)
    bg=np.tile(np.array([1.,1/12,1.,0.,0.,1.,dt,dt,dt]),(nt+1,1));bg[0,6]=dt/2
    out=np.zeros(2*(nt+1)+1)
    assert kernel(64)(N,L,nt,dt,bg.ctypes.data,v[0].ctypes.data,v[1].ctypes.data,c.ctypes.data,out.ctypes.data,100,4)==0
    V,F=fields()
    end=V+.5*np.mean(((p+dt*F/2)**2).sum(0))
    return dt,E,end,abs(end/E-1),np.max(abs(u[4]))
if __name__=='__main__':
    build()
    rows=[check(dt) for dt in (.05,.025,.0125,.00625)]
    print(rows)
    for a,b in zip(rows,rows[1:]):assert 3.9<a[3]/b[3]<4.1
    write('energy','dt initial final relative_error max_s',rows)
