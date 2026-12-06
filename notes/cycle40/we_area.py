
import numpy as np, sys
from scipy import stats
sys.path.insert(0,'.')
d=np.genfromtxt('../cycle39/SN_m_tot_V2.0.csv',delimiter=';'); tS=d[:,2]; xS=d[:,3]
a=np.genfromtxt('sunspot_area.txt',skip_header=1); tA=a[:,0]+(a[:,1]-0.5)/12; xA=a[:,2]
print("area span",tA[0],tA[-1],len(xA), "nan",np.isnan(xA).sum())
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
def cyc(t,y,c0,c1,win=2.5):
    out=[]
    for c in range(c0,c1+1):
        m=(t>offmin[c-1]-win)&(t<offmin[c-1]+win)&~np.isnan(y); i0=np.where(m)[0][np.argmin(y[m])]
        m=(t>offmax[c-1]-win)&(t<offmax[c-1]+win)&~np.isnan(y); i1=np.where(m)[0][np.argmax(y[m])]
        # centroid of the region above 80% between this min and next min (or i1+60)
        thr=y[i0]+0.8*(y[i1]-y[i0]); j=i0
        while j<len(y)-1 and not (y[j]<thr and j>i1): j+=1
        lo=i0+np.argmax(y[i0:i1+1]>=thr); seg=np.arange(lo,j); wts=y[seg]-thr
        cen=np.sum(t[seg]*wts)/np.sum(wts)
        T={'peak':t[i1]-t[i0],'cen80':cen-t[i0]}
        for f in [0.3,0.5,0.7,0.8,0.9]:
            k=i0+np.argmax(y[i0:i1+1]>=y[i0]+f*(y[i1]-y[i0])); T[f'f{f}']=t[k]-t[i0]
        out.append((c,y[i1],T,t[i1]))
    return out
def pr(lab,C):
    A=np.array([c[1] for c in C]); n=len(A); s=[]
    for key in C[0][2]:
        T=np.array([c[2][key] for c in C]); r=np.corrcoef(T,A)[0,1]; tt=r*np.sqrt(n-2)/np.sqrt(1-r*r); p=2*stats.t.sf(abs(tt),n-2)
        s.append(f"{key}:{r:+.2f}" + (f"(p{p:.3f})" if key=='peak' else ""))
    print(f"{lab:22s} N={n} "+" ".join(s))
    return A
c1=24 if tA[-1]<2026 else 25
res={}
for lab,f in [('13mo',sm13),('g6',lambda x:gauss(x,6)),('g12',lambda x:gauss(x,12)),('g18',lambda x:gauss(x,18))]:
    yA=f(xA); yS=f(xS)
    CA=cyc(tA,yA,12,c1); CS=cyc(tS,yS,12,c1)
    AA=pr('AREA '+lab,CA); AS=pr('SN   '+lab,CS)
    res[lab]=(CA,CS)
    print('   r(A_area,A_SN)=%.3f  peak-date diff area-SN (yr):'%np.corrcoef(AA,AS)[0,1], ' '.join(f"{c[0]}:{ca[3]-c[3]:+.1f}" for c,ca in zip(CS,CA)))
np.save('res.npy',res,allow_pickle=True)
