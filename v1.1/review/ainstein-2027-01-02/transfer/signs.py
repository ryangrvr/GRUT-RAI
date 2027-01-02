from sweep import change
from focus import *
import box
def forces(r):
    dt=float(r['dt']);N=int(r['N']);L=int(r['L']);s=int(r['seed'])
    h=float(r['peak']);t=float(r['peak_t'])
    a=box.table(N,L,dt,80)[round(t/dt)]
    local=-a[3]/a[2]-h*h*np.polynomial.polynomial.polyval(.5*np.log(h*h+1e-6),rare.hill(171.6))
    return [N,L,s,dt,r['order'],h,t,local]
def check(r):
    s=int(r['seed']);t=float(r['time']);h=float(r['core'])
    b=box.table(48,16,.025,140)[round(t/.025)]
    c=rare.hill(171.6)
    return [s,t,h,-b[3]/b[2]-h*h*np.polynomial.polynomial.polyval(.5*np.log(h*h+1e-6),c)]
if __name__=='__main__':
    change(1.48)
    rare.hill=lru_cache(None)(rare.hill)
    with open('cluster.csv') as fp:
        write('atpeak','N L seed dt order h t local_at_peak',(forces(r) for r in csv.DictReader(fp) if r['label']=='recovered'))
    with open('histories.csv') as fp:
        write('signs','seed t h local',(check(r) for r in csv.DictReader(fp) if r['mode']=='full' and float(r['core'])>=20))
