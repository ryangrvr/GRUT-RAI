/* Periodic Hamiltonian kick/drift. Components 0..3 are F, 4 is z = x-X.
   z is in Planck units, F in m_chi. Rows have two ghost cells on each end. */
#include <math.h>
#include <stdlib.h>
#include <string.h>
#define K6 0.81649658092772603273
static inline void geometry(double z,double b,double c,double *db,double *dc){
    double u=K6*z,v=u*u,sh=u*(1.+v*(1./6+v/120)),ch=v*(.5+v*(1./24+v/720));
    *db=b*ch+c*sh; *dc=c*ch+b*sh;
}
static void halo(double *u,int n,int S,int M){
    for(int i=0;i<n;i++)for(int j=0;j<n;j++){
        double *p=u+i*M+j*S+2;
        p[-1]=p[n-1];p[-2]=p[n-2];p[n]=p[0];p[n+1]=p[1];
    }
}
int run(int n,double L,int nt,const double *tab,const double *c,
        double *f,double *p,double *out,int order){
    const int S=n+4,M=n*S,V=n*M;
    double *mem=calloc(4*V,sizeof(double)); if(!mem)return -2;
    double *Y=mem,*mass=Y+V,*loss=mass+V,*grad=loss+V;
    double *z=f+4*V,*pz=p+4*V;
    const double dx2=(n/L)*(n/L),rad2=9*dx2,eps=c[0],A=c[1],e=c[2],sm=c[3],C=sqrt(1+e*e);
    const double l0=c[4],l1=c[5],l2=c[6],kin=c[7],speed=c[8];
    const double w1=order==4?4./3:1.,w2=order==4?-1./12:0.;
    int code=-1;
    for(int t=0;t<=nt;t++){
        const double *b=tab+10*t;
        double a=b[0],a3=a*a*a,B=b[1],D=b[2],heat=b[3],kick=b[4],d=b[5],bm=b[6],dm=b[7],limit=b[8],damp=b[9];
        double g=dx2*a,maximum=0,core=0,dz=0,dmass=0;
        for(int h=0;h<5;h++)halo(f+h*V,n,S,M);
        for(int i=0;i<n;i++)for(int j=0;j<n;j++){
            int o=i*M+j*S+2,ii=i>n/2?n-i:i,jj=j>n/2?n-j:j,rr=ii*ii+jj*jj;
            #pragma omp simd reduction(max:maximum,core,dz,dmass)
            for(int k=0;k<n;k++){
                int v=o+k; double db,dc;
                geometry(z[v],B,D,&db,&dc);
                double y=(D+dc)/C;
                double F=f[v],G=f[V+v],H=f[2*V+v],I=f[3*V+v];
                double q=F*F+G*G+H*H+I*I,r=q*y,l=.5*log(r+1e-6);
                double m=.5*sm*((e-B)-db)+heat+(l0+l*(l1+l*l2))*r;
                Y[v]=y;mass[v]=a3*y*m;loss[v]=r<limit?damp:1.;
                int kk=k>n/2?n-k:k;
                maximum=fmax(maximum,r);core=fmax(core,(rr+kk*kk<=rad2)?r:0.);
                dz=fmax(dz,fabs(z[v]));dmass=fmax(dmass,fabs(.5*sm*db));
            }
        }
        double *row=out+4*t;row[0]=sqrt(core);row[1]=sqrt(maximum);row[2]=dz;row[3]=dmass;
        if(dz>=.001){code=-3;break;}
        if(maximum>=10000 || t==nt){code=t;break;}
        halo(Y,n,S,M);memset(grad,0,V*sizeof(double));
        for(int h=0;h<5;h++){
            double *u=f+h*V,*q=p+h*V;
            for(int i=0;i<n;i++)for(int j=0;j<n;j++){
                int o=i*M+j*S+2;
                int ia=((i+1)%n-i)*M,ib=((i+n-1)%n-i)*M,ic=((i+2)%n-i)*M,id=((i+n-2)%n-i)*M;
                int ja=((j+1)%n-j)*S,jb=((j+n-1)%n-j)*S,jc=((j+2)%n-j)*S,jd=((j+n-2)%n-j)*S;
                if(h<4){
                    #pragma omp simd
                    for(int k=0;k<n;k++){
                        int v=o+k;
                        double lap=0,norm=0,y=Y[v],r=u[v];
#define LINK(W,J) { double diff=u[v+(J)]-r;lap+=(W)*(Y[v+(J)]+y)*diff;norm+=(W)*diff*diff; }
                        LINK(w1,1);LINK(w1,-1);LINK(w1,ia);LINK(w1,ib);LINK(w1,ja);LINK(w1,jb);
                        LINK(w2,2);LINK(w2,-2);LINK(w2,ic);LINK(w2,id);LINK(w2,jc);LINK(w2,jd);
#undef LINK
                        grad[v]+=norm;
                        double l=loss[v];
                        q[v]=l*q[v]+.5*(1+l)*kick*(.5*g*lap-mass[v]*r);
                    }
                }else{
                    #pragma omp simd
                    for(int k=0;k<n;k++){
                        int v=o+k;
                        double lap=w1*(u[v+1]+u[v-1]+u[v+ia]+u[v+ib]+u[v+ja]+u[v+jb]-6*u[v])
                            +w2*(u[v+2]+u[v-2]+u[v+ic]+u[v+id]+u[v+jc]+u[v+jd]-6*u[v]);
                        double db,dc;geometry(z[v],B,D,&db,&dc);
                        double yx=K6*(B+db)/C, bx=K6*(D+dc);
                        double du=2*A*K6*(db*(D+dc)+(B-e)*dc);
                        double r=f[v]*f[v]+f[V+v]*f[V+v]+f[2*V+v]*f[2*V+v]+f[3*V+v]*f[3*V+v];
                        double pot=.5*r*(yx*mass[v]/Y[v]-.5*sm*bx*Y[v]*a3);
                        q[v]+=kick*(speed*g*lap-a3*du-eps*(pot+.25*kin*g*yx*grad[v]));
                    }
                }
            }
        }
        for(int i=0;i<n;i++)for(int j=0;j<n;j++){
            int o=i*M+j*S+2;
            #pragma omp simd
            for(int k=0;k<n;k++){
                int v=o+k;double zh=z[v]+.5*d*pz[v],db,dc;geometry(zh,bm,dm,&db,&dc);
                double inv=C/(dm+dc),yx=K6*(bm+db)/C;
                double norm=0;
                for(int h=0;h<4;h++){int m=v+h*V;norm+=p[m]*p[m];f[m]+=d*inv*p[m];}
                pz[v]+=.5*kin*d*eps*yx*inv*inv*norm;
                z[v]=zh+.5*d*pz[v];
            }
        }
    }
    free(mem);return code;
}
