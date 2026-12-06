
import numpy as np, csv
rng=np.random.default_rng(51)
# Sept extent
ext={}
for row in csv.reader(open('N_09_v4.0.csv')):
    try: y=int(row[0]); e=float(row[4])
    except: continue
    if e>0: ext[y]=e
yrs=np.array(sorted(ext)); E=np.array([ext[y] for y in yrs])
# GISTEMP Oct(prev)-Sep mean
g={}
rows=list(csv.reader(open('gistemp.csv')))[2:]
mon={}
for r in rows:
    y=int(r[0]); 
    for m in range(12):
        v=r[1+m]
        if '*' not in v: mon[(y,m+1)]=float(v)
G=np.array([np.mean([mon[(y-1,10)],mon[(y-1,11)],mon[(y-1,12)]]+[mon[(y,m)] for m in range(1,10)]) for y in yrs])
# cumulative CO2 (Gt), 2026 extrapolated by 2025 increment
c={}
for r in list(csv.reader(open('co2.csv')))[1:]:
    c[int(r[2])]=float(r[3])/1e9
c[2026]=c[2025]+(c[2025]-c[2024])
C=np.array([c[y] for y in yrs])
print('years',yrs[0],yrs[-1],len(yrs),'CO2 1979',round(C[0]),'2026',round(C[-1]),'G 1979',G[0].round(2),'G2026',G[-1].round(2))
def fit(X):
    A=np.column_stack([np.ones_like(X),X]); b,*_=np.linalg.lstsq(A,E,rcond=None); res=E-A@b
    rss=(res**2).sum(); n=len(E); aic=n*np.log(rss/n)+4
    phi=np.corrcoef(res[:-1],res[1:])[0,1]
    return b,res,rss,aic,phi
# smoothed GMST: 11-yr centered running mean with shrinking edges
def smooth(x,w=5):
    return np.array([x[max(0,i-w):i+w+1].mean() for i in range(len(x))])
Gs=smooth(G)
models={'time':yrs.astype(float),'GMST':G,'GMST_11y':Gs,'cumCO2':C}
win=(yrs>=2007)
def slope(t,y): return np.polyfit(t,y,1)[0]*10
out={}
for k,X in models.items():
    b,res,rss,aic,phi=fit(X)
    det=b[0]+b[1]*X
    s_det=slope(yrs[win],det[win])
    out[k]=(b,res,rss,aic,phi,det)
    extra=f' sens {b[1]*1e12/1e9:.2f} m2/t' if k=='cumCO2' else ''
    print(f'{k:9s} slope_coef {b[1]:.4f} RSS {rss:.2f} AIC {aic:.1f} resid_sd {res.std(ddof=2):.3f} phi {phi:.2f} expected 2007-26 slope {s_det:.3f}/dec resid mean 2007-26 {res[win].mean():+.3f} 2025 {res[-2]:+.2f} 2026 {res[-1]:+.2f}{extra}')
obs=slope(yrs[win],E[win]); print('obs 2007-26 slope',round(obs,3))
# Notz-Stroeve check 1979-2015
m=yrs<=2015
b=np.polyfit(C[m],E[m],1)[0]; print('NS16-style 1979-2015 sens m2/t', round(-b*1e12/1e9*1,2))
# Monte Carlo nulls
def ar1(n,phi,sd,N):
    e=rng.normal(0,sd*np.sqrt(1-phi**2),(N,n)); x=np.zeros((N,n)); x[:,0]=rng.normal(0,sd,N)
    for i in range(1,n): x[:,i]=phi*x[:,i-1]+e[:,i]
    return x
t=yrs[win]; tc=t-t.mean()
n=len(yrs); N=20000
for k in models:
    b,res,rss,aic,phi,det=out[k]; sd=res.std(ddof=2)
    for ph in [0.0,max(phi,0),0.4]:
        sims=det+ar1(n,ph,sd,N)
        s=(sims[:,win]-sims[:,win].mean(1,keepdims=True))@tc/(tc**2).sum()*10
        p_final=(s>=obs).mean()
        # any 20-yr window
        anyw=np.zeros(N,bool)
        for st in range(0,n-19):
            tt=yrs[st:st+20]-yrs[st:st+20].mean()
            ss=(sims[:,st:st+20]-sims[:,st:st+20].mean(1,keepdims=True))@tt/(tt**2).sum()*10
            anyw|=ss>=obs
        print(f'  null {k:9s} phi {ph:.2f} sd {sd:.3f}: P(final>=obs) {p_final:.4f}  P(any window>=obs) {anyw.mean():.4f}')
