import pandas as pd, numpy as np
from scipy import stats
n=pd.read_csv('night_reports.csv',low_memory=False)
c=pd.read_csv('aurora_cleaned.csv',low_memory=False)[['obs_id','mlt']].drop_duplicates('obs_id')
n=n.merge(c,on='obs_id',how='left')
n['mlu']=n.mlat_y.fillna(n.st_y).abs()
n['year']=pd.to_datetime(n.t,utc=True).dt.year
def logit(X,y,cluster=None):
    X=np.asarray(X,float); y=np.asarray(y,float); b=np.zeros(X.shape[1])
    for _ in range(100):
        p=1/(1+np.exp(-X@b)); W=p*(1-p)
        H=X.T@(X*W[:,None])+1e-6*np.eye(X.shape[1]); g=X.T@(y-p)
        step=np.linalg.solve(H,g); b+=step
        if np.abs(step).max()<1e-10: break
    p=1/(1+np.exp(-X@b)); W=p*(1-p); H=X.T@(X*W[:,None]); Hi=np.linalg.pinv(H)
    if cluster is None: cov=Hi
    else:
        u=X*(y-p)[:,None]; dfc=pd.DataFrame(u); dfc['c']=cluster
        S=dfc.groupby('c').sum().values; meat=S.T@S; cov=Hi@meat@Hi
    return b, np.sqrt(np.diag(cov))
def build(p, moonvars):
    cols={'const':np.ones(len(p))}
    p=p.reset_index(drop=True)
    for k,v in moonvars.items(): cols[k]=v
    cols['kp']=p.kpmax.values; cols['mlat']=p.mlu.values; cols['mlat2']=p.mlu.values**2
    cols['image']=p.image.astype(float).values; cols['sunalt']=p.sun_alt.values
    if p.mlt.notna().all():
        cols['mlt_sin']=np.sin(2*np.pi*p.mlt.values/24); cols['mlt_cos']=np.cos(2*np.pi*p.mlt.values/24)
    for yv in sorted(p.year.unique())[1:]: cols[f'y{yv}']=(p.year.values==yv).astype(float)
    X=pd.DataFrame({k:np.asarray(v,float) for k,v in cols.items()})
    X=X.loc[:, (X.nunique()>1) | (X.columns=='const')]
    # drop collinear columns
    keep=[]; M=np.zeros((len(X),0))
    for c in X.columns:
        T=np.column_stack([M,X[c].values])
        if np.linalg.matrix_rank(T)>M.shape[1]: keep.append(c); M=T
    if len(keep)<X.shape[1]: print('dropped', [c for c in X.columns if c not in keep])
    return X[keep]
def run(label, p, moonvars_fn, outcome):
    mv=moonvars_fn(p)
    X=build(p,mv)
    p=p.reset_index(drop=True)
    print('cols',list(X.columns), 'rank', np.linalg.matrix_rank(X.values), 'nan', int(np.isnan(X.values).sum()))
    b,se=logit(X.values,p[outcome].values,cluster=p.night.values)
    print(f'-- {label}: n={len(p)}, nights={p.night.nunique()}, outcome={outcome}, mlt cov={p.mlt.notna().mean():.2f}')
    for k in mv:
        i=list(X.columns).index(k); z=b[i]/se[i]
        print(f'   {k:14s} beta={b[i]:+.3f} se={se[i]:.3f} z={z:+.2f} p={2*stats.norm.sf(abs(z)):.2g}')
    for k in ['kp','mlat','image']:
        i=list(X.columns).index(k); print(f'   [{k} beta={b[i]:+.3f} z={b[i]/se[i]:+.2f}]')
def moon_states(p):
    up=p.moon_alt.values>0; br=p.moon_illum.values>=50
    return {'up_bright':(up&br).astype(float),'up_dim':(up&~br).astype(float)}
def moon_proxy(p):
    ml=np.where(p.moon_alt.values>0, p.moon_illum.values/100*np.sin(np.radians(np.clip(p.moon_alt.values,0,None))),0)
    return {'moonlight':ml}
base=n[n.pos & n.colors.notna() & (pd.to_datetime(n.t,utc=True).dt.year>=2014)].copy()
base['red']=base.colors.str.contains('red'); base['pink']=base.colors.str.contains('pink'); base['green']=base.colors.str.contains('gree')
for stormlab,bb in [('all nights',base),('excl superstorm nights',base[~base.storm])]:
  for ml,sub in [('mlt available',bb[bb.mlt.notna()]),('no mlt requirement',bb)]:
    if ml=='no mlt requirement': sub=sub.drop(columns=['mlt']).assign(mlt=np.nan)
    for out in ['red','pink','green']:
        run(f'{stormlab} | {ml}', sub, moon_states, out)
    run(f'{stormlab} | {ml}', sub, moon_proxy, 'red')
