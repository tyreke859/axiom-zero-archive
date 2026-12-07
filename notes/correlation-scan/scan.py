# All-pairs lagged dependence scan over archived series. See summary.md for method.
import warnings; warnings.filterwarnings('ignore')
import numpy as np, pandas as pd, itertools, json, sys, os, zlib
from multiprocessing import Pool
from scipy import stats
import load_all
SEED=20261206
CFG={'annual':dict(lags=5,minn=30,pmax=5,S=10000,Smi=3000),
     'monthly':dict(lags=24,minn=120,pmax=24,S=10000,Smi=2000)}

def longest_run(idx_ok):
    best=(0,0);s=None
    for i,v in enumerate(list(idx_ok)+[False]):
        if v and s is None: s=i
        if not v and s is not None:
            if i-s>best[1]-best[0]: best=(s,i)
            s=None
    return best
def deseason(v,months):
    v=v.copy()
    if months is not None:
        for m in range(1,13): k=months==m; v[k]-=v[k].mean()
    return v
def detrend(v,deg=2):
    t=np.linspace(-1,1,len(v)); return v-np.polyval(np.polyfit(t,v,deg),t)
def ar_resid(v,pmax):
    """AR(p) prewhitening, p chosen by AIC (least squares). returns residuals (len n-p), p, coefs"""
    n=len(v); best=None
    for p in range(0,pmax+1):
        y=v[pmax:]; X=np.column_stack([v[pmax-j:n-j] for j in range(1,p+1)]+[np.ones(n-pmax)])
        b,*_=np.linalg.lstsq(X,y,rcond=None); r=y-X@b; aic=len(y)*np.log(r.var())+2*(p+1)
        if best is None or aic<best[0]: best=(aic,p,b)
    _,p,b=best
    y=v[p:]; X=np.column_stack([v[p-j:n-j] for j in range(1,p+1)]+[np.ones(n-p)])
    b,*_=np.linalg.lstsq(X,y,rcond=None); return y-X@b,p
def lagcorr(x,y,L):
    """exact Pearson r of x[t] vs y[t+k], k=-L..L, on overlapping segments. x may be 2-D (S,n)."""
    x=np.atleast_2d(x); n=x.shape[1]; out=np.empty((x.shape[0],2*L+1))
    for i,k in enumerate(range(-L,L+1)):
        xs=x[:,max(0,-k):n-max(0,k)]; ys=y[max(0,k):n-max(0,-k) if k<0 else n][:xs.shape[1]] if k>=0 else y[0:n+k]
        if k>=0: ys=y[k:n]
        xs=xs-xs.mean(1,keepdims=True); ys=ys-ys.mean()
        out[:,i]=(xs@ys)/np.sqrt((xs*xs).sum(1)*(ys@ys))
    return out
def phase_surr(x,S,rng):
    n=len(x); F=np.fft.rfft(x-x.mean()); ph=rng.uniform(0,2*np.pi,(S,len(F))); ph[:,0]=0
    if n%2==0: ph[:,-1]=0
    return np.fft.irfft(np.abs(F)*np.exp(1j*(np.angle(F)+ph)),n=n)
_jrng=np.random.default_rng(7)
def qbins(x,B):
    # ties broken at random (not by time position: position tie-breaking put a fake trend into discrete count series)
    x=np.asarray(x,float); j=x+_jrng.uniform(-1e-9,1e-9,x.shape)*(np.nanstd(x)+1e-12)
    r=np.argsort(np.argsort(j,axis=-1),axis=-1); return (r*B)//x.shape[-1]
def lagmi(bx,by,B,L):
    """MI (nats) of quantile-binned x[t],y[t+k]; bx (S,n) ints, by (n,)"""
    bx=np.atleast_2d(bx); S,n=bx.shape; out=np.empty((S,2*L+1))
    for i,k in enumerate(range(-L,L+1)):
        xs=bx[:,max(0,-k):n-max(0,k)]; ys=by[max(0,k):n-max(0,-k)]; m=xs.shape[1]
        j=(xs*B+ys)+(np.arange(S)[:,None]*B*B)
        c=np.bincount(j.ravel(),minlength=S*B*B).reshape(S,B,B)/m
        px=c.sum(2,keepdims=True); py=c.sum(1,keepdims=True)
        with np.errstate(divide='ignore',invalid='ignore'): t=np.where(c>0,c*np.log(c/(px*py)),0)
        out[:,i]=t.sum((1,2))
    return out

def prep(res,a,b,D):
    sa,sb=D[a],D[b]; idx=sa.index.union(sb.index); A=sa.reindex(idx); Bs=sb.reindex(idx)
    if res=='monthly': idx=pd.period_range(idx.min(),idx.max(),freq='M')
    else: idx=pd.period_range(idx.min(),idx.max(),freq='Y')
    A=sa.reindex(idx).values; Bv=sb.reindex(idx).values
    s,e=longest_run(np.isfinite(A)&np.isfinite(Bv)); return idx[s:e],A[s:e],Bv[s:e]

def run_pair(args):
    res,a,b,D,known=args; c=CFG[res]; L=c['lags']
    idx,x,y=prep(res,a,b,D); n=len(idx)
    if n<c['minn']: return None,[]
    rng=np.random.default_rng([SEED,zlib.crc32(f"{res}|{a}|{b}".encode())])
    months=np.array([p.month for p in idx]) if res=='monthly' else None
    xr,yr=deseason(x,months),deseason(y,months)
    xd,yd=deseason(detrend(x),months),deseason(detrend(y),months)
    xw,pa=ar_resid(xd,c['pmax']); yw,pb=ar_resid(yd,c['pmax']); m=min(len(xw),len(yw)); xw,yw=xw[-m:],yw[-m:]
    out={}
    variants={'detr':(xd,yd),'pw':(xw,yw)}
    if res=='monthly' and n>=240:   # high-pass: remove >~10 yr variability (centred 121-month running mean), ends trimmed
        hpf=lambda v: (v-np.convolve(v,np.ones(121)/121,'same'))[60:-60]
        variants['hp']=(hpf(xd),hpf(yd))
    r_raw=lagcorr(xr,yr,L)[0]
    for tag,(u,v) in variants.items():
        r=lagcorr(u,v,L)[0]; Ssurr=phase_surr(u,c['S'],rng); rs=np.abs(lagcorr(Ssurr,v,L))
        mx=rs.max(1); k=np.argmax(np.abs(r))
        out[tag]=dict(r=r,best=k,p_pair=(1+(mx>=np.abs(r[k])).sum())/(c['S']+1),p_lag=(1+(rs>=np.abs(r)[None]).sum(0))/(c['S']+1))
    # nonlinear: binned MI on prewhitened residuals, phase-randomized surrogates of x residuals
    B=int(max(3,round(m**(1/3))))
    # Discrete count series (many ties): residual ranks among equal counts would encode time position via the removed
    # trend/seasonal means (found in run 2: fake SunspotArea-Quakes and VolcAOD-Quakes MI hits). Bin those on raw counts.
    disc=lambda r: len(np.unique(r))<0.5*len(r)
    xm,ym=x[-m:],y[-m:]
    bxs=xm if disc(xm) else xw; bys=ym if disc(ym) else yw
    sx=xd[-m:] if disc(xm) else xw
    mi=lagmi(qbins(bxs,B),qbins(bys,B),B,L)[0]
    ms=lagmi(qbins(phase_surr(sx,c['Smi'],rng),B),qbins(bys,B),B,L); k=np.argmax(mi-ms.mean(0))  # excess MI over null mean
    ex=mi-ms.mean(0); exs=ms-ms.mean(0)
    out['mi']=dict(best=k,p_pair=(1+(exs.max(1)>=ex[k]).sum())/(c['Smi']+1),p_lag=(1+(ms>=mi[None]).sum(0))/(c['Smi']+1))
    tn=lambda r,nn: 2*stats.t.sf(np.abs(r)*np.sqrt((nn-2)/(1-r**2)),nn-2)
    lags=np.arange(-L,L+1)
    rows=[dict(res=res,a=a,b=b,lag=int(l),n=n,r_raw=r_raw[i],p_raw_naive=tn(r_raw[i],n-abs(l)),
               r_detr=out['detr']['r'][i],p_detr_lag=out['detr']['p_lag'][i],
               r_pw=out['pw']['r'][i],p_pw_lag=out['pw']['p_lag'][i],mi_pw=mi[i],mi_null_mean=ms.mean(0)[i],p_mi_lag=out['mi']['p_lag'][i]) for i,l in enumerate(lags)]
    summ=dict(res=res,a=a,b=b,span=f"{idx[0]}..{idx[-1]}",n=n,p_ar_a=pa,p_ar_b=pb,mi_bins=B,known=known.get(frozenset((a,b)),''),
        raw_best_lag=int(lags[np.argmax(np.abs(r_raw))]),raw_best_r=r_raw[np.argmax(np.abs(r_raw))],
        detr_best_lag=int(lags[out['detr']['best']]),detr_best_r=out['detr']['r'][out['detr']['best']],p_detr=out['detr']['p_pair'],
        pw_best_lag=int(lags[out['pw']['best']]),pw_best_r=out['pw']['r'][out['pw']['best']],p_pw=out['pw']['p_pair'],
        mi_best_lag=int(lags[out['mi']['best']]),mi_excess=ex[out['mi']['best']],p_mi=out['mi']['p_pair'],
        pw_r_at_mi_lag=out['pw']['r'][out['mi']['best']])
    if 'hp' in out:
        summ.update(hp_best_lag=int(lags[out['hp']['best']]),hp_best_r=out['hp']['r'][out['hp']['best']],p_hp=out['hp']['p_pair'])
        for i,rw in enumerate(rows): rw.update(r_hp=out['hp']['r'][i],p_hp_lag=out['hp']['p_lag'][i])
    return summ,rows

KNOWN={frozenset(k):v for k,v in [
 (('Nino34','GISTEMP'),'ENSO->global T (+, Nino leads ~3-4 mo)'),(('Nino34','LOD'),'ENSO->LOD (+, ~0-2 mo)'),
 (('Nino34','CO2growth'),'ENSO->CO2 growth (+, ~5 mo; 12-mo diff adds ~6 mo apparent lag)'),(('Nino34','PDO'),'ENSO<->PDO (+)'),
 (('VolcAOD','GISTEMP'),'volcanic aerosol->cooling (-, months)'),(('Sunspot','SunspotArea'),'same solar activity (+, 0)'),
 (('CET','Europe_BEST'),'overlapping regions (+, 0)'),(('GISTEMP','HadCRUT_NH'),'overlapping data (+, 0)'),
 (('AMO','AtlStorms'),'Atlantic SST->storms (+)'),(('Nino34','AtlStorms'),'El Nino suppresses Atlantic storms (-)'),
 (('Nino34','GMSL'),'ENSO->GMSL (+, months)'),(('GISTEMP','Europe_BEST'),'overlapping data (+)'),(('GISTEMP','CET'),'overlapping data (+)'),
 (('CET','HadCRUT_NH'),'overlapping data (+)'),(('Europe_BEST','HadCRUT_NH'),'overlapping data (+)'),(('Quakes_M5.5','Quakes_M7decl'),'same catalog (+, 0)'),
 (('PDO','GISTEMP'),'Pacific SST mode <-> global T (+)'),(('AMO','GISTEMP'),'Atlantic SST <-> global T (+; AMO is a detrended N Atl SST)'),
 (('AMO','HadCRUT_NH'),'Atlantic SST <-> NH T (+)'),(('Nino34','HadCRUT_NH'),'ENSO -> NH T (+)'),(('VolcAOD','HadCRUT_NH'),'volcanic cooling (-)'),
 (('CO2growth','GISTEMP'),'T/ENSO -> CO2 growth (+)'),(('PDO','CO2growth'),'via ENSO (+)'),(('PDO','LOD'),'via ENSO (+)'),
 (('SeaIce_Sep','GISTEMP'),'warming -> less ice (-; mostly trend)'),(('SeaIce_Sep','HadCRUT_NH'),'warming -> less ice (-)'),
 (('VolcAOD','CO2growth'),'Pinatubo slowed CO2 growth (-)'),(('VolcAOD','Europe_BEST'),'volcanic cooling (-)'),(('VolcAOD','CET'),'volcanic cooling (-, weak)'),
 (('Nino34','GISTEMP'),'ENSO->global T'),(('AMO','CET'),'N Atlantic SST -> English T (+)'),(('AMO','Europe_BEST'),'N Atlantic SST -> European T (+)'),
 (('GMSL','GISTEMP'),'warming/ENSO -> sea level (+)'),(('PDO','GMSL'),'via ENSO (+)'),(('AtlStorms','HadCRUT_NH'),'warm N Atl -> storms (+)'),
 (('Nino34','AMO'),'ENSO teleconnection to tropical Atlantic (+, Nino leads ~4-5 mo)'),(('PDO','AMO'),'(weak/disputed)')]}
CONTROLS=[('Nino34','GISTEMP'),('Nino34','LOD'),('Nino34','CO2growth'),('Nino34','PDO'),('VolcAOD','GISTEMP'),('Sunspot','SunspotArea'),
          ('CET','Europe_BEST'),('GISTEMP','HadCRUT_NH'),('AMO','AtlStorms'),('Nino34','AtlStorms'),('Nino34','GMSL'),('Quakes_M5.5','Quakes_M7decl')]

def bh(p):
    p=np.asarray(p); n=len(p); o=np.argsort(p); q=p[o]*n/np.arange(1,n+1); q=np.minimum.accumulate(q[::-1])[::-1]; out=np.empty(n); out[o]=np.minimum(q,1); return out
def holm(p):
    p=np.asarray(p); n=len(p); o=np.argsort(p); h=np.maximum.accumulate(p[o]*(n-np.arange(n))); out=np.empty(n); out[o]=np.minimum(h,1); return out

if __name__=='__main__':
    M,A=load_all.load()
    inv=[]
    for k,(fm,fa,kind,src,note) in load_all.SERIES.items():
        a=A[k]; s=M.get(k)
        inv.append(dict(name=k,source=src,description=note,aggregation=kind,annual_span=f"{a.index[0].year}-{a.index[-1].year}",annual_n=len(a),
            monthly_span=f"{s.first_valid_index()}..{s.last_valid_index()}" if s is not None else '',monthly_n=int(s.notna().sum()) if s is not None else 0))
    pd.DataFrame(inv).to_csv('inventory.csv',index=False)
    jobs=[]
    for res,D in [('annual',A),('monthly',M)]:
        names=list(D)
        for a,b in itertools.combinations(names,2): jobs.append((res,a,b,D,KNOWN))
    with Pool(8) as P: out=P.map(run_pair,jobs,chunksize=1)
    S=pd.DataFrame([o[0] for o in out if o[0]]); R=pd.DataFrame([r for o in out for r in o[1]])
    skipped=[(j[0],j[1],j[2]) for j,o in zip(jobs,out) if o[0] is None]
    for col in ['p_detr','p_pw','p_mi','p_hp']:
        S['q_'+col[2:]]=np.nan; S['holm_'+col[2:]]=np.nan
        for res in S.res.unique():
            k=(S.res==res)&S[col].notna()
            if k.sum(): S.loc[k,'q_'+col[2:]]=bh(S.loc[k,col]); S.loc[k,'holm_'+col[2:]]=holm(S.loc[k,col])
    # primary family (pre-declared): prewhitened, annual+monthly pooled
    S['q_primary_pw']=bh(S.p_pw); S['holm_primary_pw']=holm(S.p_pw)
    allp=np.concatenate([S[c].values for c in ['p_detr','p_pw','p_mi']]); qa=bh(allp); m=len(S)
    S['q_global_detr'],S['q_global_pw'],S['q_global_mi']=qa[:m],qa[m:2*m],qa[2*m:]
    S.to_csv('pairs_summary.csv',index=False); R.to_csv('results.csv',index=False)
    json.dump(dict(skipped=skipped,controls=CONTROLS),open('meta.json','w'),indent=1)
    print(len(S),'pairs scanned;',len(skipped),'skipped (overlap too short)')
