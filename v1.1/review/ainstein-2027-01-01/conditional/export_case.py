"""Portable initial conditions for an independent solver. Example: python export_case.py 48 16 6 172.52 19.27 case.npz"""
import sys
import numpy as np
from box import w,wt,initial,rare
N,L,seed=map(int,sys.argv[1:4])
mt,nu=map(float,sys.argv[4:6])
assert N>2*L/np.pi and seed>=0 and L>0
data,err,sigma=initial(N,L,seed,nu)
F,P=data[:,:,:,:,2:-2]
# P = a^3 y times dF/dt. Array order (component, x, y, z). No halos.
np.savez_compressed(sys.argv[6],F=F,P=P,N=N,L=L,seed=seed,nu=nu,sigma=sigma,k=1.13,
                   mt=mt,alpha_s=.1180,e=w.e,x=w.X,xdot=w.V,A=w.A,x0=w.x0,sm=w.sm,
                   quartic=rare.hill(mt),heat=wt,heat_step=.25,loss=.0125,yt2=.21)
print('constraint error, initial field, initial canonical momentum',err,F[0,0,0,0],P[0,0,0,0])
