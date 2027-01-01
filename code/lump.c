/* One round lump of the Higgs relation in the shaken, growing room, along its radius only. Same law and units as shake_grid.c.   gcc -O3 -march=native -shared -fPIC -o lump.so lump.c -lm
   d/dt(a^3 y F') = a y (F'' + 2 F'/r) - a^3 (c(t) + lam(h) y^2 F^2 + warm(t) y) F ; h = sqrt(y) F.   bottom > 0: a term h^6 that makes a floor behind the hill near that h, so that the edge can be followed */
#include <math.h>
#include <stdlib.h>
static const double k6=0.81649658092772603;
/* returns the time of running away (h > stop) or -1 ; rows: t, a, h in the middle, place where h = mark, conformal time */
double lump(int n,double dr,double cfl,double t0,double t1,const double*bg,double*F,double*V,double loss,double y2top,double warm,double bottom,double stop,double mark,int nrow,double*rows,int*got,const double*wt,int nwt,double dwt){      /* wt: a table of warm against time, every dwt beats, added to the fixed one */
 double A=bg[0],e=bg[1],sm=bg[2],x0h=bg[3],l0=bg[4],l1=bg[5],l2=bg[6],x=bg[7],vx=bg[8],a=bg[9],c0=cosh(k6*x0h),t=t0,eta=0,next=t0,dtr=(t1-t0)/nrow;*got=0;
 double*P=malloc(n*sizeof(double)),*G=malloc(n*sizeof(double));double y=cosh(k6*(x+x0h))/c0;for(int i=0;i<n;i++)P[i]=a*a*a*y*V[i];double run=-1;
 while(t<t1){double b=sinh(k6*(x+x0h));y=cosh(k6*(x+x0h))/c0;double cm=.5*sm*(e-b)*y,top=0,hm=0;for(int i=0;i<n;i++){double h2=y*F[i]*F[i];if(h2>hm)hm=h2;}hm=sqrt(hm);
  double dt=cfl*dr*a;if(dt>.02)dt=.02;{double w=sqrt(fabs(l0+l1*log(hm+1e-3)+l2*pow(log(hm+1e-3),2))*3)*hm;if(w*dt>.1)dt=.1/w;if(bottom>0&&hm>bottom*.3){double q=.02/(sqrt(.01)*bottom);if(dt>q)dt=q;}}
  if(t>=next&&*got<nrow){double R=0;for(int i=n-1;i>0;i--)if(sqrt(y)*fabs(F[i])>mark){R=(i+.5)*dr;break;}double*q=rows+5*(*got);q[0]=t;q[1]=a;q[2]=sqrt(y)*F[0];q[3]=R;q[4]=eta;(*got)++;next+=dtr;}
  if(hm>stop){run=t;break;}
  double w0=sqrt(fabs(cm/y)),T2=(warm+(nwt?wt[(int)(t/dwt)<nwt?(int)(t/dwt):nwt-1]:0))/(a*a);          /* weight from warmth: warm = its square x size^2 */
  for(int i=0;i<n;i++){double f=F[i],rp=(i+1)*dr,rm=i*dr,r=(i+.5)*dr,fp=i<n-1?F[i+1]:f,fm=i?F[i-1]:f,lap=(rp*rp*(fp-f)-rm*rm*(f-fm))/(r*r*dr*dr),h2=y*f*f,l=.5*log(h2+1e-6),la=l0+l*(l1+l*l2);
   if(bottom>0)la+=.006*h2/(bottom*bottom);
   G[i]=a*y*lap-a*a*a*(cm+la*y*h2+T2*y)*f;double z=1;if(loss>0&&2*sqrt(y2top*h2/2)<w0)z=exp(-loss*w0*dt);P[i]=z*(P[i]+dt*G[i]);}
  for(int s=0;s<2;s++){double d=dt/4;for(int q=0;q<2;q++){double U=sinh(k6*(x+x0h))-e,H=sqrt((vx*vx/2+A*U*U)/3);vx=(vx-d*2*A*U*k6*cosh(k6*(x+x0h)))/(1+3*H*d);x+=d*vx;U=sinh(k6*(x+x0h))-e;H=sqrt((vx*vx/2+A*U*U)/3);a*=exp(H*d);}
   if(s==0){double ym=cosh(k6*(x+x0h))/c0,w=dt/(a*a*a*ym);for(int i=0;i<n;i++)F[i]+=w*P[i];eta+=dt/a;}}
  t+=dt;}
 y=cosh(k6*(x+x0h))/c0;for(int i=0;i<n;i++)V[i]=P[i]/(a*a*a*y);free(P);free(G);return run;}
