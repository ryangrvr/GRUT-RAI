"""Does the new carrier on the grid do what light does? One small wave of it alone in the growing room.   python grid_wave.py"""
import numpy as np,shake_all as s
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize_scalar
for N in(32,48):
    rows,end=s.go(N,1.3,0.,.425,L=20.,tend=40.,wave=1e-3);t,a=rows[:,0],rows[:,1];F=CubicSpline(t,1/a).antiderivative();dx=20/N;k=2/dx*np.sin(2*np.pi*3/N/2);E=rows[:,7]*a**4;M=rows[:,8]*a**4;h=.05*dx                  # the swinging part is half a step ahead of the other in the program
    f=lambda c:np.sqrt(np.mean((M/(M+E)-np.cos(c*k*F(t))**2)**2));r=minimize_scalar(f,bounds=(.9,1.1),method='bounded');print('grid %d: speed %.4f of light, misfit %.4f, over %.1f swings ; energy x size^4 kept to %.1e'%(N,r.x,r.fun,k*F(t[-1])/2/np.pi,np.ptp(M+E)/np.mean(M+E)))
