"""Does the overload force the number of kinds of neutrinos?   python neutrinos.py"""
import io,contextlib,json,glob
import numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    import second as s
out={};N0=3.044;dec=(10.75/106.75)**(4/3)
# ---- 1. what does 'nothing is preferred' leave free? weights that the kinds may have ------------------------------------------------------------------
X=s.X[:9];i=np.linalg.multi_dot(X);G15=s.close(list(s.ten)+[X[k] for k in(0,1,8)]);w,V=np.linalg.eigh(s.Jm@s.par@s.Jm@s.par) if 0 else (None,None)
cand=[];Cc=s.commuting(G15,X[0])                                # states that as many carriers as possible leave alone
for e in list(np.eye(32))+[np.eye(32)[p]+z*np.eye(32)[q] for p in range(32) for q in range(p) for z in(1,-1)]:cand.append((len(s.keep(G15,e)),tuple(e)))
best=np.array(max(cand)[1]);best/=np.linalg.norm(best);G12=s.keep(G15,best);print('0. carriers that keep the sign: %d; most that leave one state alone: %d'%(len(G15),len(G12)))
sym=[];
for a in range(32):
    for b in range(a+1):m=np.zeros((32,32));m[a,b]=m[b,a]=1;sym.append(m)
def weights(G):                                                  # symmetric tables (shares) that share the i and are the same after every turning of G
    R=np.vstack([np.array([(m@g-g@m).ravel() for m in sym]).T for g in list(G)+[i]]);return s.null(R)
for nm,G in(('all nine changes',X),('the 15 that keep the sign',G15),('the 12 carriers',G12)):
    w=weights(G);rho=[sum(p*m for p,m in zip(v,sym)) for v in w];nu=[abs((r@best)@best) for r in rho];out[nm]=len(w);print('1. no difference under %-26s (%2d): %d weight%s free'%(nm,len(G),len(w),'' if len(w)==1 else 's'))
P=np.outer(best,best)+np.outer(i@best,i@best);print('   may the half without force be missing altogether, all else equal? under the nine: %s; the 15: %s; the 12: %s'%tuple('yes' if all(abs(P@g-g@P).max()<1e-9 for g in G) else 'no' for G in(X,G15,G12)))
# ---- 2. the number for each reading: energy in the halves without force / energy in all that later has one warmth --------------------------------------
f=lambda r:N0+3*dec*r/(5.25/106.75);print('2. every possible state of the whole counts the same (one warmth for all):        %.3f'%f(5.25/106.75));print('   only matter was there, no carriers:                                             %.3f'%f(6/90));print('   each state filled the same, matter and carriers:                                %.3f'%f(6/(90+28)));print('   twice as much in carriers and Higgs as their share:                             %.3f'%f(5.25/(78.75+56)));wave=4/7*2*dec;print('   waves of gravity, if they were there like all else: +%.3f'%wave);out.update(all=f(5.25/106.75),matter=f(6/90),wave=wave)
# ---- 3. gravity at the finest size ----------------------------------------------------------------------------------------------------------------------
MP=1.2209e19;M=MP/np.sqrt(8*np.pi);print('3. made by gravity, if the world began with this warmth (as a part of the finest):')
for x in(1,.3,.1,.01):
    T=x*MP;H=np.sqrt(np.pi**2*112/90);share=2*11351*np.pi**3/331776000/2/(3/4*1.2020569/np.pi**2*2*H)/3*(T/M)**3;lin=1e-3*T/2e17;gw=wave*(1-np.exp(-lin/wave));print('   %.2f: halves without force up to %.3f of the full share, waves +%.4f  -> with the overload %.3f'%(x,min(share,1),gw,f(5.25/106.75)+gw));out['T %.2f'%x]=[share,gw]
# ---- 4. our own measurement: everything else fitted anew for each number --------------------------------------------------------------------------------
P_=[]
for fn in glob.glob('sky_[0-9]*.json'):
    d=json.load(open(fn));d=d['oldest light and galaxies'];P_.append((float(fn[4:-5]),d['total'],d['YHe']))
P_=np.array(sorted(P_));
for nm,y in(('sky and galaxies',P_[:,1]),('with helium 0.2458 +- 0.0013',P_[:,1]+((P_[:,2]-.2458)/.0013)**2)):
    a,b,c=np.polyfit(P_[:,0]-3.05,y,2,w=1/(1+(y-y.min())));m=3.05-b/2/a;e=a**-.5;g=lambda n:np.sqrt(max(np.interp(n,P_[:,0],y)-(c-b*b/4/a),0));print('4. %-30s %.2f +- %.2f | 3.185 off by %.1f sigma, 3.044 by %.1f'%(nm,m,e,(3.185-m)/e,abs(3.044-m)/e),'| points',np.round(y-y.min(),2).tolist());out[nm]=[m,e]
b=np.array(sorted((json.load(open(f))['bend'],json.load(open(f))['total']) for f in glob.glob('bend_[+-]*.json')));a_,b_,c_=np.polyfit(b[:,0]*1e3,b[:,1],2);m=-b_/2/a_;print('5. bend of space: %.4f +- %.4f; flat, and so the nearest ball, is off by %.1f sigma'%(m/1e3,a_**-.5/1e3,m*a_**.5));out['bend']=[m/1e3,a_**-.5/1e3]
for nm,v,e in(('all together 2026',2.990,.070),('three telescopes',3.031,.138),('the same, another way',2.85,.12),('Planck 2018',2.99,.17)):print('   %-24s 3.185: %.1f sigma, 3.238: %.1f, usual: %.1f'%(nm,(3.185-v)/e,(3.238-v)/e,(3.044-v)/e))
json.dump(out,open('neutrinos.json','w'),indent=1)
