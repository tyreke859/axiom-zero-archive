import json, numpy as np, statsmodels.formula.api as smf, pandas as pd
R=pd.DataFrame(json.load(open('/workspace/axiom-zero/notes/cycle79/matches.json')))
R=R[R.era.notna()].copy(); R['gd']=R.hg-R.ag; R['yd']=R.ay-R.hy
R['d']=pd.to_datetime(R.d); R['t']=(R.d-pd.Timestamp('2020-04-01')).dt.days/365.25
R['ghost']=(R.era=='ghost').astype(int)
R2=R
for f in ['gd ~ ghost + C(lg)','gd ~ ghost + t + C(lg)','yd ~ ghost + t + C(lg)']:
    D=R.dropna(subset=['yd']) if f.startswith('yd') else R
    m=smf.ols(f,D).fit(cov_type='cluster',cov_kwds={'groups':pd.factorize(D.lg+D.s)[0]})
    print(f, 'ghost', round(m.params['ghost'],3), '±', round(m.bse['ghost'],3), ('t %.3f±%.3f'%(m.params['t'],m.bse['t'])) if 't' in m.params else '')
# pre-only trend
P=R[R.era=='pre']; m=smf.ols('gd ~ t + C(lg)',P).fit(cov_type='cluster',cov_kwds={'groups':pd.factorize(P.lg+P.s)[0]}); print('pre-only trend/yr',round(m.params['t'],3),'±',round(m.bse['t'],3))
# extrapolated pre trend to ghost midpoint
G=R[R.ghost==1]; pred=m.predict(G).mean(); print('pre-trend predicted ghost GD',round(pred,3),'observed',round(G.gd.mean(),3))
Q=R[R.era=='post']; print('pre-trend predicted post GD',round(m.predict(Q).mean(),3),'observed',round(Q.gd.mean(),3))
