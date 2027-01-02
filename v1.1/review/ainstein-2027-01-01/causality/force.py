"""Exploratory impulse sweep at a fixed station. Use no tuning of the profile."""
from cone import *
def sweep(job):
    d,B,mt,amp,seed=job
    r=np.arange(round(20/d)+1)*d
    e=np.arange(int(np.interp(36,times,eta)/d)+1)*d
    t=PchipInterpolator(eta,times)(e)
    b=background(t)
    c=np.r_[rare.hill(mt),.006/B**2]
    F,P=project(seed,r).T
    f,v=r*F,r*P/w.y(0)
    f[-1]=v[-1]=0
    idx=round(np.interp(20,times,eta)/d)
    try:
        out,U=integrate(r,t,b,c,f,v,idx,amp,round(3/d)+1)
    except ArithmeticError as ex:
        return [*job,'stop',ex.args[0][1]]+['']*6
    h3=abs(U[:,-1])*b[:,0]/3.
    def hit(mask):
        ix=np.flatnonzero(mask);return t[ix[0]] if len(ix) else -1
    return [*job,'ok',0,out[:,0].max(),hit(out[:,0]>=20),hit(h3>=20),h3.max(),out[-1,1],t[idx]]
def sweepbatch(name,jobs,n=5):
    with mp.get_context('fork').Pool(n) as pool,open(name+'.csv','w') as f:
        wr=csv.writer(f,lineterminator='\n');wr.writerow('dr B mt impulse seed status stopstep peak t20 mark3 max3 final_R kick_t'.split())
        for row in pool.imap(sweep,jobs):
            wr.writerow(row);f.flush()
if __name__=='__main__':
    jobs=[(d,200,172.52,a,1) for d in (.01,.005,.0025) for a in (-2,-1,0,1)]
    jobs+=[(.005,200,mt,a,s) for mt,s in [(172.10,1),(172.52,6)] for a in (-2,0,1)]
    sweepbatch('force',jobs)
