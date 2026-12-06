// Windowed segmented sieve: histogram of gaps g = p' - p for consecutive primes with upper prime p' in (X0, X1].
// Usage: wsieve X0 X1 nthreads   -> prints "g count" lines, plus total primes. Parallel over sub-windows (OpenMP).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <omp.h>
#define MAXG 2000
typedef uint64_t u64;
static u64 *bp; static size_t nbp;
static int is_prime_slow(u64 n){ if(n<2)return 0; if(n%2==0)return n==2; for(u64 d=3;d*d<=n;d+=2) if(n%d==0) return 0; return 1;}
int main(int argc,char**argv){
  u64 X0=strtoull(argv[1],0,10), X1=strtoull(argv[2],0,10); int nt=atoi(argv[3]);
  u64 lim=(u64)sqrtl((long double)X1)+2;
  char*s=calloc(lim+1,1); nbp=0; bp=malloc(sizeof(u64)*(lim/2+10));
  for(u64 i=3;i<=lim;i+=2) if(!s[i]){ bp[nbp++]=i; for(u64 j=i*i;j<=lim;j+=2*i) s[j]=1; }
  free(s);
  // previous prime <= X0 (X0 large, so slow trial is fine for a few candidates)
  u64 p0=X0; if(p0%2==0)p0--; while(!is_prime_slow(p0)) p0-=2;
  u64 span=X1-p0; u64 chunk=(span/nt+1)|1;
  u64 (*H)[MAXG+1]=calloc(nt,sizeof(*H)); u64 *first=calloc(nt,8),*last=calloc(nt,8),*cnt=calloc(nt,8);
  #pragma omp parallel num_threads(nt)
  { int t=omp_get_thread_num(); u64 a=p0+ (u64)t*chunk, b=a+chunk; if(b>X1+1) b=X1+1; // [a,b)
    const u64 SEG=1<<22; unsigned char*seg=malloc(SEG); u64 prev=0;
    for(u64 lo=a; lo<b; lo+=2*SEG){ u64 hi=lo+2*SEG; if(hi>b)hi=b; // odd numbers in [lo,hi)
      u64 base=lo|1; size_t n=(hi>base)?(hi-base+1)/2:0; memset(seg,0,n);
      for(size_t i=0;i<nbp;i++){ u64 p=bp[i]; if(p*p>=hi) break;
        u64 st=((base+p-1)/p)*p; if(st<p*p) st=p*p; if(st%2==0) st+=p;
        for(u64 j=(st-base)/2;j<n;j+=p) seg[j]=1; }
      for(size_t j=0;j<n;j++) if(!seg[j]){ u64 q=base+2*j; if(q<2)continue;
        if(prev){ u64 g=q-prev; if(g<=MAXG) H[t][g]++; } else first[t]=q; prev=q; cnt[t]++; }
    }
    last[t]=prev; free(seg);
  }
  static u64 T[MAXG+1]; u64 np=0;
  for(int t=0;t<nt;t++){ for(int g=0;g<=MAXG;g++) T[g]+=H[t][g]; np+=cnt[t];
    if(t>0 && first[t]){ u64 g=first[t]-last[t-1]; T[g]++; } }
  // gaps whose upper prime is in (X0,X1]: p0 is the first prime counted as lower endpoint; all counted gaps have upper prime > p0 >=? need upper > X0
  // p0 <= X0 is the last prime <= X0, so every counted gap has upper prime > X0. Good.
  printf("# X0=%llu X1=%llu p0=%llu primes_in_window=%llu\n",(unsigned long long)X0,(unsigned long long)X1,(unsigned long long)p0,(unsigned long long)(np-1));
  for(int g=1;g<=MAXG;g++) if(T[g]) printf("%d %llu\n",g,(unsigned long long)T[g]);
  return 0; }
