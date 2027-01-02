"""Held-out draws of the same conditional law, plus control continuations."""
from sweep import change
from sim import *
from candidates import native,hill
from box import initial
import box
def inspect(job):
    N,L,s,mt,dt,order=job
    W=box.w
    v=initial(N,L,s,19.27)[0].astype(np.float32)
    b=table(N,L,dt,80);c=hill(mt);ev=native()
    def step(i,j,guard):
        out=np.zeros(2*(j-i+1)+1)
        flag=ev(N,L,j-i,dt,b[i:].ctypes.data,v[0].ctypes.data,v[1].ctypes.data,c.ctypes.data,out.ctypes.data,guard,order)
        assert flag in (0,-1) and np.isfinite(v).all() and np.isfinite(out).all()
        return out[:-1].reshape(-1,2)[:int(out[-1])+1],flag
    tr,flag=step(0,len(b)-1,20)
    j=len(tr)-1
    if not flag:return [*job,*assess(np.arange(len(tr))*dt,tr[:,0],tr[:,1],0),*([-1]*12)]
    info,unit,ix=diag(v,L,b[j],c,order)
    U=v[0,:,ix[0],ix[1],ix[2]+2].astype(float)
    P=v[1,:,ix[0],ix[1],ix[2]+2].astype(float)
    zero=U.copy();zp=P.copy()
    def isolate(U,P):
        hs=[]
        for k in range(j,len(b)):
            y,_,z,m,lim,damp,kick,drift=b[k]
            h2=y*(U@U);hs.append(h2**.5)
            if h2>=10000:break
            dam=damp if h2<lim else 1.
            lam=np.polynomial.polynomial.polyval(.5*np.log(h2+1e-6),c)
            P=dam*P-(1+dam)*.5*kick*(m+z*lam*h2)*U
            U=U+drift*P
        return max(hs),hs[-1],(j+len(hs)-1)*dt
    branch=isolate(zero,zp)
    more,flag=step(j,len(b)-1,100)
    tr=np.vstack((tr[:-1],more))
    t=j*dt;drive=-W.cm(t)/W.y(t);heat=-box.wt[int(t/.25+1e-9)]/np.exp(2*W.bg(t)[2])
    return [*job,*assess(np.arange(len(tr))*dt,tr[:,0],tr[:,1],flag),info[0],info[1],info[2],drive,heat,info[3]-drive-heat,info[3],info[4],info[6],*branch]
extra=' hit_h inward above2 drive heat self local ratio power_share isolated_peak isolated_last isolated_end'
def run(name,jobs,k=1.48):
    change(k)
    for N,L,s,m,d,o in jobs:table(N,L,d,80);hill(m);law(L)
    h='N L seed mt dt order'+outcome+extra
    with mp.get_context('fork').Pool(6) as p:write(name,h,p.imap_unordered(inspect,jobs))
    with open(name+'.csv') as fp:rows=list(csv.reader(fp))[1:]
    write(name,h,sorted(rows))
if __name__=='__main__':
    jobs=[(48,16,s,m,.025,4) for m in (171.60,172.52) for s in range(81,89)]
    jobs+=[(N,L,s,171.60,d,o) for N,L,d,o in [(64,16,.025,4),(96,16,.025,4),(48,16,.0125,4),(64,16,.025,2),(72,24,.025,4)] for s in [81,82]]
    run('cluster',jobs)
