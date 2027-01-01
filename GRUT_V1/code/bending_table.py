"""Relations across an edge, and what matter adds to them, from our own table.   python bending_table.py"""
import numpy as np
from concurrent.futures import ThreadPoolExecutor
def H(K,N):                                                        # matter without weight, K-th way to turn; places at (i+1)/2, two halves alternate. Far inside, where such a turn cannot get, the couplings are capped (no digits are lost)
    r=(np.arange(2*N)+1.)/2+.25;h=np.zeros((2*N,2*N));i=np.arange(2*N-1);rm=(r[:-1]+r[1:])/2;q=np.minimum(K/rm/2,3.);e=np.where(i%2==0,np.exp(q),-np.exp(-q));h[i,i+1]=h[i+1,i]=e;return h,r,rm,e
def low(h):w,V=np.linalg.eigh(h);U=V[:,w<0];return U@U.T,w,V
def ent(C):l=np.clip(np.linalg.eigvalsh(C),1e-300,1);m=np.clip(1-l,1e-300,1);return -(l*np.log(l)+m*np.log(m)).sum()
# 1. relations between inside and outside, across a rim of fixed width -----------------------------------------------------------------------------------------------------------
def area(eps,Rs,N,Kmax):
    def one(K):
        h,r,_,_=H(K,N);P,_,_=low(h);o=[]
        for R in Rs:a=np.where(r<R-eps/2)[0];b=np.where(r>R+eps/2)[0];c=np.r_[a,b];o.append(2*K*(ent(P[np.ix_(a,a)])+ent(P[np.ix_(b,b)])-ent(P[np.ix_(c,c)])))
        return o
    with ThreadPoolExecutor(2) as p:T=np.array(list(p.map(one,range(1,Kmax))))
    return T.sum(0),T[-1]/T.sum(0)
if len(__import__("sys").argv)==1:Rs=[14,20,28,40,56,80];I,last=area(4.,Rs,150,110);x=np.log(np.array(Rs,float));print('1. relations across the edge of a ball, sizes',Rs,':',np.round(I,3),'; the last way to turn adds at most %.0e'%last.max());print('   power between neighbours:',np.round(np.diff(np.log(I))/np.diff(x),3),'; relations x rim^2 / edge:',np.round(I*16/(4*np.pi*np.array(Rs)**2.),5))
# 2. what matter adds: first in small measure, with 150 digits, since some relations are smaller than 1 in 10^30 (needs python-flint) ------------------------------------------------------
from flint import arb,arb_mat,acb_mat,ctx
ctx.prec=500
def fine(K,things,R,N=52):
    r=[(arb(i)+1)/2+arb(1)/4 for i in range(2*N)];n=2*N;e=[]
    for i in range(n-1):q=K/(r[i]+r[i+1]);e.append(q.exp() if i%2==0 else -(-q).exp())
    M=[[arb(0)]*n for _ in range(n)]
    for i in range(n-1):M[i][i+1]=M[i+1][i]=e[i]
    w,V=acb_mat(arb_mat(M)).eig(right=True,algorithm='approx');w=[x.real for x in w];V=[[V[i,k].real for i in range(n)] for k in range(n)]
    for k in range(n):s=sum(x*x for x in V[k]).sqrt();V[k]=[x/s for x in V[k]]
    neg=[k for k in range(n) if float(w[k])<0];pos=[k for k in range(n) if float(w[k])>0];rf=np.array([float(x) for x in r]);na=int((rf<R).sum());L=arb_mat([[V[k][i] for k in neg] for i in range(na)]);C=L*L.transpose();l,U=acb_mat(C).eig(right=True,algorithm='approx');out=[]
    U=[[U[i,k].real for i in range(na)] for k in range(na)];l=[x.real for x in l]
    for k in range(na):s=sum(x*x for x in U[k]).sqrt();U[k]=[x/s for x in U[k]]
    for c0,wd,k0 in things:
        v=[(((r[i]-c0)*k0).cos() if i%2==0 else ((r[i]-c0)*k0).sin())*(-((r[i]-c0)/wd)**2/2).exp() for i in range(n)];co=[sum(a*b for a,b in zip(V[k],v)) for k in pos];v=[sum(c*V[k][i] for c,k in zip(co,pos)) for i in range(n)];s=sum(x*x for x in v).sqrt();v=[x/s for x in v]
        dS=sum(sum(a*b for a,b in zip(U[k],v))**2*((1-l[k])/l[k]).log() for k in range(na));dK=sum(e[i]*v[i]*v[i+1]*(R*R-((r[i]+r[i+1])/2)**2)/(2*R) for i in range(na-1))*4*arb.pi();out.append((float(c0),round(float(dS.mid()),3),round(float(dK.mid()),3),round(float((dS/dK).mid()),4)))
    return out
import sys
THINGS=((8,5),(14,5),(18,10),(24,10))
def scaled(K,s,L):ctx.prec=int(500*s);return fine(K,[(arb(c)*s,arb(6)*s,arb(k)/100/s) for c,k in THINGS],arb(20)*s,int(L*s))
if len(sys.argv)>1:                                                 # python bending_table.py K s L : one way to turn, grid s times finer, outer wall at L (up to half a minute each)
    K,s,L=int(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]);print('2. way to turn %d, grid %.1f times finer, outer wall at %d: ratios'%(K,s,L),[x[3] for x in scaled(K,s,L)]);sys.exit()
for K in(1,2,4):print('2. way to turn %d: (where, relations added, energy x depth x 2 pi, ratio):'%K,scaled(K,1.,52),flush=True)
# a whole thing, in smaller and smaller balls: the gentlest state that there is in a box of size 120
h,r,rm,e=H(1,N:=120);P,w,V=low(h);v=V[:,w>0][:,0];o=[]
for R in(80.,56.,40.,28.,20.,14.,10.):a=np.where(r<R)[0];C=P[np.ix_(a,a)];dK=4*np.pi*(np.where(rm<R,(R*R-rm*rm)/2/R,0)*e*v[:-1]*v[1:]).sum();o.append((R,round(float(dK),3),round(float((ent(C+np.outer(v[a],v[a]))-ent(C))/dK),3)))
print('   a whole thing in balls of size R (R, energy x depth x 2 pi, how much of it shows as relations):',o)
rg=np.random.default_rng(3);worst=-9;a=np.where(r<20.)[0];C=P[np.ix_(a,a)];S0=ent(C);wt=np.where(rm<20,(400-rm*rm)/40,0);k=(w>0)&(w<.8);small=[]
for _ in range(200):
    v=V[:,k]@(rg.normal(size=k.sum())*np.exp(-w[k]*rg.uniform(1,25)));v/=np.linalg.norm(v);p=rg.uniform(.02,1);q=(ent(C+p*np.outer(v[a],v[a]))-S0)-p*4*np.pi*(wt*e*v[:-1]*v[1:]).sum();worst=max(worst,q)
print('   200 things of any strength: relations added minus energy is never above zero, largest %.2e  -> the lowest state is a true maximum: %s'%(worst,worst<1e-6))
