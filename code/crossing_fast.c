/* A closed world that begins at its smallest and at rest: how long is its burst? The same law as in bridge_start.py, by a third way (Dormand and Prince, fifth order, step chosen by the error).   gcc -O3 -shared -fPIC -o crossing_fast.so crossing_fast.c -lm */
#include <math.h>
static const double k=0.81649658092772603;
static void F(const double*y,double e,double U0,double*d){double s=sinh(k*y[0])-e,U=s*s/U0;d[0]=y[1];d[1]=-3*y[3]*y[1]-2*s*k*cosh(k*y[0])/U0;d[2]=y[3];d[3]=(U-y[1]*y[1])/3-y[3]*y[3];}
static double G(const double*y,double e,double U0){double s=sinh(k*y[0])-e;return s*s/U0-y[1]*y[1];}
/* longest stretch of speeding up ; *back = 1 if it turns back first */
double burst(double b0,double e,double tol,int*back){static const double a[7][6]={{0},{1/5.},{3/40.,9/40.},{44/45.,-56/15.,32/9.},{19372/6561.,-25360/2187.,64448/6561.,-212/729.},{9017/3168.,-355/33.,46732/5247.,49/176.,-5103/18656.},{35/384.,0,500/1113.,125/192.,-2187/6784.,11/84.}},er[7]={71/57600.,0,-71/16695.,71/1920.,-17253/339200.,22/525.,-1/40.};
 double y[4]={asinh(b0)/k,0,0,0},U0=(b0-e)*(b0-e),K[7][4],h=1e-3,t=0,from=0,best=0;int up=1;*back=0;F(y,e,U0,K[0]);
 for(long it=0;it<4000000&&t<6000;it++){double z[4],E=0;for(int s=1;s<7;s++){for(int i=0;i<4;i++){z[i]=y[i];for(int j=0;j<s;j++)z[i]+=h*a[s][j]*K[j][i];}F(z,e,U0,K[s]);}
  for(int i=0;i<4;i++){double q=0;for(int s=0;s<7;s++)q+=er[s]*K[s][i];q*=h/(tol*(1+fabs(z[i])));E+=q*q;}E=sqrt(E/4);
  if(E<=1){double g=G(z,e,U0),g0=G(y,e,U0),w=(g0==g)?1:fabs(g0)/(fabs(g0)+fabs(g)),nc=y[2]+w*(z[2]-y[2]);t+=h;for(int i=0;i<4;i++){y[i]=z[i];K[0][i]=K[6][i];}
   if(up&&g<0){if(nc-from>best)best=nc-from;up=0;if(y[2]>3)return best;}else if(!up&&g>0){from=nc;up=1;}
   if(t>.05&&y[3]<0){*back=1;if(up&&y[2]-from>best)best=y[2]-from;return best;}}
  double c=E>0?.9*pow(E,-.2):5;h*=c<.2?.2:c>5?5:c;if(h>2)h=2;}
 if(up&&y[2]-from>best)best=y[2]-from;return best;}
