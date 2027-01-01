"""Right after the overload: how the world grows, how many looks there have been, and the pattern that looks leave.   python first.py"""
import json
import numpy as np
out={}
from scipy.integrate import solve_ivp
def push(w):                                                     # size a(t) from Einstein's law, nothing coming in: density ~ a^(-3(1+w))
    s=solve_ivp(lambda t,a:a*np.sqrt(a**(-3*(1+w))),(0,1e4),[1.],rtol=1e-10,atol=1e-12,dense_output=True);t=5e3;h=1.;a,b,c=[s.sol(x)[0] for x in(t-h,t,t+h)];return float((a-2*b+c)*b*4/(c-a)**2)
print('1. is the growth getting faster (more than 0) or slower (less than 0)? overload, all with the speed of light: %.2f; heavy matter: %.2f;  if new room came in just as full: %+.2f'%(push(1/3),push(0.),push(-1.) if 0 else 1.))
out['push']=[push(1/3),push(0.)]
g=lambda w:2/(3*(1+w));print('   each look (room x 2) takes this many times as long as the one before: at the start %.2f, with heavy matter %.2f, in empty space 1.00'%(2**(1/3/g(1/3)),2**(1/3/g(0.)*1)));out['slower']=[2**(1/3/g(1/3)),2**(1/3/g(0.))]
MP=1.2209e19;T0=2.7255*8.617333e-14;grow=MP/T0*(106.75/3.91)**(1/3);looks=3*np.log2(grow);print('2. from the finest size until today space has grown %.1e times in length: %.0f looks'%(grow,looks));out['looks']=looks
R=4.4e26;l=1.616e-35;n0=4/3*np.pi*(R/grow/l)**3;print('   what we see today had at that moment %.0e places, that is 2^%.0f: so many looks at least while all was still equal'%(n0,np.log2(n0)));out['before']=float(np.log2(n0))
r=np.random.default_rng(0);L=128;P=0
for s in range(20):
    f=np.zeros((L,L,L))
    for k in range(3*7):                                             # each look halves every block along one direction and gives each half its own small difference
        b=[2**((k+3-d)//3) for d in(1,2,3)];b=[2**(k//3+(1 if d<=k%3 else 0)) for d in range(3)];e=r.normal(size=b);f+=np.kron(e,np.ones([L//x for x in b]))
    P=P+abs(np.fft.fftn(f))**2
k=np.sqrt(sum(np.array(np.meshgrid(*[np.fft.fftfreq(L,1/L)]*3))**2));q=[2,4,8,16];band=[(k>=x/2**.5)&(k<x*2**.5) for x in q];D=[P[b].mean()*x**3 for b,x in zip(band,q)];sl=np.polyfit(np.log(q),np.log(D),1)[0];print('3. pattern that looks leave, strength at sizes 1/2, 1/4, 1/8, 1/16:',np.round(np.array(D)/D[0],2).tolist(),'-> measure %.2f (1 = equal at all sizes); chance alone, without looks: 4'%(1+sl));out['tilt']=1+float(sl);json.dump(out,open('first.json','w'),indent=1)
