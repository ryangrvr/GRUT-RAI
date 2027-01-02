"""Use the swing kernel unchanged. Tile only the Higgs data in the larger box."""
from test import *
from spectrum import perturb,modes
def job(args,draw=perturb):
    seed,kind,L,N,dt=args
    copies=L//16
    v=np.zeros((2,5,N,N,N+4))
    h0=initial(N//copies,16,seed,19.27)[0][:,:,:,:,2:-2]
    v[:,:4,:,: ,2:-2]=np.tile(h0,(1,1,copies,copies,copies))
    if kind!='zero':
        v[:,4,:,:,2:-2]=(-1 if kind=='minus' else 1)*draw(N,L,seed,depth=6 if kind=='earlier' else 5,proper=kind=='proper',cut=1. if kind=='narrow' else 2.)
    rms=np.sqrt((v[:,4,:,:,2:-2]**2).mean(axis=(1,2,3)))
    b=bg(dt,80)
    l=fit(172.52).copy();l[0]+=shift
    c=np.r_[eps,w.A,w.e,w.sm,l,1.,1.]
    h=run(v,b,c,float(L),4)
    t=np.arange(len(h))*dt
    lab=assess(t,h[:,0],h[:,1],h[-1,1]>=100)
    ix=np.flatnonzero(h[:,1]>=20)
    j=int(ix[0]) if len(ix) else len(h)-1
    return [*args,*rms,*lab,t[j],h[j,1],h[:j+1,2].max(),h[:j+1,3].max(),h[:,2].max(),h[:,3].max(),h[int(16/dt),1],h[int(20/dt),1]]
columns='seed kind L N dt rms_x rms_p'+outcome+' sample_t sample_h max_dx_to_sample max_dmass_to_sample max_dx_all max_dmass_all h16 h20'
def batch2(name,jobs,n=5):
    law(16);fit(172.52);bg(.025,80);kernel()
    for L,d in set((r[2],6 if r[1]=='earlier' else 5) for r in jobs):modes(L,d)
    with mp.get_context('fork').Pool(n) as pool:write(name,columns,pool.imap_unordered(job,jobs))
    with open(name+'.csv') as f:rows=list(csv.reader(f))[1:]
    write(name,columns,sorted(rows))
if __name__=='__main__':
    build()
    batch2('pairs',[(s,k,16,48,.025) for s in (6,1,7,2,3,4,5,8) for k in ('zero','plus','minus')])
    batch2('fine',[(s,k,16,n,d) for s in [1,7] for n,d in [(64,.025),(48,.0125)] for k in ('zero','plus','minus')])
    batch2('long',[(s,k,32,96,.025) for s in [1,7] for k in ('zero','plus','minus')],4)
    batch2('sensitivity',[(s,k,16,48,.025) for s in [1,7] for k in ('earlier','proper','narrow')])
