"""Sensitivity controls only. Old 3D solver remains prescribed FLRW."""
import csv, multiprocessing as mp
import test,torus
def projected(n,L,seed,nu):
    assert L==16 and nu==19.27
    return torus.neutral(n,seed)
def case(job):
    seed,change=job
    test.initial=projected if change else torus.box.initial
    row=test.trial((seed,'full',48,.025,4,172.52,19.27))
    print(seed,change,row[7],row[17],flush=True)
    return [int(change),*row]
if __name__=='__main__':
    test.build()
    test.law(16);test.fit(172.52);test.bg(.025,80);test.kernel()
    with mp.get_context('fork').Pool(4) as pool,open('sensitivity.csv','w') as f:
        writer=csv.writer(f)
        writer.writerow(['projected',*test.header.split()])
        for row in pool.imap(case,[(s,b) for s in (6,1,2,3,4,5,7,8) for b in (False,True)]):
            writer.writerow(row);f.flush()
