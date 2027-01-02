"""Post-plan heat treatments and bracket tests on fresh unmodified initial profiles."""
from recover import *
import recover
initial_grid=grid
def customgrid(d,T):
    r,t,i,b=initial_grid(d,T)
    old=wt[(t/.25).astype(int)];b=b.copy()
    # Alternative equilibrium degrees of freedom, or delayed transfer of the SAME comoving energy.
    if treatment=='distributed': heat=old*np.sqrt(10.5/106.75)
    elif treatment=='delay':
        a=wt**2
        step=1-np.exp(-.25/3)
        y=0.;curve=[]
        for E in a:
            y+=step*(E-y)
            curve.append(np.sqrt(y))
        heat=np.array(curve)[(t/.25).astype(int)]
    elif treatment=='none': heat=0*old
    else:heat=old
    b[:,3]+=heat-old
    return r,t,i,b
def evaluate(job):
    global treatment
    treatment,seed,d,mode,edge,B,mt,T=job
    recover.grid=customgrid
    row,rec=trial((seed,d,B,mode,edge,mt,T))
    return [treatment]+row
if __name__=='__main__':
    jobs=[(m,s,.01,'normal',0,200,172.52,80) for s in range(1,9) for m in ('none','distributed','delay')]
    jobs+=[('base',1,d,'trim',a,200,172.52,80) for d in (.01,.005) for a in (.27,.30,.33,.36,.39,.42,.45)]
    jobs+=[('base',1,.005,'trim',a,B,172.52,100) for B in (100,200,400) for a in (.25,.5)]
    jobs+=[('base',6,.005,m,0,200,172.52,80) for m in ('normal','early')]
    for _,s,d,m,r,B,mt,T in jobs:initial_grid(d,T)
    with open('sensitivity.csv','w') as f,mp.get_context('fork').Pool(5) as pool:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(['treatment']+fields+'ret end restart start_h verdict first last peak late_min late_max final max_R final_R final_high_length global_peak'.split())
        for row in pool.imap(evaluate,jobs):
            out.writerow(row);f.flush()
