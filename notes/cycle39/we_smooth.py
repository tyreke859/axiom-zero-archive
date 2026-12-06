
import numpy as np
from scipy import stats
rng=np.random.default_rng(2)
d=np.genfromtxt('notes/cycle39/SN_m_tot_V2.0.csv',delimiter=';')
t=d[:,2]; x=d[:,3]
# implied r for P_false=0.003, 0.315, n=14
for p in [0.003,0.315]:
    tt=stats.t.isf(p/2,12); print("P",p,"-> |r|=",round(tt/np.sqrt(12+tt**2),3), " one-sided:", round(stats.t.isf(p,12)/np.sqrt(12+stats.t.isf(p,12)**2),3))
def gauss(x,a):
    k=np.arange(-2*a+1,2*a); w=np.exp(-k**2/(2*a*a))-np.exp(-2)*(3-k**2/(2*a*a))
    y=np.empty_like(x)
    for i in range(len(x)):
        lo=max(0,i-2*a+1); hi=min(len(x),i+2*a)
        ww=w[(lo-i)+2*a-1:(hi-i)+2*a-1]; y[i]=np.sum(ww*x[lo:hi])/ww.sum()
    return y
def sm13(x):
    w=np.r_[0.5,np.ones(11),0.5]/12; y=np.convolve(x,w,'same'); y[:6]=np.nan; y[-6:]=np.nan; return y
offmin=[1755.1,1766.5,1775.5,1784.7,1798.3,1810.5,1823.4,1833.9,1843.5,1855.96,1867.2,1878.96,1890.2,1902.04,1913.5,1923.6,1933.7,1944.1,1954.3,1964.8,1976.2,1986.7,1996.6,2008.96,2019.96]
offmax=[1761.4,1769.7,1778.4,1788.1,1805.1,1816.4,1829.9,1837.2,1848.1,1860.1,1870.6,1883.96,1894.04,1906.1,1917.6,1928.3,1937.3,1947.4,1958.2,1968.9,1979.96,1989.9,2001.9,2014.3,2024.8]
def cycles(y,c0,c1=25,win=2.5):
    out=[]
    for c in range(c0,c1+1):
        m=(t>offmin[c-1]-win)&(t<offmin[c-1]+win)&~np.isnan(y); i0=np.where(m)[0][np.argmin(y[m])]
        m=(t>offmax[c-1]-win)&(t<offmax[c-1]+win)&~np.isnan(y); i1=np.where(m)[0][np.argmax(y[m])]
        # threshold rise: time from min to first reaching f*max
        out.append((c,t[i0],t[i1],y[i0],y[i1],i0,i1))
    return out
def analyse(y,c0,lab):
    C=cycles(y,c0); A=np.array([c[4] for c in C]); T=np.array([c[2]-c[1] for c in C]); S=np.array([c[3] for c in C])
    r=np.corrcoef(T,A)[0,1]; nn=len(A); tt=r*np.sqrt(nn-2)/np.sqrt(1-r*r); p=2*stats.t.sf(abs(tt),nn-2)
    # alt: time to reach 80% of max (robust to double peaks)
    T80=[]; 
    for c in C:
        i0,i1=c[5],c[6]; thr=c[3]+0.8*(c[4]-c[3]); j=i0+np.argmax(y[i0:i1+1]>=thr); T80.append(t[j]-c[1])
    T80=np.array(T80); r80=np.corrcoef(T80,A)[0,1]
    rate=(A-S)/T; rr=np.corrcoef(rate,A)[0,1]
    nul=np.array([np.corrcoef((A-S)/rng.permutation(T),A)[0,1] for _ in range(5000)])
    # partial: WE2 beyond built-in: regress log rate on log A: slope = 1 - slope(logT on logA)
    print(f"{lab:16s} N={nn} r(T,A)={r:+.3f} p2={p:.4f} | r(T80,A)={r80:+.3f} | r(rate,A)={rr:+.3f} null mean {nul.mean():+.3f}, p={np.mean(nul>=rr):.3f} | Amax={A.max():.0f}")
    return C
for a in [6,8,12,18]:
    y=gauss(x,a); analyse(y,12,f"gauss a={a} 12-25")
y13=sm13(x)
analyse(y13,12,"13mo 12-25"); analyse(y13,10,"13mo 10-25")
C=analyse(gauss(x,12),10,"gauss12 10-25"); analyse(gauss(x,12),1,"gauss12 1-25")
for c in C: print(c[0], round(c[2]-c[1],2), round(c[4],1))
