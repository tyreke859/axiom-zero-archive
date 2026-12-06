// Cycle 22 / T04 / H4.5: are per-decade mean deviations dev = sigma_T - K ln n reproducible structure?
// Independent RNG: xoshiro256** per thread, seeded from /dev/urandom (seed printed). OpenMP.
// Usage: ./h45 M [hexseed]   -> per-decade (d=3..18) mean dev, se; plus dev binned by frac(log2 n) pooled over d>=6.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <omp.h>
typedef unsigned __int128 u128;
static const double K = 6.952118993564414;
static inline int sigT(u128 x){ int s=0; while(x!=1){ if(x&1) x=(3*x+1)>>1; else x>>=1; s++; } return s; }
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
typedef struct{uint64_t s[4];} xo;
static inline uint64_t nx(xo*r){uint64_t*s=r->s;uint64_t res=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return res;}
static uint64_t sm(uint64_t*x){uint64_t z=(*x+=0x9E3779B97F4A7C15ULL);z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL;z=(z^(z>>27))*0x94D049BB133111EBULL;return z^(z>>31);}
#define NB 16
int main(int argc,char**argv){
  long M=atol(argv[1]); uint64_t seed;
  if(argc>2) seed=strtoull(argv[2],0,16); else {FILE*f=fopen("/dev/urandom","rb"); fread(&seed,8,1,f); fclose(f);}
  printf("seed=%016llx M=%ld threads=%d\n",(unsigned long long)seed,M,omp_get_max_threads());
  double FB[NB]={0},FB2[NB]={0}; long FC[NB]={0};
  for(int d=3; d<=18; d++){
    double lo=pow(10,d); uint64_t base=1; for(int i=0;i<d;i++) base*=10; uint64_t span=9*base;
    double D=0,D2=0;
    #pragma omp parallel reduction(+:D,D2)
    { xo r; uint64_t x=seed^(0x1234567ULL*(d+1))^((uint64_t)omp_get_thread_num()<<40); for(int i=0;i<4;i++) r.s[i]=sm(&x);
      double fb[NB]={0},fb2[NB]={0}; long fc[NB]={0};
      #pragma omp for
      for(long i=0;i<M;i++){
        uint64_t u=nx(&r); uint64_t n = base + (uint64_t)(((u128)u*span)>>64); // unbiased-ish multiply-shift
        int s=sigT((u128)n); double ln=log((double)n), dv=s-K*ln; D+=dv; D2+=dv*dv;
        if(d>=6){ double l2=ln/M_LN2; int b=(int)((l2-floor(l2))*NB); fb[b]+=dv; fb2[b]+=dv*dv; fc[b]++; }
      }
      #pragma omp critical
      for(int b=0;b<NB;b++){FB[b]+=fb[b];FB2[b]+=fb2[b];FC[b]+=fc[b];}
    }
    double m=D/M, v=D2/M-m*m; printf("d=%d meanDev=%.5f seDev=%.5f\n",d,m,sqrt(v/M)); fflush(stdout);
    (void)lo;
  }
  for(int b=0;b<NB;b++){double m=FB[b]/FC[b],v=FB2[b]/FC[b]-m*m; printf("frac2bin=%d n=%ld meanDev=%.5f seDev=%.5f\n",b,FC[b],m,sqrt(v/FC[b]));}
}
