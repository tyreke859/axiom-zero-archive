// Cycle 17 / T11 H11.6: driven Poisson branching (immigration h per step),
// activity series A_t; frames of k steps; avalanche = run of nonempty frames.
// Output histograms of frame-lifetime L and size S, and sum S per L.
// usage: binning sigma h steps k seed
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t s[2];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t nxt(void){uint64_t s0=s[0],s1=s[1],r=s0+s1;s1^=s0;s[0]=rotl(s0,55)^s1^(s1<<14);s[1]=rotl(s1,36);return r;}
static inline double U(void){return (nxt()>>11)*(1.0/9007199254740992.0);}
static long pois(double lam){ if(lam<=0)return 0;
  if(lam<30){double L=exp(-lam),p=1;long k=0;do{k++;p*=U();}while(p>L);return k-1;}
  // normal approx w/ continuity for large lam (rare)
  double u1=U(),u2=U(); double z=sqrt(-2*log(u1+1e-300))*cos(6.283185307179586*u2);
  long v=(long)floor(lam+sqrt(lam)*z+0.5); return v<0?0:v;}
#define LMAX 2000
#define SMAX 20000
int main(int argc,char**argv){
  double sig=atof(argv[1]),h=atof(argv[2]); long steps=atol(argv[3]); int K=atoi(argv[4]);
  s[0]=0x9E3779B97F4A7C15ULL^atol(argv[5]); s[1]=0xD1B54A32D192ED03ULL; for(int i=0;i<20;i++)nxt();
  static double hl[LMAX+1],hs[SMAX+1],sumS[LMAX+1];
  long A=0,frame=0; int fi=0; long curL=0,curS=0; long nav=0; long nonempty=0,nfr=0;
  for(long t=0;t<steps;t++){
    A=pois(sig*A)+pois(h);
    frame+=A; fi++;
    if(fi==K){ nfr++;
      if(frame>0){nonempty++; curL++; curS+=frame;}
      else if(curL>0){ nav++; if(curL<=LMAX){hl[curL]++; sumS[curL]+=curS;} if(curS<=SMAX)hs[curS]++; curL=0;curS=0;}
      frame=0; fi=0;}
  }
  printf("# sigma %g h %g steps %ld k %d avalanches %ld frac_nonempty %.5f\n",sig,h,steps,K,nav,(double)nonempty/nfr);
  for(int i=1;i<=LMAX;i++) if(hl[i]>0) printf("L %d %.0f %.6g\n",i,hl[i],sumS[i]);
  for(int i=1;i<=SMAX;i++) if(hs[i]>0) printf("S %d %.0f\n",i,hs[i]);
  return 0;}
