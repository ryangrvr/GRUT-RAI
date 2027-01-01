/* The Higgs relation (four parts) with the three carriers of the weak force AND the one that belongs to y (electricity), shaken by the swing, on a grid. Made from shake_gauge.c.
   The fourth carrier turns the relation from the other side: z = U f V, V = exp(k th), th = -gy dx B/2, without the squeeze of a ring (plain angles). Same hill and units as shake_grid.c ; the swing and the room run ahead alone, since the shares in the others stay below 1e-6.
   links U = exp(-i g dx A.sigma/2), all things as q0 + i q.sigma.   gcc -O3 -march=native -ffast-math -o shake_all shake_all.c -lm ; ./shake_all N L tend dt g loss gy < numbers and start */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef float R;typedef struct{R a,b,c,d;}Q;static int N;
static inline Q mul(Q p,Q q){Q r={p.a*q.a-p.b*q.b-p.c*q.c-p.d*q.d,p.a*q.b+q.a*p.b-(p.c*q.d-p.d*q.c),p.a*q.c+q.a*p.c-(p.d*q.b-p.b*q.d),p.a*q.d+q.a*p.d-(p.b*q.c-p.c*q.b)};return r;}
static inline Q cj(Q p){Q r={p.a,-p.b,-p.c,-p.d};return r;}
#define ID(i,j,k) ((size_t)(((i)*N+(j))*N+(k)))
int main(int c,char**v){N=atoi(v[1]);double L=atof(v[2]),tend=atof(v[3]),dt=atof(v[4]),g=atof(v[5]),top=c>6?atof(v[6]):0,gy=c>7?atof(v[7]):0,snap=c>8?atof(v[8]):-1,y2top=c>10?atof(v[10]):0,dx=L/N;size_t n=(size_t)N*N*N;double P[10];if(fread(P,8,10,stdin)!=10)return 1;double A=P[0],e=P[1],sm=P[2],x0h=P[4],l0=P[5],l1=P[6],l2=P[7],x=P[8],vx=P[9];const double k6=sqrt(2./3),c0=cosh(k6*x0h);
 Q*f=malloc(n*sizeof(Q)),*p=malloc(n*sizeof(Q)),*G=malloc(n*sizeof(Q)),*U[3];R*E[3];for(int q=0;q<3;q++){U[q]=malloc(n*sizeof(Q));E[q]=malloc(3*n*sizeof(R));}
 R*T[3],*B[3];Q*V[3],*S_=calloc(n,sizeof(Q));for(int q=0;q<3;q++){T[q]=malloc(n*sizeof(R));B[q]=malloc(n*sizeof(R));V[q]=malloc(n*sizeof(Q));}
 if(fread(f,sizeof(Q),n,stdin)!=n||fread(p,sizeof(Q),n,stdin)!=n)return 2;for(int q=0;q<3;q++)if(fread(U[q],sizeof(Q),n,stdin)!=n||fread(E[q],sizeof(R),3*n,stdin)!=3*n)return 3;
 for(int q=0;q<3;q++){if(fread(T[q],sizeof(R),n,stdin)!=n||fread(B[q],sizeof(R),n,stdin)!=n)return 4;for(size_t o=0;o<n;o++){Q z={cosf(T[q][o]),0,0,sinf(T[q][o])};V[q][o]=z;}}
 double a=1,t=0,next=0;int steps=(int)(tend/dt+.5),gauge=g>0,el=gy>0;
 for(int it=0;it<=steps;it++){double y=cosh(k6*(x+x0h))/c0,b=sinh(k6*(x+x0h)),cm=.5*sm*(e-b)*y,h2=0,h2m=0,ee=0,eb=0,ye=0,yb=0,i2=1/(dx*dx);
  for(int i=0;i<N;i++){int ip=(i+1)%N,im=(i+N-1)%N;for(int j=0;j<N;j++){int jp=(j+1)%N,jm=(j+N-1)%N;for(int k=0;k<N;k++){int kp=k+1==N?0:k+1,km=k?k-1:N-1;size_t o=ID(i,j,k),up[3]={ID(ip,j,k),ID(i,jp,k),ID(i,j,kp)},dn[3]={ID(im,j,k),ID(i,jm,k),ID(i,j,km)};Q F=f[o],S={0,0,0,0};
   for(int q=0;q<3;q++){Q z=f[up[q]],w=f[dn[q]];if(gauge){z=mul(U[q][o],z);w=mul(cj(U[q][dn[q]]),w);}if(el){z=mul(z,V[q][o]);w=mul(w,cj(V[q][dn[q]]));}S.a+=z.a+w.a;S.b+=z.b+w.b;S.c+=z.c+w.c;S.d+=z.d+w.d;}
   double f2=(double)F.a*F.a+(double)F.b*F.b+(double)F.c*F.c+(double)F.d*F.d,hh=y*f2,l=.5*log(hh+1e-6),la=l0+l*(l1+l*l2);R m1=a*y*i2,m2=6*m1+a*a*a*(cm+la*y*y*f2);
   G[o].a=m1*S.a-m2*F.a;G[o].b=m1*S.b-m2*F.b;G[o].c=m1*S.c-m2*F.c;G[o].d=m1*S.d-m2*F.d;h2+=hh;if(hh>h2m)h2m=hh;
   if(gauge){R cg=2/(a*g*dx*dx*dx),ch=a*y*g/(2*dx);
    for(int q=0;q<3;q++){Q W={0,0,0,0};size_t u=up[q];
     for(int r=0;r<3;r++)if(r!=q){size_t ur=up[r],dr=dn[r],udr;int I=(int)(u/((size_t)N*N)),J=(int)((u/N)%N),K=(int)(u%N);if(r==0)I=(I+N-1)%N;else if(r==1)J=(J+N-1)%N;else K=(K+N-1)%N;udr=ID(I,J,K);
      Q s1=mul(mul(U[r][u],cj(U[q][ur])),cj(U[r][o])),s2=mul(mul(cj(U[r][udr]),cj(U[q][dr])),U[r][dr]);W.a+=s1.a+s2.a;W.b+=s1.b+s2.b;W.c+=s1.c+s2.c;W.d+=s1.d+s2.d;if(r>q)eb+=1-mul(U[q][o],s1).a;}
     Q z=mul(U[q][o],W),w=mul(U[q][o],f[u]);if(el)w=mul(w,V[q][o]);w=mul(w,cj(F));R*e_=E[q]+3*o;ee+=(double)e_[0]*e_[0]+(double)e_[1]*e_[1]+(double)e_[2]*e_[2];e_[0]+=dt*(cg*z.b+ch*w.b);e_[1]+=dt*(cg*z.c+ch*w.c);e_[2]+=dt*(cg*z.d+ch*w.d);}}
   if(el){R cg=2/(a*gy*dx*dx*dx),ch=a*y*gy/(2*dx);for(int q=0;q<3;q++){size_t u=up[q];double th=0;for(int r=0;r<3;r++)if(r!=q){size_t ur=up[r],dr=dn[r],udr;int I=(int)(u/((size_t)N*N)),J=(int)((u/N)%N),K=(int)(u%N);if(r==0)I=(I+N-1)%N;else if(r==1)J=(J+N-1)%N;else K=(K+N-1)%N;udr=ID(I,J,K);
      R t1=T[q][o]+T[r][u]-T[q][ur]-T[r][o],t2=T[q][dr]+T[r][udr]-T[q][o]-T[r][dr];th+=t1-t2;if(r>q)yb+=t1*t1/2;}
     Q z=f[u];if(gauge)z=mul(U[q][o],z);z=mul(z,V[q][o]);z=mul(cj(F),z);ye+=(double)B[q][o]*B[q][o];B[q][o]+=dt*(cg*th+ch*z.d);}}
  }}}
  h2/=n;if(t>=next-1e-9){printf("%.2f %.4f %.5f %.4e %.4e %.4e %.4e %.4e %.4e\n",t,a,x,sqrt(h2),sqrt(h2m),ee/n/(2*pow(a,4)),4*eb/n/(g*g*pow(dx*a,4)+1e-30),ye/n/(2*pow(a,4)),4*yb/n/(gy*gy*pow(dx*a,4)+1e-30));fflush(stdout);next+=1;}
  if(snap>=0&&t>=snap-1e-9){FILE*q=fopen(v[9],"wb");double s_[6]={t,a,x,vx,y,N};fwrite(s_,8,6,q);fwrite(f,sizeof(Q),n,q);fwrite(p,sizeof(Q),n,q);fclose(q);snap=-1;}
  if(!(h2m<1e6)){printf("FALLS %.2f\n",t);return 0;}
  /* loss into top quarks. top >= 0: a fixed rate. Below 0: its number x the beat of the relation at this moment, and, if y2top > 0, only where a pair of them is light enough. The charge that goes with it is kept on the books at its place (after the third reviewer, AInstein) */
  {double w0=sqrt(fabs(.5*sm*(e-b))),rate=top>=0?top:-top*w0;R z0=exp(-rate*dt);Q kk={0,0,0,1};for(size_t o=0;o<n;o++){p[o].a+=dt*G[o].a;p[o].b+=dt*G[o].b;p[o].c+=dt*G[o].c;p[o].d+=dt*G[o].d;if(rate>0){Q F=f[o],w=p[o];R z=z0;
     if(y2top>0){double h2_=y*((double)F.a*F.a+(double)F.b*F.b+(double)F.c*F.c+(double)F.d*F.d);if(2*sqrt(y2top*h2_/2)>=w0)z=1;}
     if(z<1){R u=1-z;if(gauge){S_[o].b+=u*(-g/2*(-w.a*F.b+w.b*F.a-(F.c*w.d-F.d*w.c)));S_[o].c+=u*(-g/2*(-w.a*F.c+w.c*F.a-(F.d*w.b-F.b*w.d)));S_[o].d+=u*(-g/2*(-w.a*F.d+w.d*F.a-(F.b*w.c-F.c*w.b)));}if(el){Q q=mul(F,kk);S_[o].a+=u*gy/2*(q.a*w.a+q.b*w.b+q.c*w.c+q.d*w.d);}p[o].a*=z;p[o].b*=z;p[o].c*=z;p[o].d*=z;}}}}
  /* swing and room, 4 small steps */
  for(int z=0;z<2;z++){double d=dt/4;for(int s=0;s<2;s++){double H=sqrt((vx*vx/2+A*pow(sinh(k6*(x+x0h))-e,2))/3);vx=(vx-d*2*A*(sinh(k6*(x+x0h))-e)*k6*cosh(k6*(x+x0h)))/(1+3*H*d);x+=d*vx;H=sqrt((vx*vx/2+A*pow(sinh(k6*(x+x0h))-e,2))/3);a*=exp(H*d);}
   if(z==0){double ym=cosh(k6*(x+x0h))/c0;R w=dt/(a*a*a*ym);for(size_t o=0;o<n;o++){f[o].a+=w*p[o].a;f[o].b+=w*p[o].b;f[o].c+=w*p[o].c;f[o].d+=w*p[o].d;}
    if(gauge)for(int q=0;q<3;q++)for(size_t o=0;o<n;o++){R*e_=E[q]+3*o;R s=-g*dx*dt/(2*a),b1=s*e_[0],b2=s*e_[1],b3=s*e_[2],m=b1*b1+b2*b2+b3*b3;Q r={1-m/2+m*m/24,b1*(1-m/6),b2*(1-m/6),b3*(1-m/6)};r=mul(r,U[q][o]);R nn=1/sqrtf(r.a*r.a+r.b*r.b+r.c*r.c+r.d*r.d);r.a*=nn;r.b*=nn;r.c*=nn;r.d*=nn;U[q][o]=r;}
    if(el)for(int q=0;q<3;q++)for(size_t o=0;o<n;o++){T[q][o]+=-gy*dx*dt/(2*a)*B[q][o];Q z_={cosf(T[q][o]),0,0,sinf(T[q][o])};V[q][o]=z_;}}}
  t+=dt;}
 printf("STAYS %.2f\n",t);
 /* does each place still give out as much as its charge says? */
 if(gauge){double num=0,den=0;for(int i=0;i<N;i++)for(int j=0;j<N;j++)for(int k=0;k<N;k++){size_t o=ID(i,j,k),dn[3]={ID((i+N-1)%N,j,k),ID(i,(j+N-1)%N,k),ID(i,j,(k+N-1)%N)};double d[3]={0,0,0},C[3];for(int q=0;q<3;q++){R*e_=E[q]+3*o,*w=E[q]+3*dn[q];Q z={0,w[0],w[1],w[2]};z=mul(mul(cj(U[q][dn[q]]),z),U[q][dn[q]]);d[0]+=(e_[0]-z.b)/dx;d[1]+=(e_[1]-z.c)/dx;d[2]+=(e_[2]-z.d)/dx;}
   Q F=f[o],w=p[o];C[0]=-g/2*(-w.a*F.b+w.b*F.a-(F.c*w.d-F.d*w.c));C[1]=-g/2*(-w.a*F.c+w.c*F.a-(F.d*w.b-F.b*w.d));C[2]=-g/2*(-w.a*F.d+w.d*F.a-(F.b*w.c-F.c*w.b));{double k_[3]={S_[o].b,S_[o].c,S_[o].d};for(int s=0;s<3;s++){num+=pow(d[s]+C[s]+k_[s],2);den+=d[s]*d[s]+pow(C[s]+k_[s],2);}}}
  printf("GAUSS %.2e\n",sqrt(num/den));}
 if(el){double num=0,den=0;Q kk={0,0,0,1};for(int i=0;i<N;i++)for(int j=0;j<N;j++)for(int k=0;k<N;k++){size_t o=ID(i,j,k),dn[3]={ID((i+N-1)%N,j,k),ID(i,(j+N-1)%N,k),ID(i,j,(k+N-1)%N)};double d=0;for(int q=0;q<3;q++)d+=(B[q][o]-B[q][dn[q]])/dx;Q z=mul(f[o],kk),w=p[o];double C=gy/2*(z.a*w.a+z.b*w.b+z.c*w.c+z.d*w.d);C+=S_[o].a;num+=pow(d-C,2);den+=d*d+C*C;}
  printf("GYAUSS %.2e\n",sqrt(num/den));}
 return 0;}
