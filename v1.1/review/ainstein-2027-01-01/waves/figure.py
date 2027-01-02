import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
def read(name):
    with open(name+'.csv') as f:return list(csv.DictReader(f))
c=read('cutoff');s=read('matched')
ink='#162e44';jade='#087d76';rust='#ac4519';slate='#46627b'
plt.rcParams.update({'font.size':10,'svg.fonttype':'none','svg.hashsalt':'waves','text.color':ink,'axes.labelcolor':ink,'xtick.color':slate,'ytick.color':slate})
fig,(a,b)=plt.subplots(1,2,figsize=(11,4.8))
fig.subplots_adjust(left=.072,right=.97,bottom=.21,top=.71,wspace=.32)
fig.text(.036,.92,'Short waves can make a spike or delay a crossing',fontsize=19,weight='bold')
fig.text(.036,.85,'Two different starting conditions in the four-component simulation',fontsize=12,color=slate)
a.set_title('Early focus at fixed alignment',loc='left',fontsize=13,weight='bold',pad=12)
b.set_title('Original late peaks with added random waves',loc='left',fontsize=12,weight='bold',pad=12)
for ax in (a,b):
    ax.spines[:].set_visible(False);ax.tick_params(length=0,pad=6)
    ax.grid(axis='y',color='#e4e9ee');ax.set_axisbelow(True)
    ax.set_xlabel('Maximum starting wave number',labelpad=9)
a.set_xticks([6,8,10,12]);a.set_ylim(10,27);a.set_xlim(5.4,12.6)
a.set_ylabel('Peak |h| inside radius 3')
a.axhline(20,ls='--',lw=1,color=slate);a.text(5.55,20.55,'Crossing threshold',color=slate)
a.axvspan(8.03,12.6,color='#fff1e8',alpha=.55)
a.text(8.5,11.2,'Beyond default cutoff',color=rust)
for r in c:
    x=int(r['K']);y=float(r['peak'])
    if r['N']=='48':
        a.scatter(x+.12*(int(r['seed'])-1),y,color=jade if x<=8 else rust,s=32,zorder=3)
    else:a.scatter(x,y,s=125,marker='o',facecolors='none',edgecolors=ink,zorder=4)
b.set_ylabel('First crossing time');b.set_xticks([2,4,8]);b.set_xlim(1.6,8.8);b.set_ylim(20,31)
for seed in range(1,9):
    v=[r for r in s if r['N']=='64' and int(r['seed'])==seed]
    if v[0]['label']=='no_hit':continue
    b.plot([int(r['K']) for r in v],[float(r['first']) for r in v],lw=1.7,color=rust if seed==7 else jade,marker='o',ms=4)
b.text(4,29.4,'Seed 7',color=rust,weight='bold')
fig.text(.036,.035,'Rings mark finer checks. All crossing cases on the right reached the numerical stop. Seed 6 stayed below 20.',fontsize=10,color=slate)
fig.savefig('waves.svg',metadata={'Date':None})
fig.savefig('preview.png',dpi=100)
