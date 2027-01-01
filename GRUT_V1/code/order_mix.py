"""The same order used for the three families: how would the neutrinos mix?   python order_mix.py"""
import itertools as it
import numpy as np
f=(1+5**.5)/2;V=set()
for s in it.product((1,-1),repeat=4):V.add(tuple(x/2 for x in s))
for k in range(4):
    for s in(1,-1):V.add(tuple(float(s) if j==k else 0. for j in range(4)))
for s in it.product((1,-1),repeat=3):
    b=(s[0]*f/2,s[1]/2,s[2]/f/2,0.)
    for p in it.permutations(range(4)):
        if sum(p[i]>p[j] for i in range(4) for j in range(i))%2==0:V.add(tuple(b[p[j]] for j in range(4)))
def rot(q):w,x,y,z=q;return np.array([[1-2*(y*y+z*z),2*(x*y-w*z),2*(x*z+w*y)],[2*(x*y+w*z),1-2*(x*x+z*z),2*(y*z-w*x)],[2*(x*z-w*y),2*(y*z+w*x),1-2*(x*x+y*y)]])
G={tuple(np.round(rot(q),9).ravel()):rot(q) for q in V};G=list(G.values());print('turnings of three things into one another:',len(G))
ax=lambda g:np.linalg.svd(g-np.eye(3))[2][2];od=lambda g:next(k for k in range(1,7) if abs(np.linalg.matrix_power(g,k)-np.eye(3)).max()<1e-6)
def base(n):                                                       # the three states that a turning about n leaves alone
    n=n/np.linalg.norm(n);a=np.cross(n,[.3,.5,.81]);a/=np.linalg.norm(a);b=np.cross(n,a);return np.array([n,(a+1j*b)/2**.5,(a-1j*b)/2**.5]).T
axes={k:[] for k in(2,3,5)}
for g in G:
    k=od(g)
    if k in axes:
        n=ax(g)
        if not any(abs(abs(n@m)-1)<1e-6 for m in axes[k]):axes[k].append(n)
print('axes:',{k:len(v) for k,v in axes.items()});kl=[np.array(t).T.astype(complex) for t in it.combinations(axes[2],3) if abs(np.array(t)@np.array(t).T-np.eye(3)).max()<1e-6]
sets={'three pairs':kl,'three':[base(n) for n in axes[3]],'five':[base(n) for n in axes[5]]}
m12,e12,m13,e13,lo,hi=.3092,.0087,.02215,.00058,.435,.585       # JUNO 2025; NuFIT 6.0, 3 sigma range for the third
def off(P):                                                        # by how many sigma is this pattern of shares off
    s13=P[0,2];s12=P[0,1]/max(1e-12,1-s13);s23=P[1,2]/max(1e-12,1-s13);return abs(s13-m13)/e13,abs(s12-m12)/e12,(s23,s12,s13)
full={}
for a in sets:
    for b in sets:
        for A in sets[a][:1]:
            for B in sets[b]:
                P=abs(A.conj().T@B)**2;full.setdefault(tuple(np.round(np.sort(P.ravel()),5)),P)
print('7. all three states of both sides fixed by the order: different patterns',len(full))
for P in full.values():
    best=min((max(off(P[list(r)][:,list(c)])[:2]),off(P[list(r)][:,list(c)])[2]) for r in it.permutations(range(3)) for c in it.permutations(range(3)));print('   shares',np.round(P,3).tolist(),'at best off by %.0f sigma, theta13 %.3f'%(best[0],best[1][2]))
# half open: the order fixes one state only on one side ---------------------------------------------------------------------------------------------------------------------------
th=np.linspace(0,2*np.pi,721)
def shares(s12,s13,s23,d):
    c=lambda s:np.sqrt(1-s);U=np.zeros((3,3)+np.shape(d));a,b,g,h,p,q=np.sqrt(s12),c(s12),np.sqrt(s13),c(s13),np.sqrt(s23),c(s23);co=np.cos(d)
    m1=(a*q)**2+(b*p*g)**2+2*a*q*b*p*g*co;m2=(b*q)**2+(a*p*g)**2-2*a*q*b*p*g*co;m3=(p*h)**2+0*co;return np.array([[(b*h)**2+0*co,(a*h)**2+0*co,s13+0*co],[m1,m2,m3],[1-(b*h)**2-m1,1-(a*h)**2-m2,1-s13-m3]])
vec=set()
for a in sets:
    for A in sets[a][:1]:
        for n in axes[2]:vec.add(tuple(np.round(np.sort(abs(A.conj().T@n)**2),6)))
vec=sorted(vec);print('   half open: the order fixes one row or one column of shares. Different ones:',len(vec),[tuple(np.round(v,3)) for v in vec]);rg=np.random.default_rng(0);n=200000
S=np.moveaxis(shares(rg.uniform(m12-2*e12,m12+2*e12,n),rg.uniform(m13-2*e13,m13+2*e13,n),rg.uniform(lo,hi,n),rg.uniform(0,2*np.pi,n)),2,0)   # all that lies within 2 sigma (third angle: 3 sigma range, last one free)
def fits(v):
    out=[]
    for kind in('row','column'):
        for k in range(3):
            T=S[:,k,:] if kind=='row' else S[:,:,k]
            for p in set(it.permutations(v)):
                d=abs(T-np.array(p)).max(1)
                if d.min()<.003:out.append((kind,k+1,tuple(np.round(p,3)),))
    return out
F=[(v,fits(v)) for v in vec];nf=sum(len(x) for _,x in F);print('   possible within 2 sigma of what is measured:',nf);[print('     ',x) for _,L in F for x in L]
R=rg.normal(size=(60,3));R/=np.linalg.norm(R,axis=1)[:,None];x=rg.uniform(0,1,60)
print('   eight directions taken at random, without any order: possible on average %.1f ; if two of the three shares are equal, as they mostly are here: %.1f'%(np.mean([len(fits(tuple(r*r))) for r in R])*8,np.mean([len(fits((a,(1-a)/2,(1-a)/2))) for a in x])*8))
for v in((.127322,.436339,.436339),):print('   what the ones that are left would say: sin^2 of the third angle %.3f or %.3f'%(v[1]/(1-m13),1-v[1]/(1-m13)))
