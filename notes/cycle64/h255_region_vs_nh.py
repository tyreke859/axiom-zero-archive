
import numpy as np, pandas as pd
def be(fn):
    rows=[l.split() for l in open(fn) if l.strip() and not l.startswith('%')]
    df=pd.DataFrame([(int(r[0]),int(r[1]),float(r[2])) for r in rows],columns=['y','m','a'])
    g=df.groupby('y').a; return g.mean()[g.count()==12]
nh=pd.read_csv('../cycle63/hadcrut_nh.csv').set_index('Time').iloc[:,0]
Y=np.arange(1850,2021); x=nh.reindex(Y).rolling(11,center=True,min_periods=5).mean().values
for n in ['france','germany','europe']:
    s=be(n+'-TAVG-Trend.txt').reindex(Y).values
    for f0 in (1850,1900):
        fit=(Y>=f0)&(Y<=1989)&np.isfinite(s)
        b,c=np.polyfit(x[fit],s[fit],1)
        base=(Y>=1961)&(Y<=1990); w=(Y>=1990)
        print(n,f0,'beta_vs_NH %.2f r %.2f | 1990-2020 shift vs 1961-90: pred %.2f actual %.2f'%(b,np.corrcoef(x[fit],s[fit])[0,1],(c+b*x)[w].mean()-(c+b*x)[base].mean(),np.nanmean(s[w])-np.nanmean(s[base])))
print('NH shift 1990-2020 vs 1961-90 %.2f'%(nh.reindex(Y)[(Y>=1990)].mean()-nh.reindex(Y)[(Y>=1961)&(Y<=1990)].mean()))
