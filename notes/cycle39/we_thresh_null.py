
import numpy as np, sys
sys.path.insert(0,'notes/cycle39')
exec(open('notes/cycle39/we_smooth.py').read().split('for a in [6')[0])
rng=np.random.default_rng(3)
def thr_r(y,c0,fs):
    C=cycles(y,c0); A=np.array([c[4] for c in C]); out=[]
    for f in fs:
        T=[]
        for c in C:
            i0,i1=c[5],c[6]; th=c[3]+f*(c[4]-c[3]); j=i0+np.argmax(y[i0:i1+1]>=th); T.append(t[j]-c[1])
        out.append(np.corrcoef(T,A)[0,1])
    Tp=np.array([c[2]-c[1] for c in C]); 
    return out
fs=[0.3,0.5,0.7,0.8,0.9,0.95,1.0]
for lab,y in [("13mo",sm13(x)),("gauss12",gauss(x,12))]:
    print(lab,"10-25 r(T_f,A) f=",fs,np.round(thr_r(y,10,fs),3))
# synthetic null: shape-invariant cycles (Hathaway 1994 shape, fixed b), random amplitudes & periods, multiplicative+sqrt noise
def shape(tm,b=40.0,c=0.71):  # tm in months since start
    tm=np.clip(tm,0,None); return tm**3/(np.exp(tm**2/b**2)-c)
real=x[t>1855.9]; 
res={"13mo":[],"g12":[]}
for rep in range(300):
    n=17; P=rng.normal(132,12,n); st=np.r_[0,np.cumsum(P)][:n]
    Amp=rng.choice(np.array([c[4] for c in cycles(sm13(x),10)]),n)
    tt=np.arange(int(st[-1]+200)); s=np.zeros(len(tt))
    s1=shape(np.arange(400)); s1/=s1.max()
    for k in range(n):
        idx=(tt-st[k]).astype(int); ok=(idx>=0)&(idx<400); s[ok]+=Amp[k]*s1[idx[ok]]
    obs=np.clip(s+rng.normal(0,1,len(s))*(4+2.0*np.sqrt(s)+0.12*s),0,None)  # noise level roughly realistic
    for lab,y in [("13mo",None),("g12",None)]:
        yy=sm13(obs) if lab=="13mo" else gauss(obs,12)
        T=[];A=[]
        for k in range(2,n-1):
            a0=int(st[k]-30); a1=int(st[k]+30); i0=a0+np.nanargmin(yy[a0:a1])
            i1=i0+np.nanargmax(yy[i0:i0+100]); T.append(i1-i0); A.append(yy[i1])
        res[lab].append(np.corrcoef(T,A)[0,1])
for lab in res:
    r=np.array(res[lab]); print("synthetic no-WE null",lab,"mean r",r.mean().round(3),"sd",r.std().round(3),"P(r<=-0.58)",np.mean(r<=-0.578).round(3),"P(r<=-0.74)",np.mean(r<=-0.741).round(3))
# noise check vs real: residual sd of monthly minus 13mo smoothed
y=sm13(x); m=t>1855.9; resid=(x-y)[m]; print("real resid sd overall",np.nanstd(resid).round(1))
