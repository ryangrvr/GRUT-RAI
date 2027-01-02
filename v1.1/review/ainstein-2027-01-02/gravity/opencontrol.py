from sphere import w
import numpy as np, csv
wt=w.lost()
with open('open.csv','w') as stream:
    out=csv.writer(stream);out.writerow('nu dr cfl loss heat stop_time'.split())
    for dr,cfl in [(.04,.2),(.02,.2),(.02,.1)]:
        r=(np.arange(int(32/dr))+.5)*dr
        f,p,*_=w.path(580,1.5,r)
        for nu in (14.41,16.,19.27):
            for loss,heat in [(0,0),(.0125,0),(.0125,1)]:
                t=w.go(nu*f,nu*p,dr,cfl=cfl,stop=100,loss=loss,wt=wt if heat else None)[0]
                out.writerow([nu,dr,cfl,loss,heat,t]);stream.flush()
