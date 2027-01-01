"""Facts carried past the sun and round it, and circles near a star.   python star_facts.py"""
import json
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm
out={};sg=[np.eye(2,dtype=complex),np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1.,-1]).astype(complex)];vec=lambda z:np.array([(z.conj()@s@z).real for s in sg])
G,c=6.6743e-11,299792458.;m_=G*1.98841e30/c/c;sec=206264.806
def rhs(m,heavy):                                                 # a fact z: it stays in the pair of facts that is the place, and is carried along by the comparing alone
    def f(l,y):
        r=y[0];z=[y[2:4]+1j*y[4:6]]+([y[6:8]+1j*y[8:10]] if heavy else []);v=sum(vec(k) for k in z);q=np.sqrt(1-2*m/r);tt,rr,pp=v[0]/q,q*v[1],v[3]/r;w01=m/r**2*tt;w13=-q*pp;M=-w01/2*sg[1]-.5j*(-w13)*sg[2];o=[rr,pp]
        for k in z:n=M@k;o+=[*n.real,*n.imag]
        return o
    return f
def spin(v):                                                      # a fact that points along v (light-like)
    n=v[1:]/np.linalg.norm(v[1:]);w,U=np.linalg.eigh(sum(a*s for a,s in zip(n,sg[1:])));return U[:,1]*np.sqrt(v[0])
pack=lambda *z:[a for k in z for a in(*k.real,*k.imag)]
# light: from the point closest to the sun outward ---------------------------------------------------------------------------------------------------
m=m_/6.957e8;z=spin(np.array([1,0,0,1.]));s=solve_ivp(rhs(m,0),(0,1e7),[1,0,*pack(z)],method='DOP853',rtol=1e-13,atol=1e-15);y=s.y[:,-1];v=vec(y[2:4]+1j*y[4:6]);turn=2*(y[1]+np.arctan2(v[3],v[1])-np.pi/2)*sec;print('4. light past the edge of the sun, one single fact carried along: %.4f" (measured 1.751)'%turn);out['light']=turn
# a heavy thing is two facts tied together: Mercury -----------------------------------------------------------------------------------------------------
a=5.7909e10;e=.20563;m=m_/a;f=lambda r:1-2*m/r;r1,r2=1-e,1+e;L2=(f(r2)-f(r1))/(f(r1)/r1**2-f(r2)/r2**2);p3=np.sqrt(L2)/r1;p0=np.sqrt(1+p3**2);p=np.array([p0,0,0,p3]);n=np.array([1,0,0,1.])*.5*(p0+p3);k=p-n;z,q=spin(n),spin(np.abs(k)*np.array([1,1,1,-1]));assert np.allclose(vec(z)+vec(q),p)
T=2*np.pi/np.sqrt(m);ev=lambda l,y:sum(vec(np.asarray(y[j:j+2])+1j*np.asarray(y[j+2:j+4])) for j in(2,6))[1];ev.direction=1;s=solve_ivp(rhs(m,1),(0,1.3*T),[r1,0,*pack(z,q)],method='DOP853',rtol=1e-13,atol=1e-16,events=ev,max_step=T/200);ang=[y[1] for l,y in zip(s.t_events[0],s.y_events[0]) if l>.5*T][0];adv=(ang-2*np.pi)*sec*36525/87.9691;y=s.y[:,-1];tie=lambda y:2*abs((y[2]+1j*y[4])*(y[7]+1j*y[9])-(y[3]+1j*y[5])*(y[6]+1j*y[8]));print('   path of Mercury, two facts tied together: %.2f" in 100 years (measured 42.98); their tie, its weight, stays the same to %.0e'%(adv,abs(tie(y)/tie(s.y[:,0])-1)));out['mercury']=adv
# circles ---------------------------------------------------------------------------------------------------------------------------------------------------
eta=np.diag([-1.,1,1,1,1]);ell=10.
def conn(M,r,th):                                                 # comparing along r and along theta: turnings and step in one 5x5 table
    f=1-2*M/r-r*r/ell**2;q=np.sqrt(f);A=np.zeros((2,5,5));A[0][1,4]=1/q/ell;A[0][4,1]=-1/q/ell;A[1][1,2]=-q;A[1][2,1]=q;A[1][2,4]=r/ell;A[1][4,2]=-r/ell;return A
rg=np.random.default_rng(0);gen=[(lambda K:(K-K.T)@eta)(np.outer(np.eye(5)[p],np.eye(5)[q])) for p in range(5) for q in range(p)];co=rg.normal(size=(10,3));name=lambda r,t:expm(sum((x[0]*np.sin(1.3*r+x[1])+x[2]*np.cos(2.1*t))*g for x,g in zip(co,gen)))
def circle(M,h,named=False,n=400):
    pts=[(2,1)]+[(2+h*k/n,1) for k in range(1,n+1)]+[(2+h,1+h*k/n) for k in range(1,n+1)]+[(2+h-h*k/n,1+h) for k in range(1,n+1)]+[(2,1+h-h*k/n) for k in range(1,n+1)];U=np.eye(5)
    for p,q in zip(pts,pts[1:]):
        A=conn(M,(p[0]+q[0])/2,(p[1]+q[1])/2);S_=expm(-(A[0]*(q[0]-p[0])+A[1]*(q[1]-p[1])));U=(name(*q)@S_@np.linalg.inv(name(*p)) if named else S_)@U
    return U
h=.02;I=np.eye(5);U0,U1,U2=circle(0,h),circle(.1,h),circle(.1,h,True);print('1. a small circle: empty space leaves %.0e, near a star %.5f of the size of the circle (calculated from the tide: %.5f). With other names at each place the size of what is left is the same to %.0e'%(np.linalg.norm(U0-I)/h/h,np.linalg.norm(U1-I)/h/h,2**.5*.1/2**3*2/np.sqrt(1-.1-.04),abs(np.trace(U2)-np.trace(U1))))
json.dump(out,open('star_facts.json','w'),indent=1)
