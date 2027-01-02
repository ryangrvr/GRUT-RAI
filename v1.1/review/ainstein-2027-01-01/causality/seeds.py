"""Exploratory generalization to all eight prior conditional seeds. Uses the permanent local switch."""
import sys
sys.argv=[sys.argv[0],'latch']
from cutoff1 import test,mp,csv
def task(seed):
    rows,_=test(.005,seed)
    return [[seed]+row for row in rows]
if __name__=='__main__':
    with mp.get_context('fork').Pool(4) as p,open('seeds.csv','w') as f:
        a=csv.writer(f,lineterminator='\n')
        a.writerow('seed dr cutoff ret stop_t peak maxR finalR t3 earliest_from_inner conformal_lead nodes_to_3 first_disagreements'.split())
        for rows in p.imap(task,range(1,9)):a.writerows(rows);f.flush()
