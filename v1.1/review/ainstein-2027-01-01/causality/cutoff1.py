"""Compare first arrivals with the feedback from already high sites removed."""
from cone import *
import sys
mode=sys.argv[1] if len(sys.argv)>1 else "cut1"
assert mode in ("cut1","latch")
cut=ct.CDLL(str(Path(__file__).resolve().parent/(mode+'.so'))).solve
cut.argtypes=lib.argtypes+[ct.c_double];cut.restype=ct.c_int
def test(d,seed=1):
    r=np.arange(round(20/d)+1)*d
    e=np.arange(int(np.interp(36,times,eta)/d)+1)*d
    t=PchipInterpolator(eta,times)(e)
    b=background(t); c=np.r_[rare.hill(172.52),.006/200**2]
    F,P=project(seed,r).T
    f,v=r*F,r*P/w.y(0)
    f[-1]=v[-1]=0
    save=round(4/d)+1;targets=r[1:save];arr=[];summary=[]
    for mark in [10000,20]:
        out=np.zeros((len(t),2));u=np.zeros((len(t),save))
        args=[np.ascontiguousarray(x,dtype=float) for x in [b,c,f,v,out,u]]
        ret=cut(len(r),len(t)-1,save,0,d,0.,*[x.ctypes.data for x in args],mark**2)
        stop=-ret-2 if ret<0 else ret-1 if ret>0 else len(t)
        assert stop>0
        u=u[:stop]
        high=abs(u[:,1:])*b[:stop,0:1]>=20*targets
        first=np.where(high.any(axis=0),high.argmax(axis=0),-1)
        arr.append(first)
        a=round(3/d)-1
        inner=(targets<=.75+1e-9)&(first>=0)
        # Any influence of threshold crossings inside this region must arrive no sooner.
        earliest=np.min(e[first[inner]]+3-targets[inner]) if inner.any() else np.nan
        possible=np.interp(earliest,eta,times) if inner.any() else -1
        summary.append([d,mark,ret,t[stop] if ret else -1,out[:stop,0].max(),out[:stop,1].max(),out[stop-1,1],t[first[a]] if first[a]>=0 else -1,possible,earliest-e[first[a]] if first[a]>=0 else -1])
        del u,args,high
    use=targets<=3+1.e-9
    mismatches=np.count_nonzero(arr[0][use]!=arr[1][use])
    records=[]
    for rad in (.25,.5,.75,1,1.5,2,2.5,3,3.25,3.5):
        j=round(rad/d)-1
        records.append([d,targets[j],*[t[u[j]] if u[j]>=0 else -1 for u in arr]])
    return [r+[use.sum(),mismatches] for r in summary],records
if __name__=='__main__':
    with mp.get_context('fork').Pool(4) as p,open(mode+'.csv','w') as f,open(mode+'_arrival.csv','w') as g:
        a=csv.writer(f,lineterminator='\n');b=csv.writer(g,lineterminator='\n')
        a.writerow('dr cutoff ret stop_t peak maxR finalR t3 earliest_from_inner conformal_lead nodes_to_3 first_disagreements'.split())
        b.writerow('dr r base_t cut_t'.split())
        for s,l in p.imap(test,[.02,.01,.005,.0025]):a.writerows(s);b.writerows(l);f.flush();g.flush()
