// segmented sieve: psi(x) at grid x_k = exp(u_k), u from U0 to U1 step DU
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
int main(int argc,char**argv){
  double U0=atof(argv[1]),U1=atof(argv[2]),DU=atof(argv[3]);
  long long N=(long long)exp(U1)+1; long long R=(long long)sqrt((double)N)+2;
  char*sm=calloc(R+1,1); long long*pr=malloc(sizeof(long long)*R); int np=0;
  for(long long i=2;i<=R;i++){ if(!sm[i]){pr[np++]=i; for(long long j=i*i;j<=R;j+=i) sm[j]=1;} }
  int K=(int)((U1-U0)/DU)+1; double*xs=malloc(sizeof(double)*K);
  for(int k=0;k<K;k++) xs[k]=exp(U0+k*DU);
  // prime-power contributions (p^m, m>=2) : p<=sqrt(N)
  // we accumulate psi by scanning; handle powers by an event list approach: add later per grid point
  long long SEG=1<<24; char*seg=malloc(SEG);
  long double psi=0; int k=0; long long lo=2;
  while(k<K && xs[k]<2) {printf("%.6f 0\n",U0+k*DU); k++;}
  while(lo<=N && k<K){
    long long hi=lo+SEG-1; if(hi>N) hi=N;
    memset(seg,0,hi-lo+1);
    for(int i=0;i<np;i++){ long long p=pr[i]; if(p*p>hi) break; long long st=((lo+p-1)/p)*p; if(st<p*p) st=p*p; for(long long j=st;j<=hi;j+=p) seg[j-lo]=1; }
    for(long long n=lo;n<=hi;n++){
      while(k<K && xs[k]<(double)n){ printf("%.6f %.10Le\n",U0+k*DU,psi); k++; }
      if(!seg[n-lo]) psi+=logl((long double)n);
    }
    lo=hi+1;
  }
  while(k<K){ printf("%.6f %.10Le\n",U0+k*DU,psi); k++; }
  return 0;
}
