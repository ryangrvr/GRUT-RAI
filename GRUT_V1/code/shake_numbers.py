"""One number k (how the Higgs relation meets the mirrored turning) and one number e (the mixed piece) -> heat, slant, ripples, kinds of neutrinos, dark weight.   python shake_numbers.py"""
import numpy as np,json,sys
from scipy.optimize import brentq
from yardstick_burst import burst,amount,k6,M,g
F=43/7*(10.75/106.75)**(1/3)                                        # a wave with as much energy as all light and matter counts as so many kinds of neutrinos
def world(e,k):
    T=3e10
    for _ in range(60):
        b=burst(e,T)
        if b is None:return None
        m=b['m'];one=k6**2*m**3/(128*np.pi*M**2);GH=4*one*(6*k-1)**2;GW=4*one*e*e/(1+e*e)                 # one real part: strength k6 (1-6k) ; dark wave: twice k6, one part. (large e; the difference at e = 90 is below 1 in 100)
        share=GW/(GH+GW);Tn=(90/np.pi**2/g)**.25*np.sqrt((GH+GW)*M)*(1-share)**.25
        if abs(Tn/T-1)<1e-6:break
        T=Tn
    grow=(1+e*e)/(1+np.sinh(k6*wave(b,e))**2);m0=10**brentq(lambda x:amount(10**x,b['H'])[0]-.2643,-9,6);return dict(e=e,k=k,heat=T,ns=b['ns'],r=b['r'],steps=b['N'],H=b['H'],m=m,q=b['q'],N=3.044+F*GW/GH,grow=grow,dark=m0/grow**2)
def wave(b,e,left=31.5):                                            # where the swing was when the dark waves of today were made, `left` steps before the end
    lU=lambda q:2*k6*np.cosh(k6*q)/(np.sinh(k6*q)-e);q=b['q'];n=b['N'];dn=.01
    while n>left:q-=dn*lU(q);n-=dn
    return q
if __name__=='__main__':
    lo=(1+np.sqrt(F/(3.13-3.044)))/6;hi=float(sys.argv[1]) if len(sys.argv)>1 else 3.5;print('1. fewer than 3.13 kinds of neutrinos: k above %.3f'%lo)
    for k in(.5,1.,lo,1.3,1.5,1.65,1.8,2.5,3.5):
        o=world(90.,k);print('   k %.2f: heat %.1e GeV, kinds of neutrinos %.3f, slant %.4f, ripples %.5f, dark weight %.1e eV (weight^2 grew %d times)'%(k,o['heat'],o['N'],o['ns'],o['r'],o['dark'],o['grow']))
    print('2. ripples against slant, for k from %.2f to %.2f:'%(lo,hi));T={}
    for want in(.9630,.9650,.9682,.9705,.9728,.9750):
        r=[]
        for k in(lo,hi):
            f=lambda y:world(np.exp(y),k)['ns']-want
            try:r.append(world(np.exp(brentq(f,np.log(60),np.log(1e6),xtol=1e-4)),k))
            except ValueError:pass
        if r:T[want]=[(o['e'],o['r'],o['dark']) for o in r];print('   slant %.4f: ripples %s, mixed piece %s, dark weight %s eV'%(want,' to '.join('%.5f'%o['r'] for o in r),' to '.join('%.0f'%o['e'] for o in r),' to '.join('%.1e'%o['dark'] for o in r)))
    o=world(90.,1.3);W,Ts,k=amount(o['dark'],o['H']);from yardstick_burst import I,q;import math;kc=3.197e-31;ex=lambda s:1+np.sinh(k6*wave(dict(o,N=o['steps'],q=o['q']),90.,s))**2
    n=np.log(k/kc);print('3. dark waves: begin to swing at %.2f GeV; most of them %.1e km long today, made %.0f steps after our waves; unevenness at the size that we see in the oldest light: %.0e of the first pattern (allowed 0.04)'%(Ts/1e9,2*np.pi/k*1.9733e-10,n,q[:,1].max()/I*(kc/k)**2/2.1e-9*ex(o['steps']-n)/ex(o['steps']-1e-9)))
    json.dump({str(a):b for a,b in T.items()},open('shake.json','w'),indent=1)
