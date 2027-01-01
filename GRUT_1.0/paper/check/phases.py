# unevenness of rho from a longitudinal field, by drawing it: A_i(k) = khat_i f(k). in phase, or with a phase that depends on |k| only, or with phases at random
import numpy as np
rng=np.random.default_rng(2);N=96;L=2*np.pi*12;k1=2*np.pi*np.fft.fftfreq(N,L/N);K=np.stack(np.meshgrid(k1,k1,k1,indexing='ij'));k=np.sqrt((K**2).sum(0));k[0,0,0]=1
P=np.where(k<1,k**2,1/k)*(k<5);P[0,0,0]=0                                          # power of the field per log k, peak at 1, as in the paper
amp=np.sqrt(P/k**3);res={}
def spec(d):
    D=abs(np.fft.fftn(d))**2/N**6*L**3/(2*np.pi**2)*k**3;b=np.array([.12,.2,.3,.45,.7,1,1.5,2.2]);return [round(D[(k>=u)&(k<v)].mean()/((k[(k>=u)&(k<v)]).mean()**3),2) for u,v in zip(b[:-1],b[1:])]
for nm in('in phase','phase by size','random'):
    acc=[];va=[]
    for _ in range(6):
        w=np.fft.fftn(rng.normal(size=(N,)*3));re=np.stack([np.fft.ifftn(1j*K[i]/k*amp*w*(np.exp(1j*0) if nm=='in phase' else 1)).real for i in range(3)])
        if nm=='in phase':rho=(re**2).sum(0)
        elif nm=='phase by size':
            ph=6*k**2;c=np.stack([np.fft.ifftn(1j*K[i]/k*amp*w*np.cos(ph)).real for i in range(3)]);s=np.stack([np.fft.ifftn(1j*K[i]/k*amp*w*np.sin(ph)).real for i in range(3)]);rho=(c**2+s**2).sum(0)
        else:
            w2=np.fft.fftn(rng.normal(size=(N,)*3));im=np.stack([np.fft.ifftn(1j*K[i]/k*amp*w2).real for i in range(3)]);rho=(re**2+im**2).sum(0)
        d=rho/rho.mean()-1;acc.append(spec(d));va.append(d.var())
    print('%-14s variance %.3f | Delta^2/k^3 by k:'%(nm,np.mean(va)),np.mean(acc,0).round(2))
