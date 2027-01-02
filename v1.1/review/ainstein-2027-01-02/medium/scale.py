from response import run
k=1.13
e=90.
R=3.3e13/2.435e18
c=(1+e*e)/(12*R*R)
s=k*e/(2*c)
delta=c*s*s
if __name__=='__main__':
    print('Branch approximation c,s,cs^2 and ratio',c,s,delta,.006/delta,flush=True)
    print('Rounded book table cs^2',3.4e12*(1.8e-11)**2,flush=True)
    jobs=[(i,t,m,d,48,.025,80,64) for i in (1,7) for t,m,d in [('base',0,0),('wave',1,delta),('bare',1,delta),('frozen',0,delta)]]
    jobs += [(i,t,m,d,48,.0125,140,64) for i in (1,7) for t,m,d in [('wave',.25,.006),('wave',1,.012)]]
    run('scale',jobs)
