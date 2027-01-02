import csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
def rows(n):
    with open(n+'.csv') as f:return list(csv.DictReader(f))
ink='#1a3047';warm='#b7551b';cool='#087a71';slate='#526477'
plt.rcParams.update({'font.size':11,'svg.fonttype':'none','svg.hashsalt':'patch','text.color':ink,'axes.labelcolor':ink,'xtick.color':slate,'ytick.color':slate})
fig,(a,b)=plt.subplots(1,2,figsize=(11.7,5.25),gridspec_kw={'width_ratios':[1.35,1]})
fig.subplots_adjust(left=.081,right=.974,bottom=.19,top=.72,wspace=.43)
fig.text(.04,.91,'The same crossing can have different outcomes',fontsize=20,weight='bold')
fig.text(.04,.833,'Four scalar components   /   k = 1.48   /   side 16   /   original wave cutoff 2   /   selected amplitude 19.27',fontsize=11,color=slate)
for ax in a,b:
    ax.spines[:].set_visible(False);ax.set_axisbelow(True)
    ax.tick_params(length=0,pad=6)
a.set_title('After the first hit in seed 81',loc='left',weight='bold',fontsize=13,pad=14)
a.grid(axis='y',color='#e5e9ed');a.set_ylim(0,105);a.set_xlim(16,27)
a.set_xticks([16,18,20,22,24,26]);a.set_ylabel('Peak field inside radius 3');a.set_xlabel('Simulation time',labelpad=7)
a.axhline(20,color=slate,lw=1,ls='--')
for mode,c in [('no_drive',warm),('full',cool)]:
    dat=[(float(r['time']),float(r['core'])) for r in rows('histories') if r['seed']=='81' and r['mode']==mode]
    a.plot(*zip(*dat),c=c,lw=2.6)
a.text(22,83,'Oscillating mass\nremoved after hit',color=warm,weight='bold')
a.text(17.35,3.0,'Full evolution',color=cool,weight='bold')
a.text(16.1,27,'Threshold 20',color=slate,fontsize=10)
a.text(16.1,95,'171.60 GeV input',color=slate,fontsize=10)
b.set_title('Outcomes for seeds 81–88',loc='left',weight='bold',fontsize=13,pad=14)
b.set_xlim(-.25,8.6);b.set_ylim(-.55,1.55)
b.set_yticks([0,1],['171.60 GeV','172.52 GeV']);b.set_xticks(range(1,9),range(81,89));b.set_xlabel('Starting seed',labelpad=7)
b.grid(axis='x',color='#e5e9ed')
for j,c,l in [(1,warm,'Reached stop at 100'),(0,cool,'Crossed 20 and recovered')]:
    b.scatter(range(1,9),[j]*8,s=118,c=c,marker='o' if j==0 else 's')
    b.text(.75,j+.21,l,color=c,weight='bold')
fig.text(.04,.036,'The eight starting fields were conditioned on a rare peak. These paired outcomes do not estimate a cosmic survival rate.',fontsize=10,color=slate)
fig.savefig('outcomes.svg',metadata={'Date':None});fig.savefig('preview.png',dpi=100)
