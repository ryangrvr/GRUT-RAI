"""Can matter make space? Two places, 1 = 1 x 1, the inside of a star, and relations without places.   python weave.py"""
import numpy as np,sympy as sp,math
r=np.random.default_rng(2);I2=np.eye(2);P=[I2+0j,np.array([[0,1],[1,0]])+0j,np.array([[0,-1j],[1j,0]]),np.diag([1.,-1])+0j]
# 1. the relation of matter here and there, in the lowest state: S = (U-V)^-1 / det(U-V), places U, V as in size.py ----------------------------------------------------
from scipy.linalg import expm
su=lambda a,m:expm(1j*a*sum(x*p for x,p in zip(m,P[1:])));at=lambda n,a,m:1j*np.exp(1j*n)*su(a,m/np.linalg.norm(m));z=lambda U,V:np.linalg.det(V-U)/(1-np.linalg.det(U))/(1-np.linalg.det(V))
def ways(U,V,K):                                                    # sum over all ways that matter can be on the ball, one by one, up to K knots: (k+1)(k+2) of them turn k + 3/2 times
    n1,n2=np.angle(-np.linalg.det(U))/2,np.angle(-np.linalg.det(V))/2;g=(U/1j/np.exp(1j*n1))@(V/1j/np.exp(1j*n2)).conj().T;c=np.trace(g).real/2;t=n1-n2-.01j;A=np.arccos(c);k=np.arange(K)
    u=np.sin((k+1)*A)/np.sin(A);du=(c*u-(k+1)*np.cos((k+1)*A))/np.sin(A)**2;w=np.exp(-1j*(k+1.5)*t)/(4*np.pi**2);return (w*(k+2)*u).sum()*I2+(w*du).sum()*(g-c*I2),n1,n2,c,t
vals=[]
for _ in range(40):
    U,V=[at(r.uniform(-.6,.6),r.uniform(.3,1.5),r.normal(size=3)) for _ in range(2)];W,n1,n2,c,t=ways(U,V,4000);zz=-(np.cos(t)-c)/(2*np.cos(n1)*np.cos(n2));assert abs(zz-z(U,V))<.05*(1+abs(zz));vals.append(abs(np.linalg.det(W))**.5*(np.cos(n1)*np.cos(n2))**1.5*abs(zz)**1.5)
vals=np.array(vals);print('1. our own empty space: strength of the relation x (our distance)^3, for 40 pairs of places: %.6f to %.6f'%(vals.min(),vals.max()))
def step(D):M=sum(a*p for a,p in zip(D,(I2,)+tuple(P[1:])));return np.linalg.inv(M)/np.linalg.det(M)
w=0
for _ in range(200):
    D=r.normal(size=4);R=step(D);dt=np.linalg.det(R);Mi=np.linalg.inv(R)*np.cbrt(dt.real);B=[np.trace(Mi@p).real/2 for p in P];w=max(w,abs(np.array(B)-D).max())
print('   from the relation of two places alone, the step in all four directions: right to %.0e'%w)
# 4. 1 = 1 x 1 ------------------------------------------------------------------------------------------------------------------------------------------------------------------
a,b=sp.symbols('a b');s=sp.solve([sp.Eq((a+b)**2,a+b),sp.Eq((a-b)**2,a-b)],[a,b]);print('4. P = P x P, no place, no direction, no yardstick preferred: P = a + b (spin along the way), solutions (a,b):',s)
# 3. the inside of a star -----------------------------------------------------------------------------------------------------------------------------------------------------------
from scipy.integrate import solve_ivp
def star(rho,Rs,tot):                                               # the law with matter: m' = 4 pi r^2 rho, regular in the middle; f = 1-2m/r
    n=solve_ivp(lambda x,y:[4*np.pi*x*x*rho(x)],(1e-9,Rs),[0],rtol=1e-12,atol=1e-15).y[0,-1];k=tot/n;o=solve_ivp(lambda x,y:[4*np.pi*x*x*k*rho(x)*(x<=Rs),4*np.pi*x*x*k*rho(x)*(x<=Rs)/np.sqrt(1-2*y[0]/x)],(1e-9,3),[0,0],rtol=1e-11,atol=1e-14,max_step=.002);return o.y[0,-1],o.y[1,-1]
A=star(lambda x:1.,1,.05);B=star(lambda x:np.exp(-6*x*x),1,.05);print('3. two stars with 0.05 inside, one even, one dense in the middle: outside %.9f and %.9f; their parts one by one weigh %.5f and %.5f, more than the whole'%(A[0],B[0],A[1],B[1]))
# 5. relations without places --------------------------------------------------------------------------------------------------------------------------------------------------------
n=1000;M=r.normal(size=(n,n))+1j*r.normal(size=(n,n));q,_=np.linalg.qr(M);Q=q[:,:n//2];R=Q@Q.conj().T;off=abs(R-np.diag(np.diag(R)))**2
L=10;k=2*np.pi*(np.fft.fftfreq(L)+.5/L);kx,ky,kz=np.meshgrid(k,k,k,indexing='ij');s3=np.array([np.sin(kx),np.sin(ky),np.sin(kz)]);nm=np.sqrt((s3**2).sum(0));G=np.array([np.fft.ifftn(c/nm) for c in s3]);S2=(abs(G)**2).sum(0).ravel()/2
srt=lambda v:np.sort(v)[::-1];f1=srt(off[0])[:6].sum()/off[0].sum();S2[0]=0;f2=srt(S2)[:6].sum()/S2.sum();print('5. share of all that one thing has in relation which goes to its six closest: with places %.2f; things and relations with 1 = 1 x 1 taken at random %.3f (all alike: %.3f)'%(f2,f1,6/(n-1)));print('   numbers that one can choose in the relations of %d things: %d; a space of so many places has about %d'%(n,n*n//2,6*n))
