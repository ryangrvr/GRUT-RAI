"""4. Two heavy relations that say 'different': how much matter is left over, and what does it do to the weights of the neutrinos, to their number, and to k?   python different_matter.py"""
import numpy as np,json
from shake_numbers import F
rng=np.random.default_rng(3);g=106.75;Mp=2.435e18;need=2.45e-10;ye,ym,yt=2.8e-6,5.9e-4,1.0e-2;D=np.diag([ye,ym,yt]);yn=3e-13;m=3.3e13;k6=np.sqrt(2/3)
eps=np.zeros((3,3,3))
for i,j,k in((0,1,2),(1,2,0),(2,0,1)):eps[i,j,k]=1;eps[i,k,j]=-1
tie=lambda a:np.einsum('ijk,k->ij',eps,a)                            # a tie that is turned round, for three families: three numbers
def net(M,Y,a):                                                    # Y[r][f]: tie of heavy relation r to kind f (n,e,q) ; share more in 'halves without force' than in their opposites, per pair
    nc=dict(n=1,e=1,q=3,p=3);b=1-a;T=lambda x,y,f:nc[f]*np.trace(Y[x][f].conj().T@Y[y][f]);tot=sum(T(a,a,f) for f in nc).real;rest=sum(T(b,a,f) for f in nc if f!='n');r=M[a]**2/(M[a]**2-M[b]**2);return r*np.imag(T(a,b,'n')*rest)/tot/4/np.pi,T(a,a,'n').real/tot
def world(M,Y,k,ka):
    G=[(1-2*(x/m)**2-6*q)**2*np.sqrt(max(0,1-4*(x/m)**2)) for x,q in zip(M,ka)];one=k6**2*m**3/(32*np.pi*Mp**2);tot=(6*k-1)**2+1+sum(G);dark=1/tot;T=(90/np.pi**2/g)**.25*np.sqrt(one*tot*Mp);sur=0;nu=0
    for a in(0,1):e,p=net(M,Y,a);sur+=G[a]/tot*e;nu+=G[a]/tot*p/2
    T*=(1-dark-nu)**.25;return 3*T/4/m*sur,3.044+F*(dark+nu)/(1-dark-nu),T
heavy=lambda Y:2*sum(np.linalg.norm(y['e']@D@y['n'],2) for y in Y)/16/np.pi**2/yn   # the loop with electron, muon or tau inside, in units of the measured weight
same=lambda Y,S:sum(abs(np.trace(S[f].conj().T@y[f])) for y in Y for f in S)        # the loop that mixes a heavy one with the light relation
Sy=lambda:(lambda q:q+q.T)(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))
cplx=lambda s:s*np.exp(2j*np.pi*rng.random())
A,B=tie(rng.normal(size=3)),tie(rng.normal(size=3));S={f:Sy() for f in 'neqp'};print('1. the loop that would mix "different" with "the same" (all families mixed at will): %.0e ; between two that both say "the same": %.1f'%(same([dict(n=A,e=B,q=A,p=B)],S),same([S],{f:Sy() for f in 'neqp'})))
al=cplx(1.);V=rng.normal(size=3)+1j*rng.normal(size=3);W=rng.normal(size=3)+1j*rng.normal(size=3);Y=[dict(n=tie(V),e=tie(V),q=tie(V),p=tie(V)),dict(n=-3*tie(W),e=-3*tie(W),q=tie(W),p=tie(W))]
print('2. if each tie acts alike on all sixteen parts, the two heavy ones have nothing in common, and the surplus is %.0e. It needs ties that differ from kind to kind, as those of the light relation do'%abs(net([4e11,9e11],Y,0)[0]))
# 3. smallest weight that the second loop gives to the neutrinos. (e-tie) x (weights of e mu tau) x (n-tie) can never vanish for ties that are turned round
def mini(N):
    best=9
    for _ in range(4000):
        a,b=[v/np.linalg.norm(v) for v in rng.normal(size=(2,3))]
        if N==2:a=b=np.array([0,0,1.])
        best=min(best,np.linalg.norm(tie(b)@D@tie(a),2))
    return best
ax=[np.linalg.norm(tie(np.eye(3)[b])@D@tie(np.eye(3)[a]),2) for a in range(3) for b in range(3)];print('3. second loop, per tie x tie: two families at least %.1e (weight of the muon), three families, drawn at random at least %.1e, along the axes at least %.1e (weight of the electron)'%(mini(2),mini(3),min(ax)))
lim=lambda c,z:np.sqrt(c*yn*16*np.pi**2/2/z);print('   so ties may be as strong as: typical directions %.1e ; best directions %.1e ; best, if 1 in 100 may cancel %.1e'%(lim(1,yt/2),lim(1,ye),lim(100,ye)))
# 4. search ------------------------------------------------------------------------------------------------------------------------------
def draw(best):
    M=np.sort(10**rng.uniform(np.log10(4e11),np.log10(.45*m),2));k=rng.uniform(1.13,1.5);ka=rng.uniform(-.0,.3,2);out=[]
    for r in(0,1):
        s=lambda:10**rng.uniform(-4,-.3)
        if best==2:a=b=np.eye(3)[2]                                  # only two families: electron and muon
        elif best:a,b=np.eye(3)[2],np.eye(3)[1]
        else:a,b=[v/np.linalg.norm(v) for v in rng.normal(size=(2,3))]
        c,d=[v/np.linalg.norm(v) for v in rng.normal(size=(2,3))] if not best else (np.eye(3)[2],)*2
        out.append(dict(n=cplx(s())*tie(a),e=cplx(s())*tie(b),q=cplx(s())*tie(c),p=cplx(s())*tie(d)))
    return M,out,k,ka
R={}
for best in(False,1,2):
    ok={1:[],10:[],100:[]};mx={1:0,10:0,100:0};n=12000
    for _ in range(n):
        M,Y,k,ka=draw(best)
        if M[1]/M[0]<1.2:continue
        s,N,T=world(M,Y,k,ka);c=heavy(Y)
        if N>3.13 or M[0]<8*T:continue
        for z in ok:
            if c<z:
                mx[z]=max(mx[z],abs(s)/need)
                if abs(s)>need:ok[z].append((M[0],M[1],k,N,T,abs(s)/need,c,*[np.abs(Y[r][f]).max() for r in(0,1) for f in 'neqp']))
    nm=['random','chosen','two families'][int(best)];R[nm]={z:(len(v)/n,mx[z]) for z,v in ok.items()};print('4. directions %s: '%['drawn at random','chosen by hand (n: electron-muon, e: electron-tau)','with two families only (electron and muon)'][int(best)]+' ; '.join('cancelling at most 1 in %d: enough matter in %.2f of 100 draws, at most %.2g times what is needed'%(z,100*len(v)/n,mx[z]) for z,v in ok.items()))
    if ok[100]:
        q=np.array(ok[100]);print('   where it works: lighter one %.0e to %.0e GeV, k %.2f to %.2f, kinds of neutrinos %.3f to %.3f, tie to n (stronger one) %.3f to %.3f, chance cancellation 1 in %.0f to %.0f'%(*np.percentile(q[:,0],[5,95]),*np.percentile(q[:,2],[0,100]),*np.percentile(q[:,3],[0,100]),*np.percentile(np.maximum(q[:,7],q[:,11]),[5,95]),*np.percentile(q[:,6],[5,95])))
        R[nm+' where']=np.percentile(q,[0,5,50,95,100],axis=0).tolist()
M0=4e11;print('5. pull of a heavy one of %.0e GeV on the size of the Higgs relation (two loops with light carriers): about %.0e GeV, the swing pulls with 1e8'%(M0,M0*.65**2*np.sqrt(3)/(16*np.pi**2)))
print('6. numbers that this would add: 2 weights, 2 x 2 for the squares, up to 2 x 4 x 3 ties with phases: twenty to fifty. It foretells nothing that could be measured');json.dump(R,open('different.json','w'),indent=1,default=float)
