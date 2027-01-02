from pathlib import Path
import os
s=(Path(os.environ['PYTHONPATH'])/'nutshell.c').read_text()
s=s.replace('double *out,double *trace){','double *out,double *trace,double edge,int zero){')
s=s.replace('double p=0,R=0;', '''double p=0,R=0,core=0,low=0;
        if(m==pulse){
            for(int j=1;j<n-1;j++){
                double r=j*d;
                if(edge>0 && r>edge*.5){
                    double a=r>=edge?0:.5+.5*cos(3.141592653589793*(2*r/edge-1));
                    u[j]*=a;prev[j]*=a;
                }
                if(zero)prev[j]=u[j];
            }
        }''')
s=s.replace('memcpy(trace+(size_t)m*save,u,save*sizeof(double));','')
s=s.replace('p=fmax(p,fabs(h));','''p=fmax(p,fabs(h));
            if(j*d<=3)core=fmax(core,fabs(h));
            if(j*d<=3 && fabs(h)>=20)low+=1;''')
s=s.replace('out[2*m]=p;out[2*m+1]=R;', '''out[5*m]=p;out[5*m+1]=R;out[5*m+2]=core;out[5*m+3]=low*d;out[5*m+4]=bg[0]*u[1]/d;''')
s=s.replace('if(m==pulse&&r<.75)','if(amp!=0 && m==pulse&&r<.75)')
s=s.replace('it<14','it<60').replace('it==14','it==60')
assert 'out[5*m]' in s and 'prev[j]=u[j]' in s
Path('radial.c').write_text(s)
