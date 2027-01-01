"""Numbers of the book GRUT, Version 1, that no other program prints: the shape of space and the distances, all with 3.106 kinds of neutrinos.   python v1_numbers.py
Needs sky_3.106.json (sky_test.py) and bend_3.106_*.json (bend.py)."""
import json,numpy as np
from scipy.integrate import quad
q0=json.load(open('sky_3.106.json'))['oldest light and galaxies'];q=q0['q'];t0=q0['total']
p=[(0.,t0)]+[(b,json.load(open('bend_3.106_%+.4f.json'%b))['total']) for b in(-.0025,.0025,.005)];x,y=np.array(sorted(p)).T
A,B,C=np.polyfit(x[1:],y[1:],2);m=-B/2/A;s=1/np.sqrt(A);print('bend of space, free: %.4f +- %.4f ; flat is worse by %.2f = %.1f sigma (a ball is below zero)'%(m,s,t0-(C-B*B/4/A),np.sqrt(t0-(C-B*B/4/A))))
w=json.load(open('weaken_3.106.json'));print('growth of empty space free: better by %.2f with two more numbers'%w['better'])
H0=q[2];Om=(q[0]+q[1]+.06/93.14)/(H0/100)**2;Og=2.4728e-5/(H0/100)**2;Or=Og*(1+3.106*7/8*(4/11)**(4/3));OL=1-Om-Or;dh=977.79/H0;f=lambda a:1/np.sqrt(Or+Om*a+OL*a**4)
a,b=quad(f,0,1)[0]*dh,quad(f,1,np.inf)[0]*dh;print('light: %.1f so far and %.1f more, together %.1f thousand million light years ; once around the ball if its bend is 0.0031: %.0f'%(a,b,a+b,2*np.pi*dh/np.sqrt(.0031)))
print('shares today: ordinary %.3f dark %.3f space %.3f'%(q[0]/(H0/100)**2,q[1]/(H0/100)**2,OL))
# Heat after the burst: how heavy may the top quark be, so that heat does not push the Higgs relation over its hill? Formula of others: arXiv 1809.06923, Eq. 5.62 (after arXiv 1507.06912), and 5.63 for the hottest moment before the swing has fallen apart
L=np.log10;top=lambda T,mh=125.2,al=.1180:.283*(al-.1184)/.0007+.4612*mh+1.907*L(T)+1200/(.323*L(T)+8.738);M=2.435e18
for T,Hi in((3.4e10,1.56e13),(4.0e10,1.72e13),(4.3e10,1.82e13)):
    Tm=(3/8)**.4*(40/np.pi**2)**.125*106.75**.125/106.75**.25*(M*Hi*T*T)**.25
    print('heat %.1e GeV: the top quark may weigh up to %.1f GeV ; hottest moment %.0e GeV: up to %.1f ; measured 172.5 +- 0.3'%(T,top(T),Tm,top(Tm)))
