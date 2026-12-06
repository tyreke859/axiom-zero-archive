// empirical characteristic function of c' = c/ln2 at harmonics k (real map, or brwx), per window
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <omp.h>
typedef unsigned __int128 u128;
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
typedef struct{uint64_t s[4];} xo;
static inline uint64_t nx(xo*r){uint64_t*s=r->s;uint64_t res=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return res;}
static uint64_t sm(uint64_t*x){uint64_t z=(*x+=0x9E3779B97F4A7C15ULL);z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL;z=(z^(z>>27))*0x94D049BB133111EBULL;return z^(z>>31);}
static const int KS[]={5,12,17,24,29,41,53,65,94,106}; enum{NK=10};
int main(int argc,char**argv){ int brwx=!strcmp(argv[1],"brwx"); double LO=atof(argv[2]),HI=atof(argv[3]); long M=atol(argv[4]); double W=0.25;
  double cs[NK]={0},sn[NK]={0}; const double l2=log(2),l3=log(3);
  #pragma omp parallel reduction(+:cs[:NK],sn[:NK])
  { xo r; uint64_t x=0x1234^((uint64_t)omp_get_thread_num()<<40)^(uint64_t)(LO*1000); for(int i=0;i<4;i++) r.s[i]=sm(&x);
    #pragma omp for
    for(long i=0;i<M;i++){ double u=(nx(&r)>>11)*0x1.0p-53; double L2=LO+(HI-LO)*u; double c=0;
      if(!brwx){ uint64_t n=(uint64_t)exp2(L2); int fl=(int)floor(L2); if(fl>52) n^=(nx(&r)&((1ULL<<(fl-52))-1)); u128 y=n;
        while(y!=1){ if(y&1){ c+=log1p(1.0/(3.0*(double)y)); y=(3*y+1)>>1; } else y>>=1; } }
      else { double ln=L2*l2,Z; for(;;){ Z=ln; while(Z>0){ if(nx(&r)>>63) Z+=l3-l2; else Z-=l2; } if(-Z<W) break; } c=-Z; }
      double cp=c/l2; for(int j=0;j<NK;j++){ cs[j]+=cos(2*M_PI*KS[j]*cp); sn[j]+=sin(2*M_PI*KS[j]*cp); } } }
  printf("%s %g",argv[1],LO); for(int j=0;j<NK;j++) printf(" %d:%.4f",KS[j],hypot(cs[j],sn[j])/M); printf("\n"); }
