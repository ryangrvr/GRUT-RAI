"""Follow-up after the t=21.6 intervention. Prepare the surroundings before crossing."""
import recover as q
from recover import *
def evaluate(job):
    t0,d,R,seed,B,T=job
    q.grid=lambda d,T:(lambda g:(g[0],g[1],np.argmin(abs(g[1]-t0)),g[3]))(grid(d,T))
    r,rec=trial((seed,d,B,'trim',R,172.52,T))
    return [t0]+r
def collect(name,jobs,nw=5):
    for t,d,r,s,b,T in jobs:grid(d,T)
    with open(name+'.csv','w') as f,mp.get_context('fork').Pool(nw) as pool:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(['prep']+fields+'ret end restart start_h verdict first last peak late_min late_max final max_R final_R final_high_length global_peak'.split())
        for row in pool.imap(evaluate,jobs):out.writerow(row);f.flush()
if __name__=='__main__':
    jobs=[(t,d,r,1,200,80) for t in (21.,20.) for d in (.01,.005) for r in (.25,.35,.45,.55,.7,1.)]
    collect('before',jobs)
