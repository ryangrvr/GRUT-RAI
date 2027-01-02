"""Numerical association between rounded envelope assumptions and sampled solver inputs."""
import json
from focus import *
def get(row):
    t=row['t']
    x,v,N=w.bg(t);b=np.sqrt(2/3)*(x+w.x0);a=np.exp(N)
    H=np.sqrt((v*v/2+w.A*(np.sinh(b)-w.e)**2)/3)
    return [row['id'],t,a,H,int(np.ceil(a*10000)),int(np.ceil(H*100000))]
if __name__=='__main__':
    assert np.max(wt)<.151
    assert w.c[0]<-.00436 and w.c[1]<-.000756 and 0<w.c[2]<.000056
    write('envelope','id t a H a_up_1e4 H_up_1e5',map(get,map(json.loads,open('patches.jsonl'))))
