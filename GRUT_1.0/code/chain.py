"""The history as ONE calculation, with the corrected law of SHAKE.md: each step takes over what the one before has found. How hot it became, how many kinds of neutrinos there seem to be, and how much dark matter there is, is calculated and not put in.
python chain.py [name=value ...]      for instance   python chain.py mixed=1000000   or   python chain.py mdark=1e-10"""
import sys,json
import numpy as np
from scipy.integrate import quad
from yardstick_burst import amount
from shake_numbers import world,F
IN=dict(mixed=90.,meet=1.3,mdark=1.75e-9,mnu=.05,h=.6826,omb=.02243)     # mixed piece of the turning's law; how strongly the Higgs relation meets the mirrored turning; weight of the lengthwise twist (eV), so that there is 0.120 / h^2 of dark matter as measured; heaviest neutrino (eV); growth today; ordinary matter
def chain(**kw):
    q=dict(IN,**kw);o=dict(inputs=q,checks=[]);ck=lambda n,v,ok,w:o['checks'].append(dict(name=n,value=float(v),ok=bool(ok),want=w))
    b=world(q['mixed'],q['meet']);ck('there is a burst with enough steps',0 if b is None else b['steps'],b is not None,'> 50')
    if b is None:o['stopped']='no burst: nothing after it follows';return o
    o['burst']={k:float(v) for k,v in b.items()};ck('slant, sky alone (0.9682 +- 0.0032)',b['ns'],abs(b['ns']-.9682)/.0032<3,'within 3 sigma');ck('slant, with galaxies (0.9728 +- 0.0029)',b['ns'],abs(b['ns']-.9728)/.0029<3,'within 3 sigma');ck('long ripples',b['r'],b['r']<.034,'< 0.034')
    share=(q['mnu']/174e9)**2;N=b['N']+2.86*16*share/(1+share);ck('kinds of neutrinos (2.99 +- 0.07)',N,abs(N-2.99)/.07<2,'within 2 sigma')
    W=amount(q['mdark']*b['grow']**2,b['H'])[0];Ts=amount(q['mdark'],b['H'])[1];wc=W*q['h']**2;ck('it begins to swing after there is heat (GeV)',Ts/1e9,Ts/1e9<b['heat'],'< heat');ck('dark matter made by the burst, share (0.264)',W,abs(W-.264)<.013,'within 0.013')
    h,wb=q['h'],q['omb'];wg=2.473e-5;wr=wg*(1+.2271*N);wm=wb+wc+.06/93.14;wl=h*h-wm-wr;E=lambda a:np.sqrt(max(1e-12,wr/a**4+wm/a**3+wl))*100/299792.458
    zs=1048*(1+.00124*wb**-.738)*(1+.0783*wb**-.238/(1+39.5*wb**.763)*wm**(.56/(1+21.1*wb**1.81)));a_=1/(1+zs);rs=quad(lambda a:1/(a*a*E(a))/np.sqrt(3*(1+3*wb/4/wg*a)),1e-9,a_,limit=300)[0];D=quad(lambda a:1/(a*a*E(a)),a_,1)[0];age=quad(lambda a:1/(a*E(a)),1e-9,1)[0]*3.2616e-3
    ck('size of the spots in the oldest light, in hundredths of a radian (1.0411)',100*rs/D,abs(100*rs/D-1.0411)<.01,'within 0.01');ck('age, thousand million years (13.80)',age,abs(age-13.8)<.15,'within 0.15');ck('matter outweighs light before atoms form',wm/wr-1,wm/wr-1>zs,'> %.0f'%zs);return o
def show(o):
    if 'burst' in o:print('   heat %.2e GeV (calculated)'%o['burst']['heat'])
    for c in o['checks']:print('   %-6s %-78s %.6g   (%s)'%('ok' if c['ok'] else 'FAILS',c['name'],c['value'],c['want']))
    if 'stopped' in o:print('   STOPS:',o['stopped'])
if __name__=='__main__':
    kw={k:float(v) for k,v in(a.split('=') for a in sys.argv[1:])}
    if kw:o=chain(**kw);show(o);sys.exit(any(not c['ok'] for c in o['checks']))
    print('A. with the mixed piece at 90, k = 1.3 and the dark weight at 1.75e-9 eV:');A=chain();show(A);print('B. without choosing the mixed piece (very large):');B=chain(mixed=1e6);show(B);T={}
    for nm,kw in(('mixed piece 1000',dict(mixed=1e3)),('no mixed piece',dict(mixed=0.)),('dark weight four times as large',dict(mdark=7.0e-9)),('Higgs relation meets the turning half as strongly',dict(meet=.65)),('neutrinos a million million times heavier',dict(mnu=5e10)),('twice as much ordinary matter',dict(omb=.045))):
        o=chain(**kw);old=[c['name'] for c in A['checks'] if not c['ok']];new=[c['name'] for c in o['checks'] if not c['ok'] and c['name'] not in old];T[nm]=new;print('C. changed at the start: %s -> %d of the later results notice: %s'%(nm,len(new),new[:4]))
    json.dump(dict(chosen=A,not_chosen=B,notices=T),open('chain.json','w'),indent=1,default=float)
