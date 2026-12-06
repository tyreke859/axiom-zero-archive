// Cycle 23 / T04: decompose the frac(log2 n) profile of dev = s - K ln n into odd-count o and endgame c,
// where s ln2 = ln n + o ln3 + c exactly (accelerated map, s = total steps). Controls: BRW (Z += ln(3/2) or -ln2, stop Z<=0)
// and BRWX = BRW conditioned (rejection) on a narrow landing window -Zfinal in [0,W) -- the minimal model with an "exact-landing" constraint.
// Usage: ./h47 real|brw|brwx LO HI M seedhex [W]
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <omp.h>
typedef unsigned __int128 u128;
static const double K = 6.952118993564414;
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
typedef struct{uint64_t s[4];} xo;
static inline uint64_t nx(xo*r){uint64_t*s=r->s;uint64_t res=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return res;}
static uint64_t sm(uint64_t*x){uint64_t z=(*x+=0x9E3779B97F4A7C15ULL);z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL;z=(z^(z>>27))*0x94D049BB133111EBULL;return z^(z>>31);}
#define NB 480
int main(int argc,char**argv){
  int mode=!strcmp(argv[1],"real")?0:(!strcmp(argv[1],"brw")?1:2);
  double LO=atof(argv[2]),HI=atof(argv[3]); long M=atol(argv[4]); uint64_t seed=strtoull(argv[5],0,16); double W=argc>6?atof(argv[6]):0.3;
  static double S[NB][6]; static long C[NB]; double go=0,go2=0,gc=0,gc2=0; long gn=0,rej=0;
  const double l2=log(2), l3=log(3);
  #pragma omp parallel reduction(+:go,go2,gc,gc2,gn,rej)
  { xo r; uint64_t x=seed^((uint64_t)omp_get_thread_num()<<40); for(int i=0;i<4;i++) r.s[i]=sm(&x);
    static __thread double s_[NB][6]; static __thread long c_[NB];
    memset(s_,0,sizeof s_); memset(c_,0,sizeof c_);
    #pragma omp for
    for(long i=0;i<M;i++){
      double u=(nx(&r)>>11)*0x1.0p-53; double L2=LO+(HI-LO)*u; double ln; int s=0,o=0; double c;
      if(mode==0){ uint64_t n=(uint64_t)exp2(L2); int fl=(int)floor(L2); if(fl>52) n^=(nx(&r)&((1ULL<<(fl-52))-1)); if(n<2) n=2;
        ln=log((double)n); L2=ln/l2; u128 y=n; c=0; while(y!=1){ if(y&1){ c+=log1p(1.0/(3.0*(double)y)); y=(3*y+1)>>1; o++; } else y>>=1; s++; } }
      else { ln=L2*l2; double Z; for(;;){ Z=ln; s=0;o=0; while(Z>0){ uint64_t q=nx(&r); if(q>>63){Z+=l3-l2;o++;} else Z-=l2; s++; }
               if(mode==1 || -Z<W) break; rej++; }
             c=-Z; }
      double dv=s-K*ln; int ia=(int)((L2-floor(L2))*NB); if(ia>=NB) ia=NB-1;
      // dev decomposition: s = (ln + o ln3 + c)/ln2 ; dev = [ln(1/ln2 - K)] + o*log2(3) + c/ln2
      s_[ia][0]+=dv; s_[ia][1]+=dv*dv; s_[ia][2]+=o; s_[ia][3]+=(double)o*o; s_[ia][4]+=c; s_[ia][5]+=c*c; c_[ia]++;
      double ores=o-ln*(K/2.0); go+=ores; go2+=ores*ores; gc+=c; gc2+=c*c; gn++;
    }
    #pragma omp critical
    for(int k=0;k<NB;k++){ for(int j=0;j<6;j++) S[k][j]+=s_[k][j]; C[k]+=c_[k]; }
  }
  double mo=go/gn; fprintf(stderr,"# mode %s LO %g HI %g N %ld rej %ld  sd(o - K/2 ln n) %.4f  mean c %.5f sd c %.5f\n",argv[1],LO,HI,gn,rej,sqrt(go2/gn-mo*mo),gc/gn,sqrt(gc2/gn-(gc/gn)*(gc/gn)));
  for(int k=0;k<NB;k++){ double n=C[k]; double m=S[k][0]/n,v=S[k][1]/n-m*m, mo_=S[k][2]/n, vo=S[k][3]/n-mo_*mo_, mc=S[k][4]/n, vc=S[k][5]/n-mc*mc;
    printf("%d %.6f %.6f %.6f %.6f %.6f %.6f %ld\n",k,m,sqrt(v/n),mo_,sqrt(vo/n),mc,sqrt(vc/n),C[k]); }
}
