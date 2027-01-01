"""What is dark in GRUT, how much of it there is, and the number of neutrinos.   python dark.py"""
import json
import numpy as np
out={};MP=1.2209e19;gr=5.6096e23;hb=6.582e-25;Msun=1.98841e33;s0=2891.;rdm=.120*1.05375e-5;zeta3=1.2020569          # GeV, g -> GeV, GeV s, g, 1/cm^3, GeV/cm^3
g=lambda T:106.75 if T>100 else (75. if T>1 else (30. if T>.12 else 10.75));H=lambda T:np.sqrt(8*np.pi**3/90*g(T))*T*T/MP;mass=lambda T:MP**2/2/H(T)/gr;parts=lambda T:2*np.pi**2/45*g(T)*T**3*4*np.pi/3/H(T)**3
need=lambda T:rdm/s0*4/3/T;chance=lambda T:-(.45**2/2*parts(T))/np.log(10)
Tof=lambda M:np.exp(np.interp(-np.log(M),-np.log([mass(t) for t in np.geomspace(1e18,1e-2,4000)][::1])[::1][::-1] if 0 else -np.log(np.array([mass(t) for t in np.geomspace(1e18,1e-2,4000)]))[::-1],np.log(np.geomspace(1e18,1e-2,4000))[::-1]))
print('A. black holes by chance. weight (g) | warmth (GeV) | things in reach | share needed | chance (power of ten)')
for M in(1e17,1e20,1e22,1e27):T=Tof(M);print('   %.0e | %.1e | %.0e | %.0e | 10^(-%.0e)'%(M,T,parts(T),need(T),-chance(T)));out['A %g'%M]=[T,parts(T),need(T),chance(T)]
print('   only at the finest size, warmth of the finest step: things in reach %.1f, weight %.0e g'%(parts(MP),mass(MP)))
Y=rdm/s0/MP;print('B. left over from the overload, each of the finest weight (%.1e g): needed one for every %.0e things; if one in ten places at the start: one for every %.0f -> too many by %.0e'%(MP/gr,1/Y,10*parts(MP),1/Y/(10*parts(MP))));out['B']=[1/Y,10*parts(MP)]
print('   today it would be one in a cube of %.0f km'%((MP/rdm)**(1/3)/1e5));out['cube km']=(MP/rdm)**(1/3)/1e5
for nm,T in(('things become heavy',153.),('protons',.15)):print('C. %-20s weight %.0e g = %.0e suns'%(nm,mass(T),mass(T)/Msun));out['C '+nm]=mass(T)/Msun
r=(10.75/106.75);print('D. neutrino halves without force: each kind %.3f times as many as ordinary neutrinos, %.3f times as warm; all three with weights of 0.06 to 0.12 eV together: %.4f to %.4f of the dark matter'%(r,r**(1/3),*(x/94.1*(1+r)/.120 for x in(.06,.12))));m=.120*94.1/r;print('   weight that one kind would need to be all of it: %.0f eV'%m);out['D']=[r,m]
dN=3*r**(4/3);N=3.044+dN;out['N']=N;print('2. number of kinds of neutrinos: 3.044 + %.3f = %.3f'%(dN,N))
for nm,v,e in(('elements, oldest light and galaxies together (2026)',2.990,.070),('oldest light, three telescopes (2026)',3.031,np.hypot(.130,.045)),('oldest light, another way of putting together (2026)',2.85,.12),('Planck 2018',2.99,.17)):print('   %-52s %.3f +- %.3f: ours is off by %.1f sigma, the usual one by %.1f'%(nm,v,e,(N-v)/e,(3.044-v)/e));out[nm]=[(N-v)/e,(3.044-v)/e]
print('   helium changes by about +%.4f'%(.013*dN));json.dump(out,open('dark.json','w'),indent=1)
