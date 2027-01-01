"""The four cases of the proof in v1.1/TWELVE.md, each with states drawn by chance: how many of the 15 changes leave such a state exactly as it is?   python twelve_proof.py"""
import io,contextlib,numpy as np
with contextlib.redirect_stdout(io.StringIO()):import bridge_capacity as b
s=b.s;r=np.random.default_rng(1);cx=b.cx;col=s.span(s.col);w,v=np.linalg.eigh(-sum(cx(m)@cx(m) for m in col));Z=v[:,w<1e-8];Q=v[:,w>1e-8]
com=lambda G,H:s.comb(G,np.concatenate([np.array([(m@h-h@m).ravel() for m in G]).T for h in H]))
semi=s.span([x@y-y@x for x in b.our for y in b.our]);weak=com(semi,col);tw=s.span(b.leave(b.our,max(b.tries(b.our),key=lambda q:len(b.leave(b.our,q,False))),False));L=com(s.span([x@y-y@x for x in tw for y in tw]),col);Rr=com(weak,L)
part=lambda G,P:(lambda M:np.linalg.eigh(M))(P.conj().T@(-sum(cx(m)@cx(m) for m in G))@P)
def halves(P):w,v=part(L,P);return P@v[:,w>1e-8],P@v[:,w<1e-8]
lL,lR=halves(Z);qL,qR=halves(Q);rn=lambda n:r.normal(size=n)+1j*r.normal(size=n);back=lambda c:b.V@c.real+b.JV@c.imag;cnt=lambda c:len(b.leave(b.our,back(c/np.linalg.norm(c)),False))
def simple(P,G):                                                       # a quark state with one color and one direction only: an extreme one under color and the weak force together
    H=sum(x*m for x,m in zip(r.normal(size=len(col)+3),col+G));w,v=np.linalg.eigh(-1j*P.conj().T@cx(H)@P);return P@v[:,-1]
print('sizes: colorless left %d, right %d ; colored left %d, right %d'%(lL.shape[1],lR.shape[1],qL.shape[1],qR.shape[1]))
T=lambda f,n=200:sorted({cnt(f()) for _ in range(n)},reverse=True)
print('1. one colorless pair alone            :',T(lambda:lR@rn(2)),T(lambda:lL@rn(2)))
print('2. both colorless pairs                :',T(lambda:lR@rn(2)+lL@rn(2)))
print('3. something colored, simplest kind    :',T(lambda:simple(qL,L)),T(lambda:simple(qR,Rr)))
print('   something colored, by chance        :',T(lambda:qL@rn(6)),T(lambda:qR@rn(6)))
print('   colored and colorless together      :',T(lambda:simple(qL,L)+lR@rn(2)),T(lambda:simple(qL,L)+lL@rn(2)),T(lambda:b.V.T@np.zeros(32)+qL@rn(6)+qR@rn(6)+lL@rn(2)+lR@rn(2)))
