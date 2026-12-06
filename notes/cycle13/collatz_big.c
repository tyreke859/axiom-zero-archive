// Cycle 13 / T04: sigma_T (accelerated map T(n)=n/2 or (3n+1)/2) to 1.
// Mode A: exhaustive n<=N with uint16 cache, per-decade mean & variance of sigma_T and of sigma_T - K*ln n.
// Mode B: random samples (uniform in [10^d, 10^(d+1)) ) for d up to 18, __int128 arithmetic.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <string.h>
typedef unsigned __int128 u128;
static const double K = 6.952118993564414; // 2/ln(4/3)
static int sigT(u128 x){ int s=0; while(x!=1){ if(x&1) x=(3*x+1)>>1; else x>>=1; s++; } return s; }
// splitmix64
static uint64_t st=0x9E3779B97F4A7C15ULL;
static uint64_t rnd(void){ uint64_t z=(st+=0x9E3779B97F4A7C15ULL); z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL; z=(z^(z>>27))*0x94D049BB133111EBULL; return z^(z>>31);}
int main(int argc,char**argv){
  if(argc>1 && !strcmp(argv[1],"A")){
    uint64_t N=strtoull(argv[2],0,10);
    uint16_t *c=calloc(N+1,2); if(!c){puts("oom");return 1;}
    // decades: [10^d,10^(d+1))
    double S[20]={0},S2[20]={0},D[20]={0},D2[20]={0}; uint64_t cnt[20]={0};
    uint64_t *path=malloc(sizeof(uint64_t)*4096);
    for(uint64_t n=2;n<=N;n++){
      if(!c[n]){
        int len=0; u128 x=n; int base;
        while(1){ if(x<=N && (x==1 || c[(uint64_t)x])){ base = (x==1)?0:c[(uint64_t)x]; break;}
          path[len++]=(uint64_t)x; if(x&1) x=(3*x+1)>>1; else x>>=1; }
        for(int i=len-1,k=1;i>=0;i--,k++){ if(path[i]<=N) c[path[i]]=base+k; }
      }
      int d=(int)floor(log10((double)n)+1e-12); double s=c[n], dv=s-K*log((double)n);
      S[d]+=s;S2[d]+=s*s;D[d]+=dv;D2[d]+=dv*dv;cnt[d]++;
    }
    for(int d=0;d<20;d++) if(cnt[d]){ double m=S[d]/cnt[d], v=S2[d]/cnt[d]-m*m, md=D[d]/cnt[d], vd=D2[d]/cnt[d]-md*md;
      printf("A d=%d n=%llu mean=%.5f var=%.4f meanDev=%.5f varDev=%.4f\n",d,(unsigned long long)cnt[d],m,v,md,vd);}
    // spot checks
    printf("A check sigT(27)=%d cache=%d sigT(97)=%d\n",sigT(27),c[27],c[97]);
    return 0;
  } else {
    int M=atoi(argv[2]); uint64_t seed=strtoull(argv[3],0,10); st^=seed;
    for(int d=3; d<=18; d++){
      double lo=pow(10,d); double S=0,S2=0,D=0,D2=0,L=0;
      for(int i=0;i<M;i++){
        // log-uniform? no: uniform in decade
        uint64_t span=(uint64_t)(9*lo); uint64_t n=(uint64_t)lo + rnd()%span;
        int s=sigT((u128)n); double dv=s-K*log((double)n);
        S+=s;S2+=(double)s*s;D+=dv;D2+=dv*dv;L+=log((double)n);
      }
      double m=S/M,v=S2/M-m*m,md=D/M,vd=D2/M-md*md;
      printf("B d=%d M=%d meanLn=%.4f mean=%.4f var=%.3f meanDev=%.4f seDev=%.4f varDev=%.3f\n",d,M,L/M,m,v,md,sqrt(vd/M),vd);
    }
  }
}
