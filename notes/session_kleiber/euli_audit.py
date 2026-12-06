# T06 (iv): Eulipotyphla record audit — why is the OLS order slope so shallow (0.47)?
import pandas as pd,numpy as np, statsmodels.formula.api as smf
s=open('pgls5.py').read(); exec(s[:s.index("rows=[]")])
e=full[full.order=='Eulipotyphla'].copy(); e['lx']=np.log10(e.M); e['ly']=np.log10(e.W)
fam=dict(zip(syn2['Binomial.1.2'],syn2['Family.1.2'])); e['fam']=e.tip.map(fam); e['genus']=e.tip.str.split('_').str[0]
sor={'Sorex','Blarina','Neomys','Cryptotis','Notiosorex'}; cro={'Crocidura','Suncus'}
e['grp']=np.where(e.genus.isin(sor),'Soricinae',np.where(e.genus.isin(cro),'Crocidurinae',e.fam))
b=np.polyfit(e.lx,e.ly,1); e['res']=e.ly-np.polyval(b,e.lx)
print(e.groupby('grp').agg(n=('M','size'),Mmed=('M','median'),res=('res','mean'),Tb=('Tb','mean')).round(3))
for f in ['ly~lx','ly~lx+C(fam)','ly~lx+C(grp)','ly~lx+Tb','ly~lx+Tb+C(grp)']:
    dd=e.dropna(subset=['Tb']) if 'Tb' in f else e
    r=smf.ols(f,dd).fit(); print(f'{f:22s} n={len(dd)} slope={r.params.lx:.3f}±{r.bse.lx:.3f}'+(f' Tb={r.params.Tb:.3f}' if 'Tb' in f else ''))
sc=e[e.grp.isin(['Soricinae','Crocidurinae'])]
for g,dd in sc.groupby('grp'): r=smf.ols('ly~lx',dd).fit(); print(g,'within slope',round(r.params.lx,3),'±',round(r.bse.lx,3),'n',len(dd))
