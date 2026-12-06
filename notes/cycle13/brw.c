// Pure 3x+1 biased random walk model (Kontorovich-Lagarias BRW): Z0=ln n, steps -ln2 or ln(3/2) w.p. 1/2; stop at Z<=0.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
static uint64_t st=0x77ULL;
static uint64_t rnd(void){ uint64_t z=(st+=0x9E3779B97F4A7C15ULL); z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL; z=(z^(z>>27))*0x94D049BB133111EBULL; return z^(z>>31);}
int main(int argc,char**argv){ int M=atoi(argv[1]); const double K=6.952118993564414,a=log(1.5),b=-log(2.0);
 for(int d=4; d<=18; d+=2){ double z0=log(5.5*pow(10,d)); double S=0,S2=0,U=0;
  for(int i=0;i<M;i++){ double z=z0; int k=0; uint64_t r=0; int bits=0;
    while(z>0){ if(!bits){r=rnd();bits=64;} z+= (r&1)?a:b; r>>=1; bits--; k++; }
    S+=k;S2+=(double)k*k;U+=-z; }
  double m=S/M,v=S2/M-m*m; printf("BRW lnN=%.4f mean=%.4f dev=%.4f se=%.4f var=%.2f var/ln=%.3f E[undershoot]=%.4f pred_dev=E[u]*K=%.4f\n",z0,m,m-K*z0,sqrt(v/M),v,v/z0,U/M,U/M*K);}
}
