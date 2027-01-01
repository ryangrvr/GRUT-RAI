"""A thing is found exactly once on every cut. Which law of motion does that leave?   python motion_law.py
Our space at one time is a sphere of turnings S; time is n (places U = i e^{in} S). s = the two numbers of a state at its place."""
import json
import numpy as np
from scipy.linalg import expm
r=np.random.default_rng(0);out={};pau=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1.+0j,-1])]
# fields: polynomials of degree d in the first and in the second row of S;  E_a f = change of f under S -> S exp(i sigma_a t)
from math import factorial as F
def spinrep(d):                                                  # generators on polynomials x^p y^(d-p):  (x,y) -> (x,y) exp(i sigma t)
    G=[]
    for s_ in pau:
        M=np.zeros((d+1,d+1),complex)
        for p in range(d+1):                                     # d/dt x = i(x s00 + y s10), y = i(x s01 + y s11)
            q=d-p
            for dp,c in((0,p*s_[0,0]+q*s_[1,1]),(-1,p*s_[1,0]),(1,q*s_[0,1])):
                if 0<=p+dp<=d:M[p+dp,p]+=1j*c
        G.append(M)
    return G
D=3;blk=[(d,row) for d in range(D+1) for row in(0,1) if d or not row];Es=[np.zeros((0,0),complex)]*3
from scipy.linalg import block_diag
Es=[block_diag(*[spinrep(d)[a] for d,_ in blk]) for a in range(3)];m=len(Es[0]);SE=sum(np.kron(Es[a],pau[a]) for a in range(3));I=np.eye(2*m)
def grid(N):
    global pts,wt,Phi,dPhi,gr
    u,wu=np.polynomial.legendre.leggauss(N);u=(u+1)/2;wu=wu/2;L_=2*N;al=np.arange(L_)*2*np.pi/L_;x=np.repeat(u,L_*L_);w=np.repeat(wu,L_*L_)/L_**2;a=np.tile(np.repeat(al,L_),N);b=np.tile(al,N*L_)
    pts=np.stack([np.sqrt(1-x)*np.exp(1j*a),np.sqrt(x)*np.exp(1j*b)],1);wt=w;rows=[pts,np.stack([-pts[:,1].conj(),pts[:,0].conj()],1)]
    Phi=np.concatenate([np.stack([rows[ro][:,0]**p*rows[ro][:,1]**(d-p) for p in range(d+1)],1) for d,ro in blk],1);dPhi=[Phi@Es[a] for a in range(3)];gr=np.kron(np.einsum('q,qi,qj->ij',wt,Phi.conj(),Phi),np.eye(2))
def cutfun():                                                    # a wavy cut n = g(S), real, with its slopes
    c=r.normal(size=m)+1j*r.normal(size=m);c*=.12/np.linalg.norm(c);return (Phi@c).real+.1*r.normal(),[(dPhi[a]@c).real for a in range(3)]
def total(gen,c,cut):                                            # how often the thing is found on the cut
    g,sl=cut;w,V=np.linalg.eig(gen);k=np.linalg.solve(V,c);coef=(V*k)@np.exp(np.outer(w,g));s=np.einsum('qi,ijq->qj',Phi,coef.reshape(m,2,-1));j0=(abs(s)**2).sum(1);ja=[np.einsum('qi,ij,qj->q',s.conj(),p,s).real for p in pau];return (wt*(j0-sum(x*y for x,y in zip(ja,sl)))).sum()
def test(nm,gen,sup=lambda:r.normal(size=2*m)+1j*r.normal(size=2*m),cuts='wavy'):
    global r
    res=[]
    for N in(8,14,20):                                            # finer and finer; the same states and cuts each time
        grid(N);r=np.random.default_rng(11);dev=0
        for _ in range(3):
            c=sup();n0=(c.conj()@gr@c).real
            for _ in range(3):cut=cutfun() if cuts=='wavy' else (np.full(len(pts),r.normal()*.5),[0*pts[:,0].real]*3);dev=max(dev,abs(total(gen,c,cut)/n0-1))
        res.append(float(dev))
    print('   %-66s off by %s -> %s'%(nm,', '.join('%.0e'%x for x in res),'exactly once' if res[-1]<1e-7 else 'NOT once'));out[nm]=res
W=-SE;ray=-np.kron(Es[2],pau[2]);H=(1j*SE)@(1j*SE);one=lambda:np.kron(r.normal(size=m)+1j*r.normal(size=m),[1,0])
print('2. how often is a thing found on a cut? (finer and finer grids: a true miss stays, a coarse grid does not)')
test('facts that only go on, each by itself, any cut',ray,one);test('the same facts combined, any cut',ray);test('some other law with one clock, any combination, cuts at one time',-1j*H,cuts='even');test('the same, any cut',-1j*H);test('the law  change in time = - turning x change in space, any cut',W)
ev=np.linalg.eigvals(1j*W)
print('3. its tones, with the shift by 3/2 that belongs to our space:',sorted(set(np.round(ev.real+1.5,6).tolist())),'-> whole steps from 3/2 on, up and down; numbers of solutions up to degree %d: %d of %d'%(D,2*m,2*m));out['tones']=sorted(set(np.round(ev.real+1.5,6).tolist()))
# ---- 4. what else may stand in the law:  Ds = K s, for real combinations; K must be skew ----------------------------------------------------------------------------
def count(k):                                                    # k kinds x 2, as real numbers; sort by how observers turn them
    N=4*k;Jc=np.kron(np.eye(2*k),np.array([[0,-1],[1,0.]]));real=lambda M:np.kron(M.real,np.eye(2))+np.kron(M.imag,np.array([[0,-1],[1,0.]]));C=np.kron(np.eye(2*k),np.diag([1.,-1]))
    e=np.array([[0,1],[-1,0]]);A=[];sy=lambda n:[np.outer(np.eye(n)[a],np.eye(n)[b])+np.outer(np.eye(n)[b],np.eye(n)[a]) for a in range(n) for b in range(a+1)];sk=lambda n:[np.outer(np.eye(n)[a],np.eye(n)[b])-np.outer(np.eye(n)[b],np.eye(n)[a]) for a in range(n) for b in range(a)]
    herm=sy(k)+[1j*x for x in sk(k)];force=[real(1j*np.kron(h,p)) for h in herm for p in [np.eye(2)]+pau];mass=[real(z*np.kron(y,e))@C for y in sy(k) for z in(1,1j)];tens=[real(z*np.kron(y,e@p))@C for y in sk(k) for p in pau for z in(1,1j)]
    assert all(np.allclose(x,-x.T) for x in force+mass+tens);rk=np.linalg.matrix_rank(np.array([x.ravel() for x in force+mass+tens]));return len(force),len(mass),len(tens),rk,N*(N-1)//2
for k in(2,3,4):a=count(k);print('4. %d kinds: like a force %d, like a mass %d, like a push on the spin %d; together %d of %d possible'%(k,*a))
k=16;print('   our 16 kinds: %d + %d + %d = %d = all there can be (%d)'%(4*k*k,k*(k+1),3*k*(k-1),4*k*k+k*(k+1)+3*k*(k-1),64*63//2));out['count']=[4*k*k,k*(k+1),3*k*(k-1),64*63//2]
# ---- 5. with a mass: two halves x (left), y (opposite of right):  Dx = m e y*,  Dy = m e x*  ---------------------------------------------------------------------------
e=np.array([[0,1],[-1,0]]);M=1.
def tones(p):                                                    # x ~ e^{ipz}, y ~ e^{-ipz}; take z=y*:  x' = -ip s3 x + m e z , z' = -ip... real-linear made linear
    A=np.block([[-1j*p*pau[2],M*e],[M*e,(1j*p*pau[2]).conj()]]);return np.sort(np.linalg.eigvals(1j*A).real)
print('5. tones with mass 1, at push 0, 1, 3:',{p:np.round(tones(p),4).tolist() for p in(0,1,3)},'= +- sqrt(1+p^2):',[round((1+p*p)**.5,4) for p in(0,1,3)])
h_=1e-5;print('   speed of a parcel at push 0, 1, 3, 30:',[round(float((tones(p+h_)[-1]-tones(p-h_)[-1])/2/h_),4) for p in(0,1,3,30)]);A=np.block([[0*e,M*e],[M*e,0*e]]);q=np.array([1,0,0,0],complex);print('   at rest, share in the half that feels the weak force, as time goes on:',[round(float(np.linalg.norm((expm(A*t)@q)[:2])**2),3) for t in(0,np.pi/4,np.pi/2,3*np.pi/4,np.pi)]);out['speed']=[float((tones(p+h_)[-1]-tones(p-h_)[-1])/2/h_) for p in(0,1,3,30)]
json.dump(out,open('motion_law.json','w'),indent=1)
