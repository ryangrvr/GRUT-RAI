"""Test 1 of SWAP_TEST.md: break the doubling rule in a copy, delete what was stored from it, run the whole chain, and see which links fall.   python swap_test.py none|signs|neighbour"""
import sys,os,shutil,tempfile,subprocess,json,re,numpy as np
how=sys.argv[1];here=os.path.dirname(os.path.abspath(__file__));d=tempfile.mkdtemp();w=os.path.join(d,'c');shutil.copytree(here,w,ignore=shutil.ignore_patterns('__pycache__','*.pdf','*.png'));os.chdir(w)
def ed(f,a,b):
    t=open(f).read();assert t.count(a)==1,(f,a);open(f,'w').write(t.replace(a,b))
if how=='signs':                                                       # the signs of all products of two different things (not the one) by chance; order still matters as before; each thing times itself as before
    open('breaker.py','w').write('''import numpy as np
def sg(n,seed=11):
    r=np.random.default_rng(seed);G=np.ones((64,64),int)
    for i in range(1,64):
        for j in range(i+1,64):G[i,j]=G[j,i]=r.choice([-1,1])
    return G[:n,:n]
''')
    ed('islands_table.py','    return S\n','    from breaker import sg\n    return S*sg(len(S))\n')
    t=open('signed_tables.py').read();open('signed_tables.py','w').write(t.rstrip()+'\nfrom breaker import sg\nA8=A8*sg(8)[:,:,None]\n')
    ed('unfold.py','    return T,np.block','    from breaker import sg\n    T=T*sg(2*n)[:,:,None]\n    return T,np.block')
if how=='neighbour':                                                   # third look with the other sign
    ed('islands_table.py','T[m:,m:]=-(S.T*c[None])','T[m:,m:]=(1 if m==4 else -1)*(S.T*c[None])')
    ed('signed_tables.py','T[i,j]=np.r_[m(a,c)-m(C@d,b)','T[i,j]=np.r_[m(a,c)-(-1 if n==4 else 1)*m(C@d,b)')
    ed('unfold.py','m(a,c)+s*m(C@d,b)','m(a,c)+s*(-1 if n==4 else 1)*m(C@d,b)')
for j in('unfold','charges','second','islands','spin','places','mirror','one_theory','two_pairs','map','remember'):
    if os.path.exists(j+'.json'):os.remove(j+'.json')
env=dict(os.environ,OMP_NUM_THREADS='1');first={}
for p in('charges','second','islands','two_pairs','map','remember'):                     # those whose stored results others read
    try:r=subprocess.run([sys.executable,p+'.py'],capture_output=True,text=True,env=env,timeout=90);first[p]='runs' if r.returncode==0 else 'stops: '+(r.stderr.strip().split('\n') or [''])[-1][:90]
    except subprocess.TimeoutExpired:first[p]='no end within 90 s'
sys.path.insert(0,w);import whole as W
def run(p):
    try:r=subprocess.run([sys.executable,p.split()[0]+'.py']+p.split()[1:],capture_output=True,text=True,env=env,timeout=240);return r.stdout.replace('np.float64(','').replace(')])',']') if r.returncode==0 else '',r.returncode
    except subprocess.TimeoutExpired:return '',-9
ps=list(dict.fromkeys(p for _,_,c in W.L for x in c for p in W.norm(x)[0]));out={};stop=[]
for p in ps:
    o,c=run(p);out[p]=o
    if c:stop.append(p)
res=[(w_,bool(W.holds(out,c))) for w_,_,c in W.L if not w_.startswith('OPEN')]
print('how:',how,'| programs run first:',first,'| stopped:',stop)
for k,(w_,ok) in enumerate(res,1):print('%2d %-6s %s'%(k,'holds' if ok else 'FALLS',w_[:150]))
print('hold: %d of %d'%(sum(o for _,o in res),len(res)));shutil.rmtree(d)
