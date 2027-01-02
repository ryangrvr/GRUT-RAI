"""Replay front tracking against the two pinned snapshots. See README."""
import numpy as np, ctypes as C, csv,sys,time,multiprocessing as mp
from pathlib import Path
from scipy.ndimage import label
from scipy.integrate import cumulative_trapezoid
from box import table,initial,law,w,rare
kernel=C.CDLL(str(Path(__file__).resolve().parent/'front.so')).evolve
kernel.argtypes=[C.c_int,C.c_double,C.c_int,C.c_double]+[C.c_void_p]*5+[C.c_double,C.c_int]
kernel.restype=C.c_int
fields='L N seed mt B dt order'.split()
result='code t20 first triple speed largest_R boundary split merge maxH maxJump last peakLocal'.split()
def trial(job):
    L,N,s,mt,B,dt,order=job
    u,err,_=initial(N,L,s,19.27)
    state=np.array(u,np.float32,order='C',copy=True); del u
    c=np.ascontiguousarray(rare.hill(mt))
    T=50; bg=table(N,L,dt,T); dx=L/N
    eta=cumulative_trapezoid(np.exp(-w.bg(np.arange(len(bg))*dt)[2]),dx=dt,initial=0)
    q=round(.2/dt);assert (len(bg)-1)%q==0
    out=np.empty(2*(q+1)+1)
    coord=(np.arange(N)-N//2)*dx
    rr=np.sqrt(coord[:,None,None]**2+coord[None,:,None]**2+coord[None,None,:]**2)
    last=None; first=triple=t20=-1; vmax=Rmax=peak=jump=0
    speed=0;split=merge=boundary=0;code='below'
    rows=[]
    for start in range(0,len(bg)-1,q):
        end=start+q;t=round(end*dt,6)
        stat=kernel(N,L,q,dt,bg[start:].ctypes.data,state[0].ctypes.data,state[1].ctypes.data,c.ctypes.data,out.ctypes.data,B,order)
        if stat or not np.isfinite(out).all() or not np.isfinite(state).all():
            code='invalid'; break
        tr=out[:-1].reshape(-1,2)
        peak=max(peak,tr[:,0].max());vmax=max(vmax,tr[:,1].max())
        if peak>=20 and t20<0:
            t20=round((start+np.argmax(tr[:,0]>=20))*dt,6)
            code='cross'
        if last is None and tr[-1,1]<20:continue
        h=np.fft.fftshift(np.sqrt(bg[end,0]*np.sum(state[0,:,:,:,2:-2]**2,axis=0)))
        labs,n=label(h>=20)
        sizes=np.bincount(labs.ravel(),minlength=n+1)
        if last is None:
            ids=np.unique(labs[rr<=2]);ids=ids[ids>0]
            if not len(ids):continue
            ident=ids[sizes[ids].argmax()]
        else:
            overlap=np.bincount(labs[last],minlength=n+1);overlap[0]=0
            if not overlap.max():
                code='lost';break
            if np.count_nonzero(overlap)>1:split+=1
            ident=overlap.argmax()
            if np.count_nonzero(np.unique(oldlabs[labs==ident]))>1:merge+=1
        mask=labs==ident
        last,oldlabs=mask,labs
        if any(np.any(np.take(mask,[0,N-1],axis=d)) for d in range(3)):
            code='boundary';boundary=1;break
        R=dx*(3*sizes[ident]/(4*np.pi))**(1/3);Rmax=max(Rmax,R)
        # Largest relative nearest-neighbor jump, a warning about unresolved structure.
        j=max(np.abs(np.diff(h,axis=d)).max() for d in range(3))/h[mask].max()
        jump=max(jump,j)
        rows.append([*job,t,eta[end],R,sizes[ident],h[mask].max(),j,rr[mask].max(),n])
        if R>=1 and first<0:first=t;r0=R;e0=eta[end]
        if first>=0 and R>=3*r0:
            triple=t;speed=(R-r0)/(eta[end]-e0);code='growth' if speed>.5 else 'slow';break
    return [*job,code,t20,first,triple,speed,Rmax,boundary,split,merge,vmax,jump,t,peak],rows
def batch(name,jobs,workers):
    for L in sorted(set(j[0] for j in jobs)):law(L)
    for L,N,s,mt,B,dt,o in jobs:table(N,L,dt,50)
    with open(name+'.csv','w') as file,open(name+'_trace.csv','w') as tf:
        def writer(f):return csv.writer(f,lineterminator='\n')
        out=writer(file);trace=writer(tf)
        out.writerow(fields+result);trace.writerow(fields+'t eta R cells height jump outer components'.split())
        with mp.get_context('fork').Pool(workers) as p:
            for row,rows in p.imap(trial,jobs):
                out.writerow(row);trace.writerows(rows);file.flush();tf.flush()
                print(*row,flush=True)
if __name__=='__main__':
    jobs=[(16,N,s,172.52,B,4/B,4) for B in (200,400) for N in (32,48) for s in (1,6)]
    jobs+=[(16,N,1,172.52,B,2/B,4) for N in (32,48) for B in (200,400)]
    batch('primary',jobs,6)
