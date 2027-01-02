import numpy as np,csv
from sphere import w
with open('bracket.csv','w') as f:
    out=csv.writer(f);out.writerow('dr cfl nu time1000'.split())
    for dr,cfl in [(.04,.4),(.02,.1)]:
        r=(np.arange(int(24/dr))+.5)*dr
        a,b,*_=w.path(580,1.5,r)
        for nu in [14.,14.41,14.6,14.8,15.,15.1,15.16,15.3,16.]:
            time=w.go(a*nu,b*nu,dr,loss=0,cfl=cfl)[0]
            out.writerow([dr,cfl,nu,time]);f.flush()
