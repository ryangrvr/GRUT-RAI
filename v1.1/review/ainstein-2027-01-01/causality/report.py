"""Generate two data panels from the saved runs, retaining the control seed."""
import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
def rows(name):
    with open(name+'.csv') as f:
        return [{k:float(v) for k,v in r.items()} for r in csv.DictReader(f)]
base=[r for r in rows('seeds') if r['cutoff']==10000 and r['t3']>0]
stations=rows('stations')
assert len(base)==7 and len(stations)==10
assert all(r['first_disagreements']==0 and r['ret']==0 for r in rows('seeds')+rows('latch'))
assert all(r['t3']<r['earliest_from_inner'] for r in base)
print('Crossing seeds',len(base),'range of leads',min(r['earliest_from_inner']-r['t3'] for r in base),max(r['earliest_from_inner']-r['t3'] for r in base))
matplotlib.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'grut-cone','font.family':'DejaVu Sans','font.size':9.5})
fig,(ax,bx)=plt.subplots(1,2,figsize=(11.4,4.7))
fig.subplots_adjust(left=.07,right=.96,bottom=.20,top=.69,wspace=.27)
navy='#1b3955';teal='#007966';rust='#be4f13'
fig.text(.065,.915,'When does the field first reach 20 at radius 3?',size=16,color=navy,weight='bold')
fig.text(.065,.845,'Conditioned simulations   /   k = 1.13   /   172.52 GeV   /   Side 16   /   Inner radius 0.75',color=navy)
ax.set_title('Radial projection, spacing 0.005',loc='left',weight='bold',color=navy,pad=12)
for r in base:
    ax.plot([r['t3'],r['earliest_from_inner']],[r['seed']]*2,lw=2,c='#a1b4bf')
ax.scatter([r['t3'] for r in base],[r['seed'] for r in base],s=30,c=teal,label='Observed crossing',zorder=3)
ax.scatter([r['earliest_from_inner'] for r in base],[r['seed'] for r in base],s=34,marker='|',linewidths=2,c=rust,label='Earliest signal from an inner crossing',zorder=3)
ax.text(32.05,6,'No crossing through time 36',va='center',c=navy)
ax.set(yticks=range(1,9),ylabel='Seed',xlabel='Simulation time',ylim=(8.55,.45),xlim=(31.9,35.6))
bx.set_title('3D grid, seed 1, median of six probes',loc='left',weight='bold',color=navy,pad=12)
for mark,key,label,color,marker in [(10000,'median','Original',navy,'o'),(20,'median','Switch off after crossing',teal,'s'),(10000,'inner_bound','Inner signal bound',rust,'^')]:
    R=[r for r in stations if r['dt']==.02 and r['cut']==mark]
    bx.plot([r['N'] for r in R],[r[key] for r in R],marker=marker,color=color,label=label,lw=2,ms=5)
bx.set(xticks=[32,48,64,96],xticklabels=['32³','48³','64³','96³'],xlabel='Grid',ylabel='Simulation time',ylim=(29,33.35))
for a in (ax,bx):
    for spine in a.spines.values():spine.set_visible(False)
    a.grid(axis='x' if a==ax else 'y',color='#dbe2e6');a.set_axisbelow(True);a.tick_params(length=0,pad=5)
    a.legend(frameon=False,loc='upper center',bbox_to_anchor=(.5,-.20),ncol=2 if a==ax else 3,fontsize=8.3,handlelength=1.3,columnspacing=1)
fig.savefig('timing.svg',metadata={'Date':None})
