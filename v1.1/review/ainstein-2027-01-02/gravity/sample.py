"""Post-hoc grid on the same path. Do not infer an exhaustive threshold."""
from sphere import w,np,csv
wt=w.lost()
with open('sample.csv','w') as f:
    out=csv.writer(f);out.writerow('dr cfl loss heat nu time1000'.split())
    dr=.04
    r=(np.arange(int(24/dr))+.5)*dr
    a,b,*_=w.path(580,1.5,r)
    for loss,heat in [(0,0),(.0125,0),(.0125,1)]:
        for j in range(120,181):
            nu=j/10
            time=w.go(a*nu,b*nu,dr,loss=loss,cfl=.4,wt=wt if heat else None)[0]
            out.writerow([dr,.4,loss,heat,nu,time]);f.flush()
