from verify import *
from rge import fit
print('close to threshold')
spread(16.75,1.2,2.,19.22)
for ts,p,km in [(17.,0.,1.5),(16.75,0.,2.),(16.75,1.2,2.)]:
    for mode in ('soft','hard','sqrt'):
        a=direction(ts,km,p,mode)
        r=bracket(a,22,.02,.2,.004)
        print('comparison',ts,p,km,mode,r,'peak proxy',rare.count(r[1],np.sum(K*K*abs(a)**2),rare.ALL))
print('sensitivity only. Direct three-loop running substituted for shifted quartic')
w.c=fit(172.10)
for ts,p,km in [(17.,0.,1.5),(16.75,1.2,2.)]:
    print('3L only',ts,p,km,bracket(direction(ts,km,p),22,.02,.2,.004))
