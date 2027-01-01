"""The two figures of the paper, from the numbers of check/exact_burst.txt and the formulas in the text.   python figures/draw.py"""
import re,os,numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
H=os.path.dirname(os.path.abspath(__file__));INK,SEC,GRID,BLUE,ORANGE='#191919','#666666','#e7e7e7','#257de0','#e8702a'
plt.rcParams.update({'font.family':'serif','font.serif':['Latin Modern Roman','CMU Serif','DejaVu Serif'],'font.size':10,'axes.edgecolor':SEC,'axes.labelcolor':SEC,'xtick.color':SEC,'ytick.color':SEC,'axes.spines.top':False,'axes.spines.right':False,'mathtext.fontset':'cm','pdf.fonttype':42})
q=np.array([[float(x) for x in re.findall(r'slant ([\d.]+) ripples ([\d.]+)',l)[0]] for l in open(H+'/../check/exact_burst.txt') if l.startswith('mixed')]);q=q[np.argsort(q[:,0])]
f,a=plt.subplots(figsize=(5.6,3.3));a.grid(color=GRID,lw=.6);a.set_axisbelow(True)
for m,s,y,t in((.9682,.0032,.0066,'CMB'),(.9728,.0029,.0072,'CMB + DESI')):a.errorbar(m,y,xerr=s,fmt='o',ms=5,color=INK,lw=1.2,capsize=3);a.text(m+s+.0006,y,t,va='center',color=INK,fontsize=9)
g=np.linspace(q[0,0],q[-1,0],200);y=np.interp(g,q[:,0],q[:,1]);a.fill_between(g,y-3e-4,y+3e-4,color=BLUE,alpha=.18,lw=0);a.plot(g,y,color=BLUE,lw=2);a.text(.9605,.00448,'GRUT 1.0',color=INK,fontsize=10)
a.set_xlim(.960,.980);a.set_ylim(.003,.0078);a.set_xlabel(r'scalar tilt $n_s$');a.set_ylabel(r'tensor-to-scalar ratio $r$');f.tight_layout();f.savefig(H+'/ns_r.pdf');f.savefig(H+'/ns_r.png',dpi=200);plt.close(f)
f,a=plt.subplots(figsize=(5.6,3.3));a.grid(color=GRID,lw=.6);a.set_axisbelow(True);k=np.linspace(.95,2.3,400);N=3.044+2.86/(1-6*k)**2
a.axvspan(1.5,1.6,color=GRID,lw=0);a.axvspan(1.6,2.3,color='#d9d9d9',lw=0);a.axhline(3.13,color=INK,lw=1,ls=(0,(4,3)));a.axhline(3.044,color=SEC,lw=1,ls=(0,(1,2)))
w=(k>=1.13)&(k<=1.5);a.plot(k,N,color=BLUE,lw=1.1);a.plot(k[w],N[w],color=BLUE,lw=3.2)
a.text(1.62,3.1325,'measured, upper end at $2\\sigma$',color=INK,fontsize=9,va='bottom');a.text(.965,3.0465,'usual theory, 3.044',color=INK,fontsize=9,va='bottom');a.text(1.95,3.105,'Higgs field\nunstable',color=INK,fontsize=9,ha='center');a.text(1.30,3.116,'allowed',color=INK,fontsize=10)
a.set_xlim(.95,2.3);a.set_ylim(3.035,3.18);a.set_xlabel(r'Higgs coupling $k$');a.set_ylabel(r'$N_{\rm eff}$');f.tight_layout();f.savefig(H+'/neff_k.pdf');f.savefig(H+'/neff_k.png',dpi=200)
