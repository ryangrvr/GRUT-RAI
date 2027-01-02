"""Show discrete outcomes only. No interpolation of the boundaries."""
import numpy as np, matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
mpl.rcParams.update({'font.family':'DejaVu Sans','svg.fonttype':'none','svg.hashsalt':'grut'})
fig,ax=plt.subplots(figsize=(11.5,4.0))
fig.subplots_adjust(left=.225,right=.97,top=.74,bottom=.28)
dark='#152e42'
fig.text(.035,.89,'A stronger initial spike can miss the cutoff',fontsize=18,color=dark,weight='bold')
fig.text(.035,.80,'One spherical profile  /  k = 1.13  /  e = 90  /  through t = 80',fontsize=11,color=dark)
a=np.genfromtxt('sample.csv',names=True,delimiter=',')
def marks(x,y,hit,size):
    for m,c,sel in [('o','#c64f20',hit),('s','#126480',~hit)]:
        ax.scatter(x[sel],np.full(sum(sel),y),marker=m,s=size,color=c,linewidths=0,zorder=3)
for i,q in enumerate(np.split(a,3)):
    marks(q['nu'],2-i,q['time1000']>0,23)
def data(name):return np.genfromtxt(name+".csv",names=True,delimiter=",")
gr=np.concatenate((data("runs"),data("gap")))
gr=gr[(gr["live"]==1)&(gr["dr"]==.02)]
assert len(gr)==4
marks(gr["nu"],3,gr["hit"]>0,83)
for x in (14.41,15,16,19.27):ax.text(x,3.28,'%g'%x,ha='center',color=dark,fontsize=9)
ax.set(yticks=range(4),yticklabels=['Loss and heat','Loss alone','No loss or heat','Gravity, closed fields'],ylim=(-.5,3.7),xlim=(11.8,19.6))
ax.set_xticks(range(12,20))
ax.grid(axis='x',color='#e1e7ea',lw=.9)
ax.axhline(2.5,color='#c8d7e0',lw=1)
for s in ax.spines.values():s.set_visible(False)
ax.tick_params(length=0,pad=7,labelcolor=dark,labelsize=10)
ax.set_xlabel('Initial amplitude ν',color=dark)
fig.text(.035,.105,'●   Cutoff reached',color='#c64f20',weight='bold')
fig.text(.235,.105,'■   No crossing by t = 80',color='#126480',weight='bold')
fig.text(.035,.035,'Top row uses h = 100. Lower rows use the original prescribed expansion and h = 1,000. Blank intervals are untested.',fontsize=10,color=dark)
fig.savefig('outcomes.svg',metadata={'Date':None})
