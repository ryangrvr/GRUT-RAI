from pathlib import Path
import os
p=Path(os.environ['PYTHONPATH'])/'front.c'
s=p.read_text()
old='mass[v]=m+z*(l0+l*(l1+l2*l)+(.006/(B*B))*h2)*h2;'
assert s.count(old)==1
s=s.replace(old,'''Real quartic=l0+l*(l1+l2*l);
                if(h2>=cutoff)quartic=0;
                mass[v]=m+z*(quartic+(.006/(B*B))*h2)*h2;''').replace('double B,int order){','double B,int order,double cutoff){')
Path('cut3.c').write_text(s)
s=Path('nutshell.c').read_text()
s=s.replace('double *out,double *trace){','double *out,double *trace,double cutoff){')
s=s.replace('double S=prev[j]', 'double keep=(h2<cutoff); double S=prev[j]').replace('lam=c[0]+l*(c[1]+c[2]*l)+c[3]*hsq','lam=keep*(c[0]+l*(c[1]+c[2]*l))+c[3]*hsq').replace('2*lam+(c[1]+2*c[2]*l)','2*lam+keep*(c[1]+2*c[2]*l)')
s=s.replace("it<14","it<60").replace("it==14","it==60")
assert 'lam=keep*' in s
Path('cut1.c').write_text(s)
s=s.replace('calloc(3*n','calloc(4*n').replace('double keep=(h2<cutoff);','if(h2>=cutoff)buf[3*n+j]=1; double keep=1-buf[3*n+j];')
assert 'keep=1-buf' in s
Path('latch.c').write_text(s)
s=Path('cut3.c').read_text().replace('double cutoff){','double cutoff,int *first,int start){')
s=s.replace('if(h2>=cutoff)quartic=0;', '''if(h2>=400 && first[v]<0)first[v]=start+it;
                if(cutoff==20 && first[v]>=0)quartic=0;''')
assert 'first[v]=start+it' in s
Path('latch3.c').write_text(s)
