from mpmath import mp, mpf, log10
import numpy as np
mp.dps=40
def P(alpha,D):
    a=mpf(alpha); out=[]
    def F(x): return log10(x)*0+ (mp.log(x) if a==1 else (x**(1-a))/(1-a))
    tot=F(mpf(10)**D)-F(mpf(1))
    for d in range(1,10):
        s=sum(F((d+1)*mpf(10)**k)-F(d*mpf(10)**k) for k in range(D))
        out.append(s/tot)
    return out
ben=[log10(1+mpf(1)/d) for d in range(1,10)]
def MAD(a,D): return float(sum(abs(p-b) for p,b in zip(P(a,D),ben))/9)
print("alpha\\D",[1,2,3,4,6,10,20,50])
for a in [0.5,1,1.5,5/3,2,3]:
    print(a,[round(MAD(a,D),6) for D in [1,2,3,4,6,10,20,50]])
# limit D->inf for alpha>1: mass in first decade only -> alpha-dependent
for a in [1.1,1.5,2]:
    print("alpha",a,"D=200",MAD(a,200),"D=1 ",MAD(a,1))
# alpha<1: mass at top decade
print("alpha .5 D=200",MAD(.5,200)); print("alpha 1 D=200",MAD(1,200))
