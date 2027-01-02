from focus import *
s=(Path(os.environ['PYTHONPATH'])/'lump.c').read_text()
a=s.index('double R=0;');b=s.index('(*got)++;',a)
s=s[:a]+'''double core=0;
 for(int i=0;i<n && (i+.5)*dr<=3;++i)core=fmax(core,sqrt(y)*fabs(F[i]));
 double*q=rows+5*(*got);q[0]=t;q[1]=a;q[2]=core;q[3]=hm;q[4]=sqrt(y)*F[0];'''+s[b:]
Path('observe.c').write_text(s)
subprocess.run('gcc -O3 -march=native -shared -fPIC -o observe.so observe.c -lm'.split(),check=True)
z=ctypes.CDLL(str(Path('observe.so').resolve()))
z.lump.argtypes=rare.C.lump.argtypes;z.lump.restype=ctypes.c_double
rare.C=z
@lru_cache(3)
def basis(L,K,dr):
    r=(np.arange(round(28/dr))+.5)*dr
    k=modes(L,K)[1]
    return np.sinc(np.outer(r,k)/np.pi)
def case(args):
    L,K,t,style,level,dr=args
    v,k,idx,cnt,amp=modes(L,K)
    d,response,sigma,lifted,krms,nbar=direction(L,K,t,style)
    nu=19.27 if level==0 else level/response
    f,p=(basis(L,K,dr)@(cnt[:,None]*d*amp*nu*np.sqrt(2/L**3))).T
    stop,a,*_=w.go(f,p/w.y(0),dr,T=80,wt=wt,bottom=0,stop=100,nrow=8000)
    assert np.isfinite(a).all()
    return [*args,nu,nu*response,sigma,lifted,krms,nbar,stop,*assess(a[:,0],a[:,2],a[:,3],stop>0)]
def batch(name,jobs):
    for L,K,t,s,_,_ in jobs:direction(L,K,t,s)
    with mp.get_context('fork').Pool(6) as pool:
        write(name,'L K target style level dr nu linear_h raw_sigma lifted_share krms mean_n stop'+outcome,pool.imap(case,jobs))
if __name__=='__main__':
    jobs=[(16,K,t,style,lev,.04) for K in (8,4,2) for t in (.25,.5,1.,2.,5.,10.,16.75,21.) for style in ('raw','occupied') for lev in (0,22)]
    batch('scan',jobs)
