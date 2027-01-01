"""The whole theory against the whole sky: 613 points of the oldest light (Planck 2018, binned, foregrounds taken out) and DESI's galaxy distances.
python sky_test.py <number of neutrinos> <folder for the data>"""
import sys,os,json,urllib.request
import numpy as np
import camb
N=float(sys.argv[1]);D=sys.argv[2];B='https://raw.githubusercontent.com/heatherprince/planck-lite-py/master/data/planck2018_plik_lite/'
for f in('cl_cmb_plik_v22.dat','c_matrix_plik_v22.dat','blmin.dat','blmax.dat','bweight.dat'):
    if not os.path.exists(f'{D}/{f}'):urllib.request.urlretrieve(B+f,f'{D}/{f}')
_,X,_=np.loadtxt(f'{D}/cl_cmb_plik_v22.dat').T;lo,hi=[np.loadtxt(f'{D}/{f}.dat').astype(int) for f in('blmin','blmax')];w=np.loadtxt(f'{D}/bweight.dat');raw=np.fromfile(f'{D}/c_matrix_plik_v22.dat',dtype=np.uint8);C=np.frombuffer(raw[4:-4].tobytes(),dtype=np.float64).reshape(613,613).copy();iu=np.triu_indices(613,1);C[iu]=C.T[iu] if np.abs(C[iu]).sum()<np.abs(C.T[iu]).sum() else C[iu];C=np.triu(C)+np.triu(C,1).T;Lc=np.linalg.cholesky(C)
nb=(215,199,199)
bao=[(.295,'V',7.942,.075)];pairs=[(.510,13.588,.167,21.863,.425,-.459),(.706,17.351,.177,19.455,.330,-.404),(.934,21.576,.152,17.641,.193,-.416),(1.321,27.601,.318,14.176,.221,-.434),(1.484,30.512,.760,12.817,.516,-.500),(2.330,38.988,.531,8.632,.101,-.431)]
def model(q,full=False):
    ob,oc,H0,tau,lA,ns,cal=q;p=camb.set_params(ombh2=ob,omch2=oc,H0=H0,tau=tau,As=np.exp(lA)*1e-10,ns=ns,nnu=N,mnu=.06,num_massive_neutrinos=1,lmax=2700,lens_potential_accuracy=1);r=camb.get_results(p);cl=r.get_cmb_power_spectra(spectra=['total'],CMB_unit='muK',raw_cl=True)['total'];v=[]
    for col,n in zip((0,3,1),nb):v+=[(cl[lo[i]+30:hi[i]+31,col]*w[lo[i]:hi[i]+1]).sum() for i in range(n)]
    out=[np.linalg.solve(Lc,np.array(v)/cal**2-X)];rd=r.get_derived_params()['rdrag'];dm=lambda z:r.comoving_radial_distance(z)/rd;dh=lambda z:299792.458/r.hubble_parameter(z)/rd;b=[((bao[0][0]*dm(.295)**2*dh(.295))**(1/3)-7.942)/.075]
    for z,a,sa,h,sh,c in pairs:x,y=(dm(z)-a)/sa,(dh(z)-h)/sh;b+=[x,(y-c*x)/np.sqrt(1-c*c)]
    out+=[np.array(b),np.array([(tau-.0544)/.0073,(cal-1)/.0025])];return out if not full else (out,p.YHe,r.get_derived_params())
def fit(use,q):
    st=np.array([2e-4,1.5e-3,.5,.006,.012,.005,.002]);pick=lambda o:np.concatenate([o[i] for i in use]);x=pick(model(q))
    for it in range(3):
        J=np.array([(pick(model(q+np.eye(7)[i]*st[i]))-x)/st[i] for i in range(7)]).T;d=-np.linalg.lstsq(J,x,rcond=None)[0];y=pick(model(q+d))
        if (y@y)<(x@x):q=q+d;done=(x@x)-(y@y)<.02;x=y
        else:break
        if done:break
    return q,np.sqrt(np.diag(np.linalg.inv(J.T@J)))
q0=np.array([.02240,.1195+.018*(N-3.044)/1.,67.6+6*(N-3.044),.055,np.log(21.),.9665+.03*(N-3.044),1.]);res={}
for nm,use in(('oldest light',(0,2)),('oldest light and galaxies',(0,1,2))):
    q,e=fit(use,q0);o,Y,dp=model(q,True);c=[float(x@x) for x in o];res[nm]=dict(chi2=c,total=sum(c[i] for i in use),q=q.tolist(),err=e.tolist(),YHe=Y,age=dp['age']);print('N=%.3f %-26s chi2: light %.2f, galaxies %.2f, given beforehand %.2f, together %.2f | ordinary %.5f dark %.4f H0 %.2f pattern %.4f+-%.4f helium %.4f age %.2f'%(N,nm,*c,res[nm]['total'],q[0],q[1],q[2],q[5],e[5],Y,dp['age']),flush=True);q0=q
json.dump(res,open('sky_%.3f.json'%N,'w'),indent=1)
