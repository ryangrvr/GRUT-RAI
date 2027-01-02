from patch import np,background,props
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import csv
def read(name):
    with open(name+".csv") as f:return list(csv.DictReader(f))
blue='#16324b';teal='#00786b';orange='#bd5319';gray='#435e70'
plt.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'grut-geometry','font.size':11,'text.color':blue,'axes.labelcolor':gray,'xtick.color':gray,'ytick.color':gray})
fig,(a,b)=plt.subplots(1,2,figsize=(11.6,5.55),gridspec_kw={'width_ratios':[1.18,1]})
fig.subplots_adjust(top=.70,bottom=.23,left=.083,right=.96,wspace=.33)
fig.text(.035,.914,"A small Higgs response remains at k = 1/6",weight='bold',fontsize=20)
fig.text(.035,.833,"Linear test field   /   swing-only background   /   no thermal mass or damping",color=gray,fontsize=12)
for ax in [a,b]:
    ax.spines[:].set_visible(False);ax.tick_params(length=0,pad=6);ax.set_axisbelow(True)
    ax.grid(axis='y',color='#e1e7ed')
a.set_title('Mass correction during the first oscillation',loc='left',weight='bold',fontsize=12,pad=13)
t=np.linspace(0,7,1001)
x,v,N,H=background(0)(t)
a.plot(t,-1e6*v*v/(6*props(x)[1]**2),color=teal,lw=2.5)
a.set(xlim=(0,7),ylim=(-7.2,.6),yticks=[-6,-4,-2,0])
a.set_ylabel('Mass squared in millionths of mχ²')
a.set_xlabel('Time in inverse swing masses',labelpad=9)
row=read('identity')[0]
for key,txt,loc in [('first_minimum','Crosses minimum',(2.4,-4.6)),('first_turn','Turns around',(3.8,-1.8))]:
    t0=float(row[key]);y=1e6*float(row['residue_at_minimum']) if key=='first_minimum' else 0
    a.scatter(t0,y,s=55,c=orange,zorder=4)
    a.annotate(txt,(t0,y),xytext=loc,arrowprops={'arrowstyle':'-','color':orange,'shrinkA':2,'shrinkB':5},color=orange,weight='bold')
b.set_title('Wave mixing at time 80 for q = 2π/16',loc='left',weight='bold',fontsize=12,pad=13)
e=np.linspace(73,142,400);coef=float(read('limit')[-1]['mix_coefficient'])
b.plot(e,1e6*coef/e**2,color=orange,lw=2.4,label='Derived large-e formula')
r=read('bounds')
b.scatter([int(i['e']) for i in r],[float(i['final_abs_mix'])*1e6 for i in r],s=60,color=teal,edgecolor='white',zorder=4,label='Numerical evolution')
b.set(ylim=(0,17),xlim=(70,145),xticks=[75,90,110,125,140])
b.set_xlabel('GRUT parameter e',labelpad=9);b.set_ylabel('Mixing amplitude × 10⁶')
b.legend(frameon=False,loc='upper right',fontsize=10)
fig.text(.035,.04,'This comparison tests two calculations in the same model. The mixing amplitude depends on the chosen mode and time interval.',fontsize=10,color=gray)
fig.savefig('response.svg',metadata={'Date':None})
fig.savefig('preview.png',dpi=100)
