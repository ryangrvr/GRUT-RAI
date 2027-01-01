"""Step 1 of v1.1/SAFE.md: does a lump that runs away grow, or is it pulled back?   python lump_grow.py"""
import numpy as np,rare as q
print('most likely lumps just above the least height, with a floor behind the hill. Edge = where h is 20')
for k,i,km in((1.13,320,2.),(1.45,500,2.)):
    w=q.World(k);n,S,k2,t=w.nu(i,km);print('k %.2f: least nu %.2f, runs away at beat %.1f'%(k,n,t))
    for bottom,dr,cfl in((200.,.01,.4),(200.,.005,.4),(200.,.01,.2),(400.,.01,.4)):
        r=(np.arange(int(20/dr))+.5)*dr;F,V,_,_=w.path(i,km,r);T,rows,_,_=w.go(1.03*n*F,1.03*n*V,dr,T=t+60,bottom=bottom,stop=1e9,mark=20.,cfl=cfl,nrow=3000)
        t_,a,h0,R,eta=rows.T;j=np.where(R>0)[0]
        if not len(j):print('   no edge');continue
        # first lasting edge
        brk=np.where(R==0)[0];j0=brk[-1]+1 if len(brk) and brk[-1]+1<len(R) else j[0];R0=R[j0+5] if j0+5<len(R) else R[-1];sp=np.gradient(R,eta);hit=np.where(R>3*max(R0,.3))[0];m=hit[0] if len(hit) else None
        print('   floor %3.0f dr %.3f step %.1f: edge lasts from beat %.1f at radius %.2f ; %s ; speed there %.2f of light, later %.2f ; at beat %.0f radius %.1f'%(bottom,dr,cfl,t_[j0],R0,'three times as large at beat %.1f'%t_[m] if m else 'never three times as large',sp[max(0,(m or 1)-30):(m or 1)+1].mean(),sp[-200:-20].mean(),t_[-1],R[-1]),flush=True)
