// Fraction of odd iterates among all visits with x in decade band, for trajectories from random n in [10^d,10^(d+1)).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
typedef unsigned __int128 u128;
static uint64_t st=0xABCDEFULL;
static uint64_t rnd(void){ uint64_t z=(st+=0x9E3779B97F4A7C15ULL); z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL; z=(z^(z>>27))*0x94D049BB133111EBULL; return z^(z>>31);}
int main(int argc,char**argv){ int d=atoi(argv[1]); int M=atoi(argv[2]); st^=atoll(argv[3]);
 double lo=pow(10,d); uint64_t span=(uint64_t)(9*lo); double odd[40]={0},tot[40]={0};
 for(int i=0;i<M;i++){ u128 x=(uint64_t)lo+rnd()%span;
   while(x!=1){ int b=(int)floor(log10((double)x)); tot[b]++; if(x&1){odd[b]++; x=(3*x+1)>>1;} else x>>=1; } }
 for(int b=0;b<40;b++) if(tot[b]>0){ double p=odd[b]/tot[b]; printf("band 1e%d visits=%.0f oddFrac=%.5f se~%.5f\n",b,tot[b],p,sqrt(p*(1-p)/tot[b]));}
}
