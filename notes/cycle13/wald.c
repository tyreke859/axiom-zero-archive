// Decompose sigma_T(n) = tau_m(n) + sigma_T(y), y = first iterate < m. Test Wald identity above m.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
typedef unsigned __int128 u128;
static const double K=6.952118993564414; static const double MU=-0.14384103622589045;
static uint64_t st=0x1234567ULL;
static uint64_t rnd(void){ uint64_t z=(st+=0x9E3779B97F4A7C15ULL); z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL; z=(z^(z>>27))*0x94D049BB133111EBULL; return z^(z>>31);}
static int sigT(u128 x){int s=0; while(x!=1){ if(x&1)x=(3*x+1)>>1; else x>>=1; s++;} return s;}
int main(int argc,char**argv){
  int d=atoi(argv[1]); double m=atof(argv[2]); int M=atoi(argv[3]); st^=atoll(argv[4]);
  double lo=pow(10,d); uint64_t span=(uint64_t)(9*lo);
  double St=0,St2=0,Sly=0,Sln=0,Sdy=0,R=0,R2=0,Sodd=0,Splus=0;
  for(int i=0;i<M;i++){
    uint64_t n=(uint64_t)lo+rnd()%span; u128 x=n; int t=0,odd=0; double plus=0;
    while((double)x>=m){ if(x&1){ plus+=log1p(1.0/(3.0*(double)x)); x=(3*x+1)>>1; odd++;} else x>>=1; t++; }
    double ly=log((double)x), ln=log((double)n); int sy=sigT(x);
    double r=t-(ln-ly)/(-MU);
    St+=t;Sly+=ly;Sln+=ln;Sdy+=sy-K*ly;R+=r;R2+=r*r;Sodd+=(double)odd/t;Splus+=plus;
  }
  double Rm=R/M, Rse=sqrt((R2/M-Rm*Rm)/M);
  printf("d=%d m=%.0f M=%d E[tau]=%.4f E[ln n]=%.4f E[ln y]=%.4f ln m=%.4f WaldResid=%.4f se=%.4f E[dev(y)]=%.4f oddFrac=%.5f E[sum log1p(1/3x)]=%.3e\n",
    d,m,M,St/M,Sln/M,Sly/M,log(m),Rm,Rse,Sdy/M,Sodd/M,Splus/M);
}
