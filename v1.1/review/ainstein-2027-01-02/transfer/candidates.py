from sim import *
@lru_cache(None)
def hill(mt):return rare.hill(mt).copy()
@lru_cache(None)
def native():return kernel()
def trial(job):
    N,L,s,mt,nu,dt,order,end=job
    v=initial(N,L,s,nu)[0].astype(np.float32)
    b=table(N,L,dt,end)
    out=np.zeros(2*len(b)+1);c=hill(mt)
    flag=native()(N,L,len(b)-1,dt,b.ctypes.data,v[0].ctypes.data,v[1].ctypes.data,c.ctypes.data,out.ctypes.data,100,order)
    assert flag in (0,-1) and np.isfinite(v).all() and np.isfinite(out).all()
    tr=out[:-1].reshape(-1,2)[:int(out[-1])+1]
    r=assess(np.arange(len(tr))*dt,tr[:,0],tr[:,1],flag)
    if end<80 and not flag:r[0]='screen'
    return [*job,*r]
columns='N L seed mt nu dt order horizon'+outcome
def listcases():
    with open('edge.csv') as f:return [(int(x['L']),int(x['seed']),float(x['mt']),float(x['nu'])) for x in csv.DictReader(f) if x['label']=='recovered']
def batch(name,jobs,workers=6):
    for n,l,s,m,nu,dt,o,T in jobs:law(l);hill(m);table(n,l,dt,T)
    with mp.get_context('fork').Pool(workers) as p:write(name,columns,p.imap_unordered(trial,jobs))
    with open(name+'.csv') as fp:rows=list(csv.reader(fp))[1:]
    write(name,columns,sorted(rows))
if __name__=='__main__':
    jobs=[(L*r,L,s,m,nu,.025,4,80) for r in [2,3] for L,s,m,nu in listcases()]
    batch('candidates',jobs)
