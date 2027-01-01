"""Step 5 of v1.1/SAFE.md: for a given weight of the top quark, up to which k is the whole world safe?   python safe_curve.py mt      warm = with the top quarks that the loss has made, warm at once"""
import sys,numpy as np,rare as q
mt=float(sys.argv[1]);al=float(sys.argv[2]) if len(sys.argv)>2 else .1180;N=lambda k:3.044+2.86/(6*k-1)**2
def expected(k,warm):
    w=q.World(k,mt,al=al);wt=w.lost() if warm else None;b=q.least(w,kmaxs=(1.5,2.),every=40,wt=wt);return 0. if not np.isfinite(b[0]) else q.count(b[0],b[4],q.ALL),b[0]
def edge(level,warm):
    lo,hi=.9,1.75
    if expected(hi,warm)[0]<level:return hi
    while hi-lo>.006:
        m=(lo+hi)/2
        if expected(m,warm)[0]<level:lo=m
        else:hi=m
    return (lo+hi)/2
a,b,c=edge(.05,True),edge(20.,True),edge(.05,False);print('mt %.2f al %.4f: safe up to k %.3f (neutrinos at least %.4f) ; deadly from %.3f ; without warm top quarks safe up to %.3f'%(mt,al,a,N(a),b,c),flush=True)
