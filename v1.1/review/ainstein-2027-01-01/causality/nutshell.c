/* Independent radial solver in conformal time, u = r F. Each updated node reads
   only its own old value and its two neighbors at the intervening time.
   The local mass is centered on the old/new pair. Damping is evaluated on
   current u. The nearest-vertex information cone is one cell per time step. */
#include <math.h>
#include <stdlib.h>
#include <string.h>
static inline double mass(double h2, const double *b, const double *c){
    double l=.5*log(h2+1.e-6);
    return b[3]+b[4]*h2*(c[0]+l*(c[1]+l*c[2])+c[3]*h2);
}
/* background rows: sqrt(y), conformal friction, loss, linear mass squared,
   a^2, pair cutoff h^2. Outputs row maxima and radii, and u traces for r<=5. */
int solve(int n,int steps,int save,int pulse,double d,double amp,const double *b,
          const double *c,const double *f,const double *v,double *out,double *trace){
    double *buf=calloc(3*n,sizeof(double));
    if(!buf)return -1;
    double *prev=buf,*u=buf+n,*next=buf+2*n;
    memcpy(u,f,n*sizeof(double));
    for(int m=0;m<=steps;m++){
        const double *bg=b+6*m;
        double p=0,R=0;
        memcpy(trace+(size_t)m*save,u,save*sizeof(double));
        for(int j=1;j<n-1;j++){
            double h=bg[0]*u[j]/(j*d);
            if(!isfinite(h)||fabs(h)>4000){free(buf);return -(m+2);}
            p=fmax(p,fabs(h));
            if(fabs(h)>=20) R=j*d;
        }
        out[2*m]=p;out[2*m+1]=R;
        if(m==steps)break;
        for(int j=1;j<n-1;j++){
            double r=j*d, rfac=bg[0]/r, h=rfac*u[j], h2=h*h;
            double D=bg[1]+(h2<bg[5]?bg[2]:0);
            double w=u[j-1]+u[j+1];
            if(m==0){
                next[j]=.5*w+d*v[j]-.5*d*d*(D*v[j]+mass(h2,bg,c)*u[j]);
                continue;
            }
            double S=prev[j],damp=.5*D*d;
            if(m==pulse&&r<.75){
                double q=1-r*r/(.75*.75);
                w+=amp*q*q*q*(u[j]-S);
            }
            /* Solve for z=(new+old)/2. The nonlinear source uses h^2 at
               this midpoint, with the stabilizer evaluated at the same point. */
            double rhs=.5*w+damp*S;
            double z=rhs/(1+damp);
            int it;
            for(it=0;it<14;it++){
                double hsq=rfac*z*rfac*z;
                double l=.5*log(hsq+1.e-6), lam=c[0]+l*(c[1]+c[2]*l)+c[3]*hsq;
                double M=bg[3]+bg[4]*hsq*lam;
                double dM=bg[4]*hsq*(2*lam+(c[1]+2*c[2]*l)*hsq/(hsq+1.e-6)+2*c[3]*hsq);
                double denom=1+damp+.5*d*d*(M+dM);
                double dz=((1+damp+.5*d*d*M)*z-rhs)/denom;
                z-=dz;
                if(fabs(dz)<1.e-13*(1+fabs(z)))break;
            }
            if(it==14){free(buf);return m+1;}
            next[j]=2*z-S;
        }
        double *tmp=prev;prev=u;u=next;next=tmp;
    }
    free(buf);return 0;
}
