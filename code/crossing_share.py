"""The share of rule c without the luck of 400 points: the strip that is curved today against one step of the rule, averaged over e.   python crossing_share.py"""
import numpy as np
import crossing_heat as c
for k,T in((1.3,1e15),(1.13,None),(1.3,None),(1.6,None)):
    es=np.linspace(75,140,27);p=[]
    for e in es:
        n0,lo,hi=c.four(e,k,c.edge(e),T);m=np.cbrt(3*n0)-1;st=(m+1)*(m+2);p.append((lo-n0)/st)
    print('k %.2f heat %s: strip / step from %.3f (e=75) to %.3f (e=140) ; share without luck %.2f of 100 ; 400 points scatter by %.1f'%(k,T or 'V1',p[0],p[-1],100*(1-np.trapezoid(p,es)/65),100*np.sqrt(np.trapezoid([x*(1-x) for x in p],es)/65/400)),flush=True)
