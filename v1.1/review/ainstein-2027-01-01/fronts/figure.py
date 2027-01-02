"""Static GitHub figure drawn directly from the intervention log."""
import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
matplotlib.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'grutfront','font.family':'DejaVu Sans','font.size':10})
with open('intervention.csv') as f: rows=list(csv.DictReader(f))
fig,ax=plt.subplots(figsize=(9.6,4.8))
fig.subplots_adjust(left=.09,right=.78,top=.79,bottom=.16)
fig.text(.085,.91,'Growth after changing the field at time 21.6',fontsize=16,weight='bold',color='#16334c')
fig.text(.085,.85,'Side 16   /   64³ grid   /   Seed 1   /   172.52 GeV   /   B = 200   /   Threshold 20',color='#455565')
for key,name,color,style,dy in [('normal','Unchanged','#144e84','-',.12),('remove_core','Core removed','#c2530b','--',-.13),('local_only','Cells uncoupled','#147768','-',0)]:
    data=[(float(r['t']),float(r['R'])) for r in rows if r['N']=='64' and r['mode']==key]
    x,y=zip(*data)
    ax.plot(x,y,style,c=color,lw=2.5)
    ax.text(34.25,y[-1]+dy,f'{name}  {y[-1]:.2f}',color=color,va='center',fontsize=10)
ax.set(xlim=(21.6,34.1),ylim=(0,4.25),xticks=range(22,35,2),yticks=range(5),xlabel='Simulation time',ylabel='Volume-equivalent radius')
ax.grid(axis='y',color='#d3dce5');ax.set_axisbelow(True)
for edge in ax.spines.values():edge.set_visible(False)
ax.tick_params(length=0,pad=6)
fig.savefig('growth.svg',metadata={'Date':None})
