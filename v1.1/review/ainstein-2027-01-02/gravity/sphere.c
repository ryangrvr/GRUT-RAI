/* 8 pi G = 1, synchronous spherical coordinates. Last extra node is FLRW. */
#include <math.h>
#include <stdlib.h>
#include <string.h>
enum{X,Q,F,P,A,B,J,V,K,DIM};
typedef struct {double d[DIM];} Site;
static const double c=0.81649658092772603;
static double integral(double z,double l,const double *a){
    return z*(.5*z*(a[0]+a[1]*(l-.25)+a[2]*(l*l-.5*l+.125))
              -1e-6*(a[0]+a[1]*(l-.5)+a[2]*(l*l-l+.5)));
}
static int mirror(int i,int n){return i<0?-i:(i>=n?2*n-2-i:i);}
static void derivatives(Site *s,int i,int n,double h,double *d,double *dd){
    double *l=s[mirror(i-1,n)].d,*m=s[mirror(i-2,n)].d;
    double *r=s[mirror(i+1,n)].d,*w=s[mirror(i+2,n)].d;
    for(int j=0;j<DIM;j++){
        d[j]=(8*(r[j]-l[j])-(w[j]-m[j]))/(12*h);
        dd[j]=(16*((r[j]-s[i].d[j])+(l[j]-s[i].d[j]))
                -((w[j]-s[i].d[j])+(m[j]-s[i].d[j])))/(12*h*h);
    }
}
enum{HEIGHT,TIME,ETA,MINOUT,MAXIN,EXCESS,SHEAR,TRACE,DL,DM,DP,DG,SM,SP,SG,BASE,STEPS,ND};
static void rhs(Site *s,Site *z,int n,double h,const double *a,int live,double *o){
    const double e=a[1],norm=hypot(e,1),eps=a[7],i0=integral(1e-6,.5*log(1e-6),a+4);
    double H=s[n].d[V];
    for(int i=n;i>=0;i--){
        double *q=s[i].d,*t=z[i].d,d[DIM]={0},dd[DIM]={0};
        if(i<n) derivatives(s,i,n,h,d,dd);
        double r=i*h,beta=sinh(c*(q[X]+a[3])),cp=hypot(1,beta);
        double y=cp/norm,yx=c*beta/norm,m=.5*a[2]*(e-beta),mx=-.5*a[2]*c*cp;
        double x=q[Q],f=q[F],p=q[P],u=y*f*f,l=.5*log(1e-6+u);
        double lam=a[4]+l*(a[5]+l*a[6]),pot=a[0]*(beta-e)*(beta-e)+.5*eps*(m*u+integral(u+1e-6,l,a+4)-i0);
        double g=exp(-2*q[A]),v=q[V],j=q[J],W=v*v+q[K];
        double T=.5*(x*x+eps*y*p*p),G=.5*g*(d[X]*d[X]+eps*y*d[F]*d[F]);
        double rho=T+G+pot,pr=T+G-pot,pt=T-G-pot;
        double flux=x*d[X]+eps*y*p*d[F],div=i?2/r+2*d[B]-d[A]:0;
        double lx=g*((i?1:3)*dd[X]+div*d[X]),lf=g*((i?1:3)*dd[F]+div*d[F]);
        t[X]=x;t[F]=p;
        t[Q]=lx-(j+2*v)*x-2*a[0]*(beta-e)*c*cp
            +.5*eps*(yx*(p*p-g*d[F]*d[F])-mx*u-(m+lam*u)*yx*f*f);
        t[P]=lf-(j+2*v)*p-yx/y*(x*p-g*d[X]*d[F])-(m+lam*u)*f;
        t[A]=j;t[B]=v;
        t[V]=-1.5*v*v-.5*(q[K]+pr);
        t[J]=i==n?t[V]:-j*j+W-.5*rho+.5*pr-pt;
        t[K]=-2*v*q[K]+g*(i?(1/r+d[B])*flux:x*dd[X]+eps*y*p*dd[F]);
        if(i==n){
            if(o)o[BASE]=fmax(o[BASE],fabs(3*v*v-rho));
            continue;
        }
        if(!live)for(int k=A;k<DIM;k++)t[k]=z[n].d[k];
        if(!o) continue;
        if(!isfinite(u+rho+v+j+W)){o[HEIGHT]=INFINITY;return;}
        o[HEIGHT]=fmax(o[HEIGHT],sqrt(u));
        double R=r*exp(q[B]),b=1+r*d[B],gam=exp(q[B]-q[A])*b;
        o[MINOUT]=fmin(o[MINOUT],R*v+gam);
        o[MAXIN]=fmax(o[MAXIN],R*v-gam);
        if(r>8)continue;
#define PEAK(k,val) o[k]=fmax(o[k],fabs(val))
        PEAK(EXCESS,R*R*(W-H*H));PEAK(SHEAR,j-v);PEAK(TRACE,rho-pr-2*pt);
        PEAK(DL,expm1(q[A]-s[n].d[A]));
        double wm=r*(2*v*d[V]+d[K]),vp=r*d[V],L=r*flux;
        PEAK(DM,wm-(rho-3*W)*b+L*v);
        PEAK(DP,vp-(j-v)*b+.5*L);
        PEAK(DG,expm1(2*(q[B]-q[A]))*b*b+r*d[B]*(2+r*d[B])+R*R*q[K]);
        PEAK(SM,wm);PEAK(SP,vp);PEAK(SG,R*R*q[K]);
#undef PEAK
    }
}
void run(Site *s,int n,double h,double dt,const double *a,int live,double *o){
    size_t bytes=(n+1)*sizeof(Site);
    Site *tmp=malloc(bytes),*z=malloc(bytes),*sum=malloc(bytes);
    if(!tmp||!z||!sum)abort();
    double old=0;
    o[MINOUT]=1e9;o[MAXIN]=-1e9;
    for(int step=0;;step++){
        o[HEIGHT]=0;
        rhs(s,z,n,h,a,live,o);
        o[STEPS]=step;o[TIME]=step*dt;
        if(o[HEIGHT]>=100){
            o[TIME]-=dt*(o[HEIGHT]-100)/(o[HEIGHT]-old);
            break;
        }
        if(step*dt>=80-1e-10)break;
        old=o[HEIGHT];o[ETA]+=dt*exp(-s[n].d[A]);
        for(int stage=0;stage<4;stage++){
            if(stage)rhs(tmp,z,n,h,a,live,NULL);
            for(int i=0;i<=n;i++)for(int k=0;k<DIM;k++){
                double val=z[i].d[k];
                if(!stage)sum[i].d[k]=val;
                else sum[i].d[k]+=(stage==3?1:2)*val;
                if(stage<3)tmp[i].d[k]=s[i].d[k]+dt*(stage==2?1:.5)*val;
                else s[i].d[k]+=dt/6*sum[i].d[k];
            }
        }
    }
    free(tmp);free(z);free(sum);
}
