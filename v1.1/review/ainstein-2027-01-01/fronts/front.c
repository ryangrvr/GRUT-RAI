/* Four components in a prescribed background. Periodic fourth-order spatial stencil.
   Kick-drift leapfrog with trapezoidal loss weighting over each kick.
   Input state is field and canonical momentum. Field arrays have two halos in z. */
#include <math.h>
#include <stdlib.h>
#ifdef FP64
typedef double Real;
#define LOG log
#else
typedef float Real;
#define LOG logf
#endif
int evolve(int N,double L,int nt,double dt,const double *bg,Real *restrict f, Real *restrict p,
            const double *c,double *out,double B,int order){
    int S=N+4, M=N*S, V=M*N;
    Real *damping=malloc(V*sizeof(Real)), *mass=malloc(V*sizeof(Real));
    if(!mass||!damping){free(mass);free(damping);return -2;}
    const Real l0=c[0], l1=c[1], l2=c[2];
    int code=0;
    for(int it=0;it<=nt;it++){
        const double *b=bg+it*8;
        Real y=b[0],g=b[1],z=b[2],m=b[3],limit=b[4],zloss=b[5],kick=b[6],drift=b[7];
        Real maximum=0,local=0;
        for(int i=0;i<N;i++)for(int j=0;j<N;j++){
            int o=i*M+j*S+2;
            int x=i>N/2?N-i:i, yy=j>N/2?N-j:j;
            int r2=x*x+yy*yy;
            Real rad2=4.*N*N/(L*L);
            for(int h=0;h<4;h++){
                Real *u=f+h*V+o;
                u[-1]=u[N-1];u[-2]=u[N-2];u[N]=u[0];u[N+1]=u[1];
            }
            #pragma omp simd reduction(max:maximum,local)
            for(int k=0;k<N;k++){
                int v=o+k;
                Real a=f[v],bb=f[V+v],cc=f[2*V+v],dd=f[3*V+v];
                Real h2=y*(a*a+bb*bb+cc*cc+dd*dd);
                Real l=.5f*LOG(h2+1.e-6f);
                mass[v]=m+z*(l0+l*(l1+l2*l)+(.006/(B*B))*h2)*h2;
                damping[v]=h2<limit?zloss:1;
                maximum=h2>maximum?h2:maximum;
                int kk=k>N/2?N-k:k;
                local=(r2+kk*kk<=rad2 && h2>local)?h2:local;
            }
        }
        out[it*2]=sqrt(local); out[it*2+1]=sqrt(maximum);
        if(maximum>=9*B*B || it==nt){code=maximum>=9*B*B?-1:0;out[2*(nt+1)]=it;break;}
        for(int h=0;h<4;h++){
            Real *u=f+h*V,*q=p+h*V;
            for(int i=0;i<N;i++)for(int j=0;j<N;j++){
                int o=i*M+j*S+2;
                int i1=((i+1)%N-i)*M,i2=((i+2)%N-i)*M,i3=((i+N-1)%N-i)*M,i4=((i+N-2)%N-i)*M;
                int j1=((j+1)%N-j)*S,j2=((j+2)%N-j)*S,j3=((j+N-1)%N-j)*S,j4=((j+N-2)%N-j)*S;
                #pragma omp simd
                for(int k=0;k<N;k++){
                    int v=o+k;
                    Real near=u[v+1]+u[v-1]+u[v+i1]+u[v+i3]+u[v+j1]+u[v+j3];
                    Real far=u[v+2]+u[v-2]+u[v+i2]+u[v+i4]+u[v+j2]+u[v+j4];
                    Real lap=order==4?16*near-far-90*u[v]:12*(near-6*u[v]);
                    Real dam=damping[v];
                    q[v]=dam*q[v]+(1+dam)*.5f*kick*(g*lap-mass[v]*u[v]);
                }
            }
            #pragma omp simd
            for(int v=0;v<V;v++)u[v]+=drift*q[v];
        }
    }
    free(mass);free(damping);return code;
}

