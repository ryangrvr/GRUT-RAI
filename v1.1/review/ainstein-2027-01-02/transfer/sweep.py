"""Fix nu=19.27 and the low-band conditional procedure. Update the background, heat and phases at every k."""
from edge import *
import box
from candidates import trial,columns
M=(172.52,172.10,171.9,171.85,171.8,171.75,171.7,171.65,171.6)
def change(k):
    box.w=rare.World(k,172.52)
    box.wt=box.w.lost()
    law.cache_clear();table.cache_clear();projected.cache_clear()
    return box.w
def scan(k):
    W=change(k)
    rows=[]
    for s in (0,1,4,6):
        f,p,a,b=projected(16,s,.04)
        for mt in M:
            W.c=hill(mt)
            stop,u,*_=W.go(f+19.27*a,(p+19.27*b)/W.y(0),.04,T=80,wt=box.wt,bottom=0,stop=100,nrow=8000)
            assert np.isfinite(u).all()
            rows.append([k,s,mt,stop,*assess(u[:,0],u[:,2],u[:,3],stop>0)])
    return rows
def full(job):
    k,N,s,mt,d,o=job
    change(k)
    return [k,*trial((N,16,s,mt,19.27,d,o,80))]
def runfull(name,jobs,n=6):
    with mp.get_context('fork').Pool(n) as p:
        write(name,'k '+columns,p.imap_unordered(full,jobs))
    with open(name+'.csv') as f:rows=list(csv.reader(f))[1:]
    write(name,'k '+columns,sorted(rows))
if __name__=='__main__':
    for m in M:hill(m)
    with mp.get_context('fork').Pool(7) as p:
        write('sweep','k seed mt stop'+outcome,(row for rows in p.imap(scan,[j/100 for j in range(113,161)]) for row in rows))
