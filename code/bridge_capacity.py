"""Question 1 of BRIDGE.md: does what the world can contain decide which changes act?   python bridge_capacity.py
What can still be unused after the changes have stirred the sixteen for as long as they like? Stirring mixes each closed family of states evenly. The best state lies in the smallest family, with d states: log2(d) questions are then undecided, and 4 - log2(d) can stay unused.
(Proof: a state spread over families k with shares p_k ends with at least sum p_k log2(d_k) undecided, and that is never less than log2 of the smallest.)"""
import io,contextlib,itertools as it,numpy as np
with contextlib.redirect_stdout(io.StringIO()):import second as s
r=np.random.default_rng(4);G45=s.G45;J=np.linalg.multi_dot([s.X[a] for a in range(9)])            # the common i: all nine changes, one after the other. (s.Jm is the sign that assumption 4 keeps, and not this i. My first run mixed the two up)
assert abs(J@J+np.eye(32)).max()<1e-12 and max(abs(m@J-J@m).max() for m in G45+s.X[:9])<1e-9
# the 32 plain numbers as 16 with the common i
V=[]
while len(V)<16:
    v=r.normal(size=32)
    for u in V:
        for w in(u,J@u):v-=w*(w@v)
    V.append(v/np.linalg.norm(v))
V=np.array(V).T;JV=J@V;cx=lambda m:V.T@m@V+1j*(JV.T@m@V)
com=lambda G,c:s.comb(G,np.array([c(m).ravel() for m in G]).T)
our=s.close(s.ten+[s.X[i] for i in(0,1,8)]);near=s.comb(G45,np.array([(m@s.Jm-s.Jm@m).ravel() for m in G45]).T)          # the sign kept in all three facts (the book), and its neighbour: in states only
def families(G):                                                       # sizes of the closed families of states under G
    C=[cx(m) for m in G];n=16;R=sum((lambda A:A.conj().T@A)(np.kron(c,np.eye(n))-np.kron(np.eye(n),c.T)) for c in C);w,v=np.linalg.eigh(R);Z=v[:,w<1e-8];h=(Z@(r.normal(size=Z.shape[1])+1j*r.normal(size=Z.shape[1]))).reshape(n,n);h=h+h.conj().T;e=np.linalg.eigvalsh(h);g=[1]
    for a,b in zip(e[:-1],e[1:]):
        if b-a<1e-7:g[-1]+=1
        else:g.append(1)
    return sorted(g)
def still(G):                                                          # how many states are left exactly alone by all of G
    return 16-np.linalg.matrix_rank(np.vstack([cx(m) for m in G]),tol=1e-8)
def rep(nm,G):
    f=families(G);d=f[0];print('   %-66s %2d changes | families %-28s| unused at best %.2f of 4 questions | states left exactly alone %d'%(nm,len(G),f,4-np.log2(d),still(G)));return len(G),d,still(G)
def leave(G,v,ray):                                                    # those of G that leave v alone, exactly or up to the common i
    M=np.array([m@v for m in G]).T
    if ray:u=J@v;M=M-np.outer(u,u@M)
    return s.comb(G,M)
def tries(G):
    c=-sum(k@k for k in s.span(s.col));w,v=np.linalg.eigh(c);z=v[:,w<1e-6];o=[x for x in r.normal(size=(30,32))]
    for k in range(120):H=sum(a*m for a,m in zip(r.normal(size=len(G)),G));w,v=np.linalg.eigh(V.T@H@J@V*0+ (lambda c:-1j*(c-c.conj().T)/2)(cx(H)));o+=[V@q.real+JV@q.imag for q in(v[:,0],v[:,-1])]
    for k in range(40):x=z@r.normal(size=z.shape[1]);o.append(x);o+=[p@x for p in s.P]
    return [x/np.linalg.norm(x) for x in o if np.linalg.norm(x)>1e-9]
if __name__=='__main__':
    print('1. all that could act, stirring as long as it likes');a=rep('all 45',G45);b=rep('those that keep the sign (assumptions 4 and 5)',our);rep('neighbour: those that keep the sign in states only',near)
    print('\n2. the most that leave all four questions unused (the best state lies in a family of one)')
    for nm,G in(('from those that keep the sign',our),('neighbour, sign in states only',near),('from all 45, without the sign',G45)):
        best={}
        for ray in(True,False):
            L=[leave(G,v,ray) for v in tries(G)];best[ray]=max(L,key=len)
        rep(nm+': first form',best[True]);rep(nm+': and "here or not here" as well',best[False])
    print('   "here or not here": a state that is half there and half not stays whole only if the changes leave it exactly alone. A turn of the i alone would tell the two halves apart')
    print('\n3. the second reviewer\'s rule, first form: there is a state made of the parts on which the change acts, and the result is again one of the parts')
    bas=np.eye(32);ok=sum(any(abs(abs(m@bas[k]).max()-np.linalg.norm(m@bas[k]))<1e-9 and np.linalg.norm(m@bas[k])>1e-9 for k in range(32)) for m in(s.X[a_]@s.X[b_] for a_,b_ in it.combinations(range(9),2)))
    pr=[s.X[a_]@s.X[b_] for a_,b_ in it.combinations(range(9),2)]+[J@s.X[a_] for a_ in range(9)];print('   of the 45, by their simplest members: %d of 36 products of two, %d of 9 others pass'%(ok,sum(any(np.linalg.norm(m@bas[k])>1e-9 and np.count_nonzero(abs(m@bas[k])>1e-9)==1 for k in range(32)) for m in pr[36:])))
    print('   its second form: 1. goes along with the i, 2. never turns something into nothing, 3. the result lies within the sixteen')
    Q=s.span(leave(our,max(tries(our),key=lambda v:len(leave(our,v,False))),False));nul=lambda m:np.linalg.svd(m,compute_uv=False)[-1]<1e-9
    print('   the nine changes: %d of 9 pass. The 45 in their simplest form: %d of 45 pass'%(sum(not nul(s.X[a_]) and abs(s.X[a_]@J-J@s.X[a_]).max()<1e-9 for a_ in range(9)),sum(not nul(m) and abs(m@J-J@m).max()<1e-9 for m in pr)))
    rn=[sum(x*m for x,m in zip(r.normal(size=len(Q)),Q)) for _ in range(300)];print('   the twelve: of 12 kinds %d pass, and of 300 mixtures of them %d. Each of them turns the unchanged state into nothing, so condition 2 throws out just the twelve'%(sum(not nul(m) for m in Q),sum(not nul(m) for m in rn)))
    print('   and condition 3 cuts nothing: a change of the sixteen always ends within the sixteen')
    print('   its third form, on the 15: there is a state v with T v = (a real number) x v. Such a T only turns, so the number can only be zero')
    w3=lambda G,H:s.comb(G,np.array([(m@h-h@m).ravel() for h in H for m in G]).reshape(len(H),len(G),-1).transpose(0,2,1).reshape(-1,len(G)))
    der=s.span([a_@b_-b_@a_ for a_ in our for b_ in our]);cen=w3(our,our);col=s.span(s.col);weak=w3(der,col);P=[s.P[0],s.P[1]] if len(s.P)>1 else [];half=lambda m:[abs(m@p).max()<1e-9 for p in P]
    tw=s.span(leave(our,max(tries(our),key=lambda v:len(leave(our,v,False))),False));wl=w3([m for m in s.span([a_@b_-b_@a_ for a_ in tw for b_ in tw])],col);wr=w3(weak,wl)
    for nm,G in(('color',col),('the weak force',wl),('its mirror, which the book leaves out',wr),('the one left over',cen)):print('      %-40s %d kinds, %d of them have such a state'%(nm,len(G),sum(nul(m) for m in G)))
    print('      so the three that it wants to throw out pass as well, each with a state of its own. Only ONE state for all of them gives the twelve, and that is assumption 6 again')
    c2=-sum(cx(m)@cx(m) for m in col);w,v=np.linalg.eigh(c2);Z=v[:,abs(w)<1e-8];n0=Z.shape[1];out_=lambda m:abs((np.eye(16)-Z@Z.conj().T)@cx(m)@Z).max()<1e-8
    print('   its fourth form: a change is kept if it does not lead out of the states without color, of which the neutral one is the only one');print('      states without color: %d of 16. Of the 15, %d do not lead out of them, the three of the mirrored weak force among them: %s'%(n0,sum(out_(m) for m in our),all(out_(m) for m in wr)))
    al=s.comb(our,np.array([np.concatenate([(cx(m)@Z).real.ravel(),(cx(m)@Z).imag.ravel()]) for m in our]).T);print('      if each of these %d has to stay exactly as it is: %d changes are left (color alone). If one of them: 12, and that is assumption 6'%(n0,len(al)))
