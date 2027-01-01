"""Found on the way: one tie by three steps, alike on all sixteen parts, one table for the families. Does it really leave nothing over?   python names_one.py"""
import numpy as np
rng=np.random.default_rng(4);need=2.45e-10;D=np.diag([2.8e-6,5.9e-4,1.0e-2]);yn=3e-13;m=3.3e13            # the same numbers as in different_matter.py
eps=np.zeros((3,3,3))
for i,j,k in((0,1,2),(1,2,0),(2,0,1)):eps[i,j,k]=1;eps[i,k,j]=-1
tie=lambda a:np.einsum('ijk,k->ij',eps,a)
# the two relations A (first) and B (second) of the 120, each with one numbers for each kind: A alike on all, B as (quarks 1, light parts -3) times i, both equally strong on the sixteen
kap=dict(u=1,d=1,e=-3,n=-3);v=dict(d=np.array([1,1j*kap['d']/3**.5]),e=np.array([1,1j*kap['e']/3**.5]),u=np.conj([1,-1j*kap['u']/3**.5]),n=np.conj([1,-1j*kap['n']/3**.5]));nc=dict(u=3,d=3,e=1,n=1)
Tb=lambda f:nc[f]*(np.outer(v[f].conj(),v[f]) if f in 'de' else np.outer(v[f],v[f].conj()))      # how much two heavy ones have in common on kind f: T_ab for the relation itself (u and n see its opposite)
S=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1.+0j,-1])];dirs={f:np.round([np.trace(q@Tb(f)).real/np.trace(Tb(f)).real for q in S],3) for f in v};print('1. the four kinds as four directions for the pair of heavy ones:',{f:d.tolist() for f,d in dirs.items()});print('   up kind and n, down kind and e point exactly against each other: %s ; all together they cancel: %.0e'%(np.allclose(dirs['u'],-dirs['n']) and np.allclose(dirs['d'],-dirs['e']),np.abs(sum(Tb(f) for f in v)-8*np.eye(2)).max()))
def prefer(axis,r):                                                 # mass states along an axis, quarks tied r times as strongly as light parts: Im[T^n_12 T_21] / T_11 for one unit of tie strength
    w,U=np.linalg.eigh(sum(a*q for a,q in zip(axis,S)));X=lambda f:U.conj().T@Tb(f)@U*(r*r if f in 'ud' else 1);T=sum(X(f) for f in v);return np.imag(X('n')[0,1]*T[1,0])/T[0,0].real
for nm,ax in(('the two unmixed',(0,0,1)),('mixed with an i',(0,1,0)),('mixed half and half',(1,0,0))):print('2. weights: %-20s alike at every size: %+.0e ; strong force makes quarks 1.26 times stronger: %+.3f'%(nm,prefer(ax,1.),prefer(ax,1.26)))
q=[prefer(a/np.linalg.norm(a),1.) for a in rng.normal(size=(2000,3))];print('   alike at every size, 2000 mixtures at random: at most %.0e. So it is the strong force that lets something be left over'%np.max(np.abs(q)))
# danger: L e and L n through the same heavy one, with electron, muon or tau on the way, from the finest size down to the heavy ones
c=abs(sum(v['e'][a]*v['n'][a] for a in(0,1)));LN=np.log(2.4e18/1e12)
for nm,a in(('electron-muon only',np.array([0,0,1.])),('drawn at random',np.array([.58,.58,.58]))):
    s=np.linalg.norm(tie(a)@D@tie(a),2);lim=lambda z:np.sqrt(z*yn*16*np.pi**2/(2*c*LN*s));print('3. %-20s ties may be as strong as %.1e, or %.1e if 1 in 100 cancels'%(nm,lim(1),lim(100)))
    for z in(1,100):
        y=lim(z);T=2*8*y*y;M=1e12;width=T/16/np.pi;f=2/((6*1.3-1)**2+1+2);need_net=need/(3*4e10/4/m)/f;R=need_net/(2*y*y*abs(prefer((1,0,0),1.26))/4/np.pi);print('      cancel 1 in %-3d: needs a pair of nearly equal weight: difference (of the squares) at most 1 in %.0e ; by itself the pair is blurred by 1 in %.0e, so there is room of %.0e'%(z,R,1/width,1/width/R))
        G=width*M;H=1.66*106.75**.5*(4e10)**2/1.22e19;print('      it falls apart at a rate of %.0e GeV, the room grows then with %.0e GeV'%(G,H))
# could the neutrinos get ALL their weight this way?  weight table = (tie) (e, mu, tau) (tie): three numbers with phases
from scipy.optimize import differential_evolution
def miss(x,order,star):
    a=np.array(x[:3])*np.exp(1j*np.array([0,x[3],x[4]]));W=(tie(a.conj()) if star else tie(a))@D@tie(a);w,U=np.linalg.eigh(W@W.conj().T);w=np.sqrt(abs(w));U=abs(U)**2;m=w[list(order)];d21,d31=m[1]**2-m[0]**2,abs(m[2]**2-m[0]**2);s13=U[0,order[2]];s12=U[0,order[1]]/(1-s13+1e-12);s23=U[1,order[2]]/(1-s13+1e-12)
    return ((np.log(max(d21,1e-30)/max(d31,1e-30)/.0297))/.03)**2+((s13-.0222)/.0006)**2+((s12-.307)/.012)**2+((s23-.51)/.04)**2
print('4. could the neutrinos get all their weight this way, from three numbers with two phases? (four measured numbers, chi square)')
for nm,o in(('two light, one heavy',(0,1,2)),('two heavy, one light',(1,2,0))):
    for star in(0,1):
        b=min((differential_evolution(miss,[(0,1)]*3+[(0,2*np.pi)]*2,args=(o,star),seed=s_,maxiter=250,popsize=14,tol=1e-9) for s_ in(1,2)),key=lambda z:z.fun);print('   %-22s %s: %.0f'%(nm,'the opposite tie on one side' if star else 'the same tie on both sides  ',b.fun))
