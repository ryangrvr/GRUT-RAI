"""Check the two reversals with friction using a smaller grid and step."""
from sphere import w,np,csv
wt=w.lost()
with open('refine.csv','w') as f:
    out=csv.writer(f);out.writerow('dr cfl loss heat nu time1000'.split())
    for dr,cfl in [(.02,.1),(.01,.05)]:
        r=(np.arange(int(24/dr))+.5)*dr
        a,b,*_=w.path(580,1.5,r)
        for heat,nus in [(0,[15.,15.6,15.7,16.]),(1,[15.,16.1,16.2,16.5])]:
            for nu in nus:
                time=w.go(a*nu,b*nu,dr,loss=.0125,cfl=cfl,wt=wt if heat else None)[0]
                out.writerow([dr,cfl,.0125,heat,nu,time]);f.flush()
