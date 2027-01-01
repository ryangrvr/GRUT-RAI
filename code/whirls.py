"""Matter as whirls: what Tesla claimed, put to our laws and to measurements.   python whirls.py"""
import io,contextlib,json
import numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    import remember as m
out={};r=np.random.default_rng(1)
# 1 how fast a thing goes that is given no push, and only a place of its own ---------------------------------------------------------------------------
p=np.linspace(-6,6,4000);g=np.exp(-p*p/2/.1**2);g/=g.sum();print('1. a thing at rest, turned round more and more seldom: how fast its parts run apart (light = 1):',{k:round(float((g*abs(p)/np.sqrt(p*p+k*k+1e-30)).sum()),3) for k in(3,1,.1,.01,0)})
d=json.load(open('many.json'));print('2. made out of nothing by a force that changes (from the page on what a working theory needs): things and opposites 0.482 and 0.482');v=246.22e9
print('3. cold or heat: at room warmth the relation is weaker by 1 part in %.0e; it is gone at 1.5e11 electron volts, that is %.0e degrees'%(1/((.0253/v)**2),1.534e11*11605))
F=lambda mw,mt=172.6:mt**2/(mt**2+2*mw**2);print('4. W from the decay of the top, swinging lengthwise: %.3f with our W, %.3f with the measured one; measured 0.693 +- 0.014, off by %.1f sigma'%(F(79.95),F(80.369),(F(79.95)-.693)/.014));out['long']=F(79.95)
# 5 whirls of the four numbers of the relation, counted by how often a direction taken at random is hit ------------------------------------------------
N=26;x=np.linspace(-1,1,N);X=np.array(np.meshgrid(x,x,x,indexing='ij'));R=np.sqrt((X**2).sum(0))+1e-12;tet=[(0,1,3,7),(0,3,2,7),(0,2,6,7),(0,6,4,7),(0,4,5,7),(0,5,1,7)];off=np.array([(i&1,i>>1&1,i>>2&1) for i in range(8)])
def whirl(k=1,twist=1):
    f=np.pi*np.clip(1-R/.85,0,1)**1.;n=X/R;ph=np.arctan2(n[1],n[0])*twist;s=np.sqrt(n[0]**2+n[1]**2);n=np.array([s*np.cos(ph),s*np.sin(ph),n[2]*k]);return np.array([np.cos(f),*(np.sin(f)*n)])
def count(q,y):
    c=[q[:,o[0]:N-1+o[0],o[1]:N-1+o[1],o[2]:N-1+o[2]].reshape(4,-1) for o in off];t=0
    for a in tet:
        A=np.stack([c[i] for i in a],-1).transpose(1,0,2);D=np.linalg.det(A);ok=abs(D)>1e-14;z=np.linalg.solve(A[ok],np.broadcast_to(y,(ok.sum(),4))[...,None])[...,0];t+=np.sign(D[ok])[(z>0).all(1)].sum()
    return int(t)
def noise():
    q=np.zeros((4,N,N,N))
    for _ in range(12):k=r.integers(-2,3,3)*np.pi;q+=r.normal(size=4)[:,None,None,None]*np.cos(np.tensordot(k,X,1)+r.uniform(0,6.3))
    return q*(R<.85)*np.cos(np.pi*np.clip(R/.85,0,1)/2)
ys=r.normal(size=(5,4));ys/=np.linalg.norm(ys,axis=1)[:,None];unit=lambda q:q/np.linalg.norm(q,axis=0);sg=count(whirl(),ys[0])
print('5. number of whirls: one %s, its mirror image %s, twisted twice %s; bent at random, a little to strongly: %s'%([sg*count(whirl(),y) for y in ys],[sg*count(whirl(-1),y) for y in ys[:3]],[sg*count(whirl(1,2),y) for y in ys[:3]],[[sg*count(unit(whirl()+a*noise()),ys[0]) for _ in range(3)] for a in(.05,.1,.2)]))
# 6 what changes when a whirl is undone ----------------------------------------------------------------------------------------------------------------
T=m.W3;T=[t-t.conj().T for t in T];Tn=[];
q=T[0]/2;q=q/np.abs(np.linalg.eigvals(q)).max()/2;BL=m.w.BL;Bm=m.B;Lm=Bm-BL*(1/np.abs(np.linalg.eigvalsh(BL)).max());scale=lambda Q:float((2*np.trace(Q@(q.conj().T@q))).real);s1=scale(Bm);sgn=np.sign(s1)
print('6. one whirl undone, for one family: matter (thirds of quarks) %.0f, electron-like %.0f, the difference of both %.0f, the sum of the signs %.0f, halves without force %.0f; for three families matter %.0f'%(sgn*s1,sgn*scale(Lm),abs(sgn*(s1-scale(Lm))),abs(scale(m.H)),abs(scale(np.outer(m.nuc,m.nuc.conj()))),3*sgn*s1));out['per whirl']=[sgn*s1,sgn*scale(Lm)]
# 7 when --------------------------------------------------------------------------------------------------------------------------------------------------
MP=1.2209e19;look=lambda t:3*np.log2(MP/t);aw=1/30.;room=3/np.log(2)*np.sqrt(8*np.pi**3*106.75/90);Ton=18*aw**5*MP/room;print('7. whirls come and go at least once per doubling from %.0e GeV (doubling %.0f) down to 131.7 GeV (doubling %.0f). Things became heavy at doubling 168'%(Ton,look(Ton),look(131.7)));print('   whirls needed for all matter that we see: %.0e, all of the same sense; if each draws its own lot, %.0e are left over'%(.25*4/3*np.pi*4.4e26**3/3,np.sqrt(2e88)));out['when']=[look(Ton),look(131.7)]
c,Re=299792.458,6371.;print('8. tones of the Earth: without losses %s Hz, measured 7.8, 14.3, 20.8. Tesla: lowest about 6, one round in 0.08484 s, that is %.1f'%([round(float(c/2/np.pi/Re*np.sqrt(l*(l+1))),1) for l in(1,2,3)],1/.08484));json.dump(out,open('whirls.json','w'),indent=1)
