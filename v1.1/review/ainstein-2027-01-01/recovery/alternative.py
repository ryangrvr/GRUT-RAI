"""Cross-check with the original radial finite volume formulation. One continuous evolution."""
from recover import *
s=(Path(__import__('os').environ['PYTHONPATH'])/'lump.c').read_text()
# Warm is unused for these comparisons. Pass outer fraction in warm and cutoff in mark.
s=s.replace('double run=-1;', 'double run=-1; int prepared=0;')
s=s.replace('double cm=.5*sm*', '''if(!prepared && t>=21.6-1.e-9){
 prepared=1;
 if(mark>0)for(int i=0;i<n;i++){
 double r=(i+.5)*dr;
 if(r>mark*.5){
 double a=r>=mark?0:.5+.5*cos(3.141592653589793*(2*r/mark-1));
 a=warm+(1-warm)*a;
 F[i]*=a;P[i]*=a;
 }
 }
}
double cm=.5*sm*''')
s=s.replace('T2=(warm+','T2=(0+')
s=s.replace('if(t>=next&&','''if(!prepared&&t+dt>21.6)dt=21.6-t;
 if(t>=next&&''')
a=s.index('double R=0;');b=s.index('(*got)++;',a)
s=s[:a]+'''double rhalf=0,core=0,R=0;
 for(int i=0;i<n;i++){
 double r=(i+.5)*dr,h=sqrt(y)*fabs(F[i]);
 if(r<=3)core=fmax(core,h);
 if(h>=20)R=r;
 if(r<=3 && h>=hm*.5)rhalf=r;
 }
 double*q=rows+5*(*got);q[0]=t;q[1]=rhalf;q[2]=core;q[3]=R;q[4]=hm;'''+s[b:]
import subprocess
Path('finite.c').write_text(s)
subprocess.run(['gcc','-O3','-march=native','-shared','-fPIC','-o','finite.so','finite.c','-lm'],check=True)
z=ct.CDLL(str(Path('finite.so').resolve()))
z.lump.argtypes=rare.C.lump.argtypes;z.lump.restype=ct.c_double
rare.C=z
w.c=hill(172.52)
def case(job):
    seed,d,edge,residual,B=job
    r=(np.arange(round(28/d))+.5)*d
    F,P=project(seed,r).T
    stop,q,*_=w.go(F,P/w.y(0),d,T=80,nrow=4000,wt=wt,mark=edge,warm=residual,bottom=B,stop=4000.)
    t=q[:,0];peak=q[:,2]; crossings=np.flatnonzero(peak>=20)
    i=crossings[0] if len(crossings) else -1
    return [*job,stop,*report(t,peak,stop>0),q[i,1] if i>=0 else -1,q[-1,3],q[:,4].max()]
if __name__=='__main__':
    jobs=[(1,d,r,0,200) for d in (.02,.01,.005) for r in (.25,.27,.3,.33,.5)]
    jobs+=[(1,.01,.25,r,200) for r in (.10,.25,.5,.75,1.)]
    jobs+=[(s,.01,0,0,200) for s in range(1,9)]
    jobs+=[(1,.01,.25,0,0),(1,.01,.5,0,0)]
    with open('finite.csv','w') as f,mp.get_context('fork').Pool(5) as pool:
        a=csv.writer(f,lineterminator='\n');a.writerow('seed dr edge exterior B stop verdict first last peak late_min late_max final first_half_width final_R global_peak'.split())
        for row in pool.imap(case,jobs):a.writerow(row);f.flush()
