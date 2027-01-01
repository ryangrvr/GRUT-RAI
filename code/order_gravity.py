"""The star in the space with 120 copies: the pull of the copies, and how large it is.   python order_gravity.py"""
from mpmath import mp,mpf,sqrt,cos,sin,diff,taylor
import itertools as it
mp.dps=50;f=(1+sqrt(5))/2
def even(p):return sum(p[i]>p[j] for i in range(4) for j in range(i))%2==0
V=set()
for s in it.product((1,-1),repeat=4):V.add(tuple(mpf(x)/2 for x in s))
for k in range(4):
    for s in(1,-1):V.add(tuple(mpf(s) if j==k else mpf(0) for j in range(4)))
for s in it.product((1,-1),repeat=3):
    b=(s[0]*f/2,mpf(s[1])/2,s[2]*(f-1)/2,mpf(0))
    for p in it.permutations(range(4)):
        if even(p):V.add(tuple(b[p[j]] for j in range(4)))
V=list(V);half=[v for v in V if next(x for x in v if abs(x)>mpf(10)**-30)>0];oth=[v for v in half if abs(abs(v[0])-1)>mpf(10)**-20];print('copies',len(V),'pairs besides the star itself',len(oth))
un=lambda n:tuple(x/sqrt(sum(y*y for y in n)) for x in n);near=sorted({round(float(v[0]),6) for v in V},reverse=True);nI=[un(v[1:]) for v in V if abs(v[0]-f/2)<1e-20];nD=[un(v[1:]) for v in V if abs(v[0]-mpf(1)/2)<1e-20];print('directions: nearest',len(nI),'next',len(nD))
def R(n,x):
    t=mpf(0)
    for p in oth:
        d=sum(a*b for a,b in zip(p[1:],n));u=p[0]*cos(x)+d*sin(x);v=-p[0]*sin(x)+d*cos(x);t+=(1-3*v*v/(1-u*u))/(1-u*u)**mpf(1.5)
    return t
for x in('0.05','0.025','0.0125','0.003'):
    x=mpf(x);a,b=R(nI[0],x),R(nD[0],x);print('6. at %s of the bend: difference/x^4 = %.3f, ratio %.5f'%(mp.nstr(x,4),float((a-b)/x**4),float(a/b)))
print('   the same in all directions of a kind:',float(max(abs(R(n,mpf('.05'))-R(nI[0],mpf('.05'))) for n in nI)),float(max(abs(R(n,mpf('.05'))-R(nD[0],mpf('.05'))) for n in nD)))
ly=mpf('9.4607e15');Rb=mpf(1600)*10**9*ly/(2*mp.pi)
for nm,r in(('earth and sun',mpf('1.496e11')),('edge of the solar system',mpf('1e15')),('a cluster of galaxies',mpf('1e7')*ly)):print('   share of the tide that is due to the copies, %s: %.0e'%(nm,float(5557*(r/Rb)**7/2)))
from scipy.integrate import quad;h=quad(lambda a:1/(a*a*(.2989/a**3+9e-5/a**4+.7010)**.5),0,1)[0];full=h+quad(lambda a:1/(a*a*(.2989/a**3+9e-5/a**4+.7010)**.5),1,1e6)[0]
for k in(.0031,):print('   sky: once around at least 1,600; to the nearest copy %.0f; light has come %.1f degrees of the 36, and in all time to come %.1f'%(160,57.2958*k**.5*h,57.2958*k**.5*full))
print('   for one to see oneself the bend would have to be %.4f; measured -0.0022 +- 0.0013 (minus: no ball)'%((3.14159265/10/h)**2))
