// Cycle 22 / T04: fine structure of dev = sigma_T - K ln n vs frac(log2 n); BRW control; log10 control.
// n log-uniform in [2^LO, 2^HI). Mode real: true accelerated Collatz map. Mode brw: Z0=ln n, Z += ln3 - ln2 (p=1/2) or -ln2, stop Z<=0.
// Usage: ./h45b real|brw LO HI M seedhex
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <omp.h>
typedef unsigned __int128 u128;
static const double K = 6.952118993564414;
static inline int sigT(u128 x){ int s=0; while(x!=1){ if(x&1) x=(3*x+1)>>1; else x>>=1; s++; } return s; }
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
typedef struct{uint64_t s[4];} xo;
static inline uint64_t nx(xo*r){uint64_t*s=r->s;uint64_t res=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return res;}
static uint64_t sm(uint64_t*x){uint64_t z=(*x+=0x9E3779B97F4A7C15ULL);z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL;z=(z^(z>>27))*0x94D049BB133111EBULL;return z^(z>>31);}
#define NB 240
int main(int argc,char**argv){
  int brw=!strcmp(argv[1],"brw"); double LO=atof(argv[2]),HI=atof(argv[3]); long M=atol(argv[4]); uint64_t seed=strtoull(argv[5],0,16);
  static double A[NB],A2[NB],B[NB],B2[NB]; static long AC[NB],BC[NB];
  const double l2=log(2), l3=log(3);
  #pragma omp parallel
  { xo r; uint64_t x=seed^((uint64_t)omp_get_thread_num()<<40); for(int i=0;i<4;i++) r.s[i]=sm(&x);
    double a[NB]={0},a2[NB]={0},b[NB]={0},b2[NB]={0}; long ac[NB]={0},bc[NB]={0};
    #pragma omp for
    for(long i=0;i<M;i++){
      double u=(nx(&r)>>11)*0x1.0p-53; double L2=LO+(HI-LO)*u; double ln,dv;
      if(!brw){ uint64_t n=(uint64_t)exp2(L2); int fl=(int)floor(L2); if(fl>52) n^=(nx(&r)&((1ULL<<(fl-52))-1)); if(n<2) n=2; ln=log((double)n); L2=ln/l2; dv=sigT((u128)n)-K*ln; }
      else { ln=L2*l2; double Z=ln; int s=0; while(Z>0){ uint64_t q=nx(&r); Z += (q>>63)? (l3-l2) : -l2; s++; } dv=s-K*ln; }
      int ia=(int)((L2-floor(L2))*NB); double L10=ln/log(10); int ib=(int)((L10-floor(L10))*NB);
      a[ia]+=dv;a2[ia]+=dv*dv;ac[ia]++; b[ib]+=dv;b2[ib]+=dv*dv;bc[ib]++;
    }
    #pragma omp critical
    for(int k=0;k<NB;k++){A[k]+=a[k];A2[k]+=a2[k];AC[k]+=ac[k];B[k]+=b[k];B2[k]+=b2[k];BC[k]+=bc[k];}
  }
  for(int k=0;k<NB;k++){ double m=A[k]/AC[k],v=A2[k]/AC[k]-m*m,mb=B[k]/BC[k],vb=B2[k]/BC[k]-mb*mb;
    printf("%d %.6f %.6f %.6f %.6f\n",k,m,sqrt(v/AC[k]),mb,sqrt(vb/BC[k])); }
}
