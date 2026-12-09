
import pandas as pd, numpy as np
from scipy.stats import binomtest, chisquare
q=pd.read_csv('../cycle83/usgs_m7_1900_2026.csv'); t=pd.to_datetime(q['time'],utc=True)
for lab,m in [('all 1900-2026',np.ones(len(q),bool)),('1973-2025',(t.dt.year>=1973)&(t.dt.year<=2025))]:
    dow=t[m].dt.day_of_week.values; n=len(dow); wk=int((dow>=5).sum()); c=np.bincount(dow,minlength=7)
    print(f'LS3 {lab}: n={n} weekend {wk/n:.3f} rel {wk/n/(2/7)-1:+.1%} p={binomtest(wk,n,2/7).pvalue:.3f} Mon..Sun {c.tolist()} chi2 p={chisquare(c).pvalue:.3f}')
