"""Selected earlier side-24 seeds with a lighter top input."""
from cubes import *
def run(job):
    N,s=job
    v=initial(N,24,s,19.27)[0].astype(np.float32)
    tr=evolve(v,table(N,24,.02,80),0,4000,N,24,.02,mt=172.10)
    t=np.arange(4001)*.02
    return [N,s,172.10,*report(t,tr[:,0]),tr[:,1].max(),tr[t<=60,0].max()]
if __name__=='__main__':
    law(24)
    hill(172.10)
    for N in (48,72):table(N,24,.02,80)
    with mp.get_context('fork').Pool(6) as p:
        save('transfer','N seed mt verdict first last peak late_min late_max final global_peak peak_to60',p.imap(run,[(N,s) for N in (48,72) for s in range(1,9)]))
