
import numpy as np
exec(open('notes/cycle39/we_thresh_null.py').read().split('fs=[0.3')[0])
rng=np.random.default_rng(4)
def shape(tm,b=40.0,c=0.71):
    tm=np.clip(tm,0,None); return tm**3/(np.exp(tm**2/b**2)-c)
s1=shape(np.arange(400)); s1/=s1.max()
P=rng.normal(132,12,17); st=np.r_[0,np.cumsum(P)][:17]; Amp=rng.choice([175,203,108,136,99,148,119,180,202,266,151,215,201,169,101,140],17)
tt=np.arange(int(st[-1]+200)); s=np.zeros(len(tt))
for k in range(17):
    idx=(tt-st[k]).astype(int); ok=(idx>=0)&(idx<400); s[ok]+=Amp[k]*s1[idx[ok]]
obs=np.clip(s+rng.normal(0,1,len(s))*(4+2.0*np.sqrt(s)+0.12*s),0,None)
print("synthetic resid sd (monthly - 13mo):", np.nanstd(obs-sm13(obs)).round(1))
y=sm13(x); m=t>1855.9; print("real:", np.nanstd((x-y)[m]).round(1))
# fixed f=1.0 using peak index directly, and T_peak - T_80
for lab,yy in [("13mo",sm13(x)),("gauss12",gauss(x,12))]:
    C=cycles(yy,10); A=np.array([c[4] for c in C]); Tp=np.array([c[2]-c[1] for c in C])
    T80=[]
    for c in C:
        i0,i1=c[5],c[6]; th=c[3]+0.8*(c[4]-c[3]); j=i0+np.argmax(yy[i0:i1+1]>=th); T80.append(t[j]-c[1])
    T80=np.array(T80)
    print(lab,"r(Tpeak,A)",np.corrcoef(Tp,A)[0,1].round(3),"r(Tpeak-T80,A)",np.corrcoef(Tp-T80,A)[0,1].round(3),"mean T80",T80.mean().round(2),"mean Tpeak-T80",(Tp-T80).mean().round(2))
