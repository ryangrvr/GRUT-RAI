"""Recompute the matched pair with stepwise traces, then check saved classifications."""
import csv
from collections import Counter
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import recover as q
def read(name):
    with open(name+'.csv') as f:return list(csv.DictReader(f))
def series(R):
    d=.005
    r,t,_,b=q.grid(d,80)
    i=np.argmin(abs(t-21))
    f,v=q.draw(1,d,80)
    c=np.r_[q.hill(172.52),.006/200**2]
    out=np.zeros((len(t),5))
    code=q.so(len(r),len(t)-1,0,i,d,0.,b.ctypes.data,c.ctypes.data,f.ctypes.data,v.ctypes.data,out.ctypes.data,None,R,0)
    assert code==0
    M=out[:,2]
    row,=[a for a in read('before') if tuple(float(a[k]) for k in ('prep','dr','edge'))==(21,d,R)]
    assert q.report(t,M)[0]==row['verdict']
    np.testing.assert_allclose(q.report(t,M)[1:], [float(row[k]) for k in 'first last peak late_min late_max final'.split()])
    return t[i:],M[i:]
def plot():
    t,x=series(.45);u,y=series(.55)
    assert np.array_equal(t,u)
    sel=t<=26
    np.savetxt('pair.csv',np.column_stack([t,x,y])[sel],delimiter=',',header='time,core045,core055',comments='')
    plt.rcParams.update({'font.size':11,'svg.fonttype':'none','svg.hashsalt':'grut','text.color':'#192e47','axes.labelcolor':'#192e47','xtick.color':'#31465c','ytick.color':'#31465c'})
    fig,ax=plt.subplots(1,2,figsize=(10.8,4.7),gridspec_kw={'width_ratios':[1.7,1]},sharey=True)
    fig.subplots_adjust(left=.091,bottom=.195,right=.975,top=.735,wspace=.10)
    fig.text(.03,.909,'Two prepared patches cross together, then diverge',fontsize=18,weight='bold')
    fig.text(.03,.835,'Radial simulation   /   Seed 1   /   Outer taper radius in comoving units',fontsize=11)
    for a in ax:
        a.set_yscale('log')
        a.set_ylim(.02,600)
        a.set_yticks([.1,1,10,20,100],['0.1','1','10','20','100'])
        a.minorticks_off()
        a.grid(axis='y',color='#e4e9ee')
        a.axhline(20,ls='--',lw=1,color='#64748b')
        a.spines[:].set_visible(False)
        a.tick_params(length=0,pad=6)
        for h,col in [(y,'#aa460d'),(x,'#007973')]:
            a.plot(t,h,color=col,lw=1.8)
        a.set_xlabel('Simulation time',labelpad=9)
    ax[0].set_xlim(21,26);ax[1].set_xlim(60,80)
    ax[0].set_ylabel('Maximum |h| within radius 3',labelpad=9)
    ax[0].text(23.3,355,'R = 0.55',color='#aa460d',weight='bold')
    ax[0].text(24,1.1,'R = 0.45',color='#007973',weight='bold')
    ax[0].text(23.3,26,'Crossing threshold',color='#516176',fontsize=10)
    ax[1].text(62,45,'Stays above 213',color='#aa460d',weight='bold')
    ax[1].text(62,1.7,'Stays below 0.88',color='#007973',weight='bold')
    fig.savefig('outcomes.svg',metadata={'Date':None})
    fig.savefig('preview.png',dpi=100)
if __name__=='__main__':
    plot()
    fresh=read('fresh'); full=read('unedited')
    assert [int(a['seed']) for a in fresh]==[int(a['seed']) for a in full]==list(range(9,73))
    print('Radial pairs',Counter((a['causal_state'],a['fv_state']) for a in fresh))
    print('Refined radial vs 3D',Counter((a['radial'],a['verdict']) for a in full))
    print('3D N=48',[(a['seed'],a['verdict']) for a in read('unedited48')])
