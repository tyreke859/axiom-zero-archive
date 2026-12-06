import numpy as np
from load import ALL
from haar import haar, scales_for
rng=np.random.default_rng(8484)
def get(k):
    y,x=ALL[k](); return dict(zip(y.tolist(),x.astype(float)))
def detr(v): t=np.arange(len(v)); return v-np.polyval(np.polyfit(t,v,1),t)
def phase_surr(x):
    X=np.fft.rfft(x-x.mean()); ph=rng.uniform(0,2*np.pi,len(X)); ph[0]=0
    if len(x)%2==0: ph[-1]=0
    return np.fft.irfft(np.abs(X)*np.exp(1j*ph),n=len(x))
def lagcorr(a,b,lags):  # corr(a_t, b_{t+lag}): a leads b by lag
    out=[]
    for L in lags:
        if L>=0: u,v=a[:len(a)-L],b[L:]
        else: u,v=a[-L:],b[:len(b)+L]
        out.append(np.corrcoef(u,v)[0,1])
    return np.array(out)
def test(name,A,B,lags,y0,y1,detA=True,detB=True,nsur=5000):
    a=np.array([A[y] for y in range(y0,y1+1)]); b=np.array([B[y] for y in range(y0,y1+1)])
    if detA: a=detr(a)
    if detB: b=detr(b)
    r=lagcorr(a,b,lags); i=np.argmax(np.abs(r)); m=np.abs(r[i])
    S=np.array([np.abs(lagcorr(phase_surr(a),b,lags)).max() for _ in range(nsur)])
    p=(S>=m).mean()
    print(f"{name}: {y0}-{y1} n={len(a)} best lag {lags[i]:+d} r={r[i]:+.3f}; surrogate p(max|r|)={p:.3f}; r by lag {np.round(r,2).tolist()}")
    return p
def main():
    Q=get('Quakes_M7_decl'); L=get('LOD'); SN=get('Sunspot'); ST=get('AtlStorms>2d'); G=get('GISTEMP')
    dL={y:L[y]-L[y-1] for y in L if y-1 in L}  # LOD rate (ms/day per yr); positive = slowing
    ps={}
    ps['LS3 LOD-rate leads quakes (0..8)']=test('LS3 LOD-rate -> quakes',dL,Q,list(range(0,9)),1963,2025,detB=False)
    ps['LS3b LOD level leads quakes (0..8)']=test('LS3b LOD level -> quakes',L,Q,list(range(0,9)),1962,2025,detB=False)
    ps['LS4 sunspot vs quakes (-5..5)']=test('LS4 sunspot <-> quakes',SN,Q,list(range(-5,6)),1900,2025,detA=False,detB=False)
    ps['LS5 sunspot vs storms (-3..3)']=test('LS5 sunspot <-> storms>2d',SN,ST,list(range(-3,4)),1851,2025,detA=False)
    ps['LS6 LOD leads GMST (0..10)']=test('LS6 LOD -> GISTEMP',L,G,list(range(0,11)),1962,2025)
    print('Bonferroni threshold 0.05/5 =',0.01)
    # LS2 calibration: what H_above does the estimator give for (i) linear trend + white noise, (ii) quadratic + AR(1), matched to GISTEMP?
    y,x=ALL['GISTEMP'](); t=np.arange(len(x)); S=scales_for(len(x))
    for name,deg in [('linear',1),('quadratic',2)]:
        fit=np.polyval(np.polyfit(t,x,deg),t); r=x-fit; phi=np.corrcoef(r[:-1],r[1:])[0,1]; sd=r.std()
        H=[]
        for _ in range(300):
            e=np.zeros(len(x)); e[0]=rng.normal(0,sd)
            for i in range(1,len(x)): e[i]=phi*e[i-1]+rng.normal(0,sd*np.sqrt(1-phi**2))
            F=haar(fit+e,S); i0=np.argmin(F)
            H.append(np.polyfit(np.log(S[i0:]),np.log(F[i0:]),1)[0] if len(S)-i0>=3 else np.nan)
        H=np.array(H); print(f"calib GISTEMP {name}+AR1(phi {phi:.2f}): H_above median {np.nanmedian(H):.2f}, 5-95% {np.round(np.nanpercentile(H,[5,95]),2)}; observed 0.53")
if __name__=="__main__": main()
