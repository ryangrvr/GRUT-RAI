"""Unedited four-component runs on exactly the same initial draws as fresh.py."""
from cubes import *
def run(job):
    N,seed=job
    v=init(N,.02,seed)
    tr=evolve(v,table(N,16,.02,80),0,4000,N,16,.02)
    t=np.arange(4001)*.02
    return [N,seed,labels[seed],*report(t,tr[:,0]),tr[:,1].max()]
if __name__=='__main__':
    with open('fresh.csv') as f:labels={int(r['seed']):r['causal_state'] for r in csv.DictReader(f)}
    with open('refined.csv') as f:labels.update({int(r['seed']):r['verdict'] for r in csv.DictReader(f)})
    law(16);hill(172.52)
    for n in [32,48]:table(n,16,.02,80)
    with mp.get_context('fork').Pool(6) as p:
        header='N seed radial verdict first last peak late_min late_max final global_peak'
        save('unedited',header,p.imap(run,[(32,s) for s in labels]))
        with open('unedited.csv') as f:
            extra={int(r['seed']) for r in csv.DictReader(f) if r['radial']!=r['verdict'] or r['verdict']=='recovered'}
        save('unedited48',header,p.imap(run,[(48,s) for s in sorted(extra|{9,17,42})]))
