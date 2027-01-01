"""Not part of the test, and looked at after it: what the looks would say about the strengths of the three forces, if all products were taken over all sixteen parts alike.   python swap_strengths.py"""
import numpy as np
T3=[.5]*3+[-.5]*3+[.5,-.5]+[0]*8;Y=[1/6]*6+[-.5]*2+[-2/3]*3+[1/3]*3+[1,0];w=sum(t*t for t in T3);y=sum(t*t for t in Y)          # the sixteen
print('over the sixteen: weak %.3f, y %.4f -> one strength for all three would mean sin^2 = weak/(weak+y) = %.4f'%(w,y,w/(w+y)))
aem,s2,a3=1/127.95,.23122,.1180;inv=np.array([.6*(1-s2)/aem,s2/aem,1/a3]);b=np.array([41/10,-19/6,-7.]);MZ=91.19                 # measured, and how known matter with one Higgs relation changes them (first order)
L=lambda i,j:2*np.pi*(inv[i]-inv[j])/(b[i]-b[j])
for i,j,k,n in((0,1,2,'electric and weak'),(1,2,0,'weak and strong'),(0,2,1,'electric and strong')):
    t=L(i,j);v=inv-b*t/2/np.pi;print('%-20s are equal at %.0e GeV, 1/strength %.1f ; the third has %.1f'%(n,MZ*np.exp(t),v[i],v[k]))
d=.0009/.118**2;print('measured error of the strong one: +- %.2f. So they miss each other by far more than that, with known matter alone'%d)
t=L(0,2);v=inv-b*t/2/np.pi
# what sin^2 at the Z would be if one strength were true: from em and strong
x=np.linalg.solve(np.array([[1,b[0]/2/np.pi*.6/.6],[1,b[2]/2/np.pi]]),np.array([0,0])) if 0 else None
# 1/a_i = A + b_i L/2pi ; 1/aem = 1/a2 + (5/3)/a1  -> two unknowns A, L
M=np.array([[1+5/3,(b[1]+5/3*b[0])/2/np.pi],[1,b[2]/2/np.pi]]);A,l=np.linalg.solve(M,[1/aem,1/a3]);print('if they were one: sin^2 at the Z would be %.3f ; measured %.5f'%(aem*(A+b[1]*l/2/np.pi),s2))
