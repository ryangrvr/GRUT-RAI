"""Fresh conditional seeds, unchanged exterior. Full outputs for both radial solvers."""
from alternative import case
from recover import *
def twin(seed):
    row,_=trial((seed,.01,200,'normal',0,172.52,80))
    check=case((seed,.02,0,0,200))
    return [seed,row[7],*row[11:18],row[19],*check[5:]]
if __name__=='__main__':
    grid(.01,80)
    with open('fresh.csv','w') as f,mp.get_context('fork').Pool(6) as pool:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('seed causal_stop causal_state first last peak late_min late_max final final_R fv_stop fv_state fv_first fv_last fv_peak fv_late_min fv_late_max fv_final fv_first_halfwidth fv_final_R fv_global_peak'.split())
        for row in pool.imap(twin,range(9,73)):out.writerow(row);f.flush()
