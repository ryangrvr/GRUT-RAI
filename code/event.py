"""Step 1 of v1.1/SAFE.md, the real event: the state of the grid before the collapse (k 1.45, seed 3), averaged round the highest places, and followed along the radius with a far finer spacing.   python event.py state [state ...]"""
import sys,numpy as np,rare as q
k=1.45;w=q.World(k,172.52);L=16.
for fn in sys.argv[1:]:
    b=open(fn,'rb').read();t,a,x,vx,y,N=np.frombuffer(b[:48],float);N=int(N);f=np.frombuffer(b[48:48+16*N**3],np.float32).reshape(N,N,N,4).astype(float);p=np.frombuffer(b[48+16*N**3:],np.float32).reshape(N,N,N,4).astype(float)
    A=np.sqrt((f**2).sum(-1));V=(f*p).sum(-1)/(a**3*y*np.maximum(A,1e-9));h=np.sqrt(y)*A;dx=L/N;c=np.arange(N)*dx
    print('beat %.1f: size %.2f, usual height %.3f, highest %.2f, places above 5: %d'%(t,a,np.sqrt((h**2).mean()),h.max(),(h>5).sum()));H=h.copy()
    for n in range(5):
        i=np.unravel_index(H.argmax(),H.shape);d=[np.minimum(abs(c-c[j]),L-abs(c-c[j])) for j in i];R=np.sqrt(d[0][:,None,None]**2+d[1][None,:,None]**2+d[2][None,None,:]**2);H[R<2]=0
        e=np.arange(0,8,dx*.9);rc=[];F=[];W=[]
        for lo,hi in zip(e[:-1],e[1:]):s=(R>=lo)&(R<hi);rc.append(R[s].mean());F.append(A[s].mean());W.append(V[s].mean())
        g=lambda r,z:np.interp(r,rc,z)*np.where(r<7.5,1,np.exp(-(r-7.5)**2));out=[]
        for dr in(.04,.01):
            r=(np.arange(int(16/dr))+.5)*dr;T,rows,_,_=w.go(g(r,F),g(r,W),dr,t0=t,T=t+40,bottom=300.,stop=1e9,mark=20.,loss=0.,nrow=2000);t_,a_,h0,Ed,eta=rows.T;j=np.where(Ed>0)[0];out.append('spacing %.2f: %s'%(dr,'pulled back, highest %.1f'%abs(h0).max() if not len(j) or Ed[-1]<1 else 'grows, edge from beat %.1f, radius %.1f at beat %.0f, speed %.2f of light'%(t_[j[0]],Ed[-1],t_[-1],np.polyfit(eta[-300:],Ed[-300:],1)[0])))
        m=rc[int(np.argmax(np.array(F)<F[0]/2))];yA=np.sqrt(y)*F[0];print('   place %d at %s: height %.2f, half of it at radius %.2f (%.1f at that size of the room) | %s'%(n+1,tuple(int(z) for z in i),h[i],m,m*a,' | '.join(out)),flush=True)
