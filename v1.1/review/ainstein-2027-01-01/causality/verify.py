import csv, itertools
from cone import *
def mode(d,m):
    r=np.arange(round(4/d)+1)*d
    t=np.arange(round(2/d)+1)*d
    k=3*np.pi/4
    b=np.zeros((len(t),6));b[:,0]=1;b[:,3]=m*m
    f=np.sin(k*r);f[-1]=0.
    out,u=integrate(r,t,b,np.zeros(4),f,0*f,0,0,len(r))
    return np.max(abs(u-np.cos(np.sqrt(k*k+m*m)*t[:,None])*f[None,:]))
for mass in (0,1.5):
    err=[mode(d,mass) for d in (.04,.02,.01,.005)]
    print('test mass',mass,'errors',err)
    if mass==0:assert max(err)<1e-10
    else:
        ratios=np.array(err[:-1])/err[1:]
        print('refinement ratios',ratios,'all above 3.95?',min(ratios)>3.95,'observed order',np.log2(ratios))
def read(name):
    with open(name+'.csv') as f:return list(csv.DictReader(f))
cone=read('cone')
assert len(cone)==8 and all(float(row['exterior'])==0 and float(row['inside'])>0 for row in cone)
for row in cone:
    if row['seed']=='1':
        assert float(row['cone3'])<=float(row['response3'])<=float(row['mark3'])
    else:assert float(row['t20'])<0
print('all 8 paired cone checks verified')
def summary(name):
    g=read(name)
    def group(row):return tuple(row[s] for s in ('N','seed','dt','eps','order'))
    with open(name+'_summary.csv','w') as f:
        wr=csv.writer(f,lineterminator='\n')
        wr.writerow('N seed dt eps order max_exterior max_buffer peak_delta max_changed_ext max_changed_buf max_changed final_base_R final_twin_R'.split())
        for k,rs in itertools.groupby(g,group):
            rows=list(rs)
            assert len(rows)==60
            mx=[max(float(z[s]) for z in rows) for s in ['exterior','buffer','dmax','changed_ext','changed_buf','changed']]
            R=[16/int(k[0])*(3*float(rows[-1][s])/(4*np.pi))**(1/3) for s in ('volume_cells','twin_cells')]
            wr.writerow([*k,*mx,*R])
            if float(k[3])==0:assert mx[2]==0
summary('twins')
summary('hard')
