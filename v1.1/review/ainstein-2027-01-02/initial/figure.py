"""Compare initial scalar amplitudes on two choices of time slice."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np,csv
with open('clocks.csv') as f:rows=[r for r in csv.DictReader(f) if r['before_exit']=='5']
with open('coefficient.csv') as f:c=float(list(csv.DictReader(f))[-1]['coefficient'])
plt.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'swing20270102','font.size':11,'text.color':'#193047','axes.labelcolor':'#193047','xtick.color':'#44596b','ytick.color':'#44596b'})
fig,ax=plt.subplots(figsize=(10.8,5.7))
fig.subplots_adjust(left=.138,right=.95,top=.77,bottom=.235)
x=np.array([1/float(r['ratio']) for r in rows])
r=np.array([float(row['fraction']) for row in rows])
ax.set_xscale('log',base=2);ax.set_yscale('log')
ax.set_xlim(1,1270);ax.set_ylim(4e-6,15)
ax.grid(axis='y',color='#dde5e9');ax.tick_params(length=0,pad=7);ax.minorticks_off()
for sp in ax.spines.values(): sp.set_visible(False)
ax.set_xticks(2**np.arange(0,11),[str(i) for i in 2**np.arange(0,11)])
ax.set_yticks(10.**np.arange(-5,2),['0.00001%','0.0001%','0.001%','0.01%','0.1%','1%','10%'])
xx=np.geomspace(1.18,1050,500)
ax.plot(xx,100*c/xx**2,lw=2,color='#ce6a28',label='Long-wave calculation')
ax.scatter(x,100*r,s=62,edgecolors='white',linewidths=1.2,color='#007b72',zorder=3,label='Numerical modes')
ax.set_xlabel('Inverse wave number in Hubble-radius units at the end of inflation',labelpad=13)
ax.annotate('6.36% in the doubled box',xy=(x[0],r[0]*100),xytext=(2.8,4.7),arrowprops={'arrowstyle':'-','color':'#007b72'},color='#007b72',weight='bold')
ax.legend(frameon=False,loc='upper right',borderaxespad=.6)
fig.text(.047,.912,'Less swing amplitude remains at equal density for longer waves',fontsize=18,weight='bold')
fig.text(.047,.838,'Fraction of the flat-slice field amplitude at the same wave number   /   GRUT single-field calculation',color='#44596b')
fig.text(.047,.044,'Both axes are logarithmic. This comparison concerns the field amplitude, not the probability of Higgs survival.',color='#44596b',fontsize=10)
fig.savefig('modes.svg',metadata={'Date':None})
fig.savefig('preview.png',dpi=100)
