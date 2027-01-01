/* After the burst: the swing x, four parts of the Higgs relation f_i and the dark wave s on a grid, in the hill of the law (two squares).
   units: time 1/m (m = weight of the swing), x in Planck masses, f and s in m.   y = cosh(k6(x+x0))/cosh(k6 x0)
   L = - (dx)^2/2 - (m/M)^2 [ y (df)^2/2 + y^2 (ds)^2/2 + (sm/4)(e-b) y f^2 + lam(h) y^2 f^4/4 ] - U(x),   h^2 = y f^2
   gcc -O3 -march=native -ffast-math -o shake_grid shake_grid.c -lm ; ./shake_grid N L tend dt seed  < file with numbers and start values */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef float R;static int N;static double L,dx;
#define I(i,j,k) ((size_t)(((i)*N+(j))*N+(k)))
int main(int c,char**v){N=atoi(v[1]);L=atof(v[2]);double tend=atof(v[3]),dt=atof(v[4]);dx=L/N;size_t n=(size_t)N*N*N;double A,e,sm,eps,x0h,lam0,lam1,lam2,X0,V0;
 if(fread(&A,8,1,stdin)!=1)return 1;double*pp[]={&e,&sm,&eps,&x0h,&lam0,&lam1,&lam2,&X0,&V0};for(int i=0;i<9;i++)if(fread(pp[i],8,1,stdin)!=1)return 1;
 const double k6=sqrt(2./3);R*F[6],*P[6];for(int q=0;q<6;q++){F[q]=malloc(n*sizeof(R));P[q]=malloc(n*sizeof(R));}
 for(int q=1;q<6;q++){if(fread(F[q],sizeof(R),n,stdin)!=n)return 2;if(fread(P[q],sizeof(R),n,stdin)!=n)return 2;}
 double a=1,t=0;for(size_t i=0;i<n;i++){F[0][i]=0;P[0][i]=0;}double xb=X0,pb=V0;     /* x = xb + F0 : even part and rest; pb = a^3 xb' */
 R*Y=malloc(n*sizeof(R)),*G[6];for(int q=0;q<6;q++)G[q]=malloc(n*sizeof(R));double c0=cosh(k6*x0h);
 int steps=(int)(tend/dt+.5);double next=0;
 for(int it=0;it<=steps;it++){
  double ek=0,eu=0,ef=0,es=0,egx=0,h2=0,h2m=0,xm2=0,fb=0;
  double Ch=cosh(k6*(xb+x0h))/c0,Sh=sinh(k6*(xb+x0h))/c0,bb=Sh*c0;               /* expand in the small rest F0 to second order: enough while |F0| << 1 */
  for(size_t i=0;i<n;i++){double r=k6*F[0][i];Y[i]=Ch*(1+r*r/2)+Sh*r*(1+r*r/6);}
  double i2=1/(dx*dx);
  for(int i=0;i<N;i++){int ip=(i+1)%N,im=(i+N-1)%N;for(int j=0;j<N;j++){int jp=(j+1)%N,jm=(j+N-1)%N;
   for(int k=0;k<N;k++){int kp=k+1==N?0:k+1,km=k?k-1:N-1;size_t o=I(i,j,k),nb[6]={I(ip,j,k),I(im,j,k),I(i,jp,k),I(i,jm,k),I(i,j,kp),I(i,j,km)};
    double y=Y[o],r=k6*F[0][o],be=bb*(1+r*r/2)+Ch*c0*r*(1+r*r/6),yx=k6*be/c0;       /* b and dy/dx here */
    double f2=0;for(int q=1;q<5;q++)f2+=(double)F[q][o]*F[q][o];double hh=y*f2,l=.5*log(hh+1e-6),la=lam0+l*(lam1+l*lam2),mass=.5*sm*(e-be)*y;
    double gf=0,gs=0,lx=0;for(int w=0;w<6;w++)lx+=F[0][nb[w]]-F[0][o];
    for(int q=1;q<5;q++){double s=0,g=0;for(int w=0;w<6;w++){double d=F[q][nb[w]]-F[q][o],yy=.5*(Y[nb[w]]+y);s+=yy*d;g+=d*d;}gf+=.5*g;G[q][o]=a*s*i2-a*a*a*(mass+la*y*y*f2)*F[q][o];}
    {double s=0,g=0;for(int w=0;w<6;w++){double d=F[5][nb[w]]-F[5][o],yy=.5*(Y[nb[w]]*Y[nb[w]]+y*y);s+=yy*d;g+=d*d;}gs=.5*g;G[5][o]=a*s*i2;}
    double a3=a*a*a,kf=0;for(int q=1;q<5;q++)kf+=(double)P[q][o]*P[q][o];kf/=a3*a3*y*y;double ks=(double)P[5][o]*P[5][o]/(a3*a3*y*y*y*y);
    double bx=k6*c0*y;                                                                    /* db/dx */
    double Ux=2*A*(be-e)*bx,back=eps*(-.5*yx*(kf-gf*i2/(a*a))-y*yx*(ks-gs*i2/(a*a))+.25*sm*((e-be)*yx-bx*y)*f2+.5*la*y*yx*f2*f2);
    G[0][o]=a*lx*i2-a3*(Ux+back);fb+=G[0][o];
    double px=pb+P[0][o];ek+=.5*px*px/(a3*a3);double g0=0;for(int w=0;w<6;w++){double d=F[0][nb[w]]-F[0][o];g0+=d*d;}egx+=.25*g0*i2/(a*a);
    eu+=A*(be-e)*(be-e);ef+=eps*(.5*y*(kf+gf*i2/(a*a))+.25*sm*(e-be)*y*f2+.25*la*hh*hh);es+=eps*.5*y*y*(ks+gs*i2/(a*a));h2+=hh;if(hh>h2m)h2m=hh;xm2+=(double)F[0][o]*F[0][o];}}}
  double tot=(ek+eu+egx+ef+es)/n,H=sqrt(fmax(tot,0)/3);fb/=n;h2/=n;
  if(t>=next-1e-9){printf("%.2f %.4f %.5f %.5e %.4e %.4e %.4e %.4e %.3e\n",t,a,xb,tot,ef/n/tot,es/n/tot,sqrt(h2),sqrt(h2m),sqrt(xm2/n));fflush(stdout);next+=1;}
  if(!(h2m<1e6)||!(tot>0)){printf("FALLS %.2f\n",t);return 0;}
  /* kick, drift (a with H) */
  pb+=dt*fb;for(int q=0;q<6;q++){R sub=q?0:(R)fb;for(size_t i=0;i<n;i++)P[q][i]+=(R)dt*(G[q][i]-sub);}
  a*=exp(.5*dt*H);double a3=a*a*a;xb+=dt*pb/a3;
  double C2=cosh(k6*(xb+x0h))/c0,S2=sinh(k6*(xb+x0h))/c0;
  for(size_t i=0;i<n;i++){F[0][i]+=(R)(dt*P[0][i]/a3);double r=k6*F[0][i];double y=C2*(1+r*r/2)+S2*r*(1+r*r/6);R w=(R)(dt/(a3*y));for(int q=1;q<5;q++)F[q][i]+=w*P[q][i];F[5][i]+=(R)(dt/(a3*y*y))*P[5][i];}
  a*=exp(.5*dt*H);t+=dt;}
 printf("STAYS %.2f\n",t);return 0;}
