"""Check time chunk boundaries, agreement before threshold with the previous solver, and grouped results."""
from measure import *
from box import trial as oldtrial
from intervention import step
def data(file):
    with open(file+'.csv') as f:return list(csv.DictReader(f))
N=32
x=initial(N,16,1,19.27)[0].astype(np.float32)
y=x.copy()
bg=table(N,16,.02,50)
c=np.ascontiguousarray(rare.hill(172.52))
step(x,bg,c,N,0,1100)
for i in range(0,1100,10):
    step(y,bg,c,N,i,i+10)
assert np.array_equal(x,y)
print('t=22 state identical for 110 x 10 steps and one 1100-step call')
w.c=c
v=initial(N,16,1,19.27)[0].astype(np.float32)
old=oldtrial((32,16,1,19.27,.02,32),True)
out=np.zeros(2*(1100+1)+1)
rc=kernel(N,16,1100,.02,bg.ctypes.data,v[0].ctypes.data,v[1].ctypes.data,c.ctypes.data,out.ctypes.data,1e12,4)
dif=np.max(abs(old-out[:-1].reshape(-1,2)[:len(old)]))
print("compare",rc,dif,old[-1],out[:-1].reshape(-1,2)[len(old)-1],np.argmax(out[:-1].reshape(-1,2)[:,0]>=20),len(old)-1)
assert rc==0 and np.argmax(out[:-1].reshape(-1,2)[:,0]>=20)==len(old)-1
print("single precision difference < 1e-5",dif<1e-5)
strict=C.CDLL(str(Path(__file__).resolve().parent/'front64.so')).evolve
strict.argtypes=kernel.argtypes;strict.restype=C.c_int
old64=oldtrial((32,16,1,19.27,.02,64),True)
v64=initial(32,16,1,19.27)[0]
rc=strict(N,16,1100,.02,bg.ctypes.data,v64[0].ctypes.data,v64[1].ctypes.data,c.ctypes.data,out.ctypes.data,1e12,4)
d64=np.max(abs(old64-out[:-1].reshape(-1,2)[:len(old64)]))
print("double precision max difference",d64)
assert rc==0 and d64<1e-9
# Independently follow the first event in double precision, checking the role of the integrator.
state=initial(N,16,1,19.27)[0]
r0=None
for i in range(0,2500,10):
    rc=strict(N,16,10,.02,bg[i:].ctypes.data,state[0].ctypes.data,state[1].ctypes.data,c.ctypes.data,out.ctypes.data,200.,4)
    assert not rc
    z=np.fft.fftshift(bg[i+10,0]*np.sum(state[0,:,:,:,2:-2]**2,axis=0))
    labs,n=label(z>=400)
    if labs[16,16,16]:
        r=.5*(3*np.sum(labs==labs[16,16,16])/(4*np.pi))**(1/3)
        if r>=1 and r0 is None:r0=r
        if r0 and r>=3*r0:break
print("strict double central component triple time",(i+10)*.02)
assert r0 and r>=3*r0
print('old vs new, negligible stabilizer, max difference to first crossing',dif)
runs=data('primary')+data('extend')+data('margin')
assert len(runs)==24
for key in ('primary','extend','margin'):
    runs=data(key); trace=data(key+'_trace')
    for d in runs:
        assert d['code'] not in ('invalid','boundary','lost')
        if d['code']!='growth':continue
        r=[u for u in trace if all(u[j]==d[j] for j in fields)]
        first=next(u for u in r if float(u['R'])>=1)
        triple=next(u for u in r if float(u['R'])>=3*float(first['R']))
        assert triple['t']==d['triple'] and first['t']==d['first']
        assert abs((float(triple['R'])-float(first['R']))/(float(triple['eta'])-float(first['eta']))-float(d['speed']))<1e-10
    print(key,'growth',sum(d['code']=='growth' for d in runs),'below',sum(d['code']=='below' for d in runs),'of',len(runs))
for N in (32,48,64):
    print('N',N,'at 34',[(d['mode'],round(float(d['R']),4)) for d in data('intervention') if d['N']==str(N) and d['t']=='34.0'])
