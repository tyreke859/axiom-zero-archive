# T06: Carnivora subclade check — is the steep order slope (~0.78) set by family offsets?
import pandas as pd,numpy as np, statsmodels.formula.api as smf
s=open('pgls5.py').read(); exec(s[:s.index("rows=[]")])
fam=dict(zip(syn2['Binomial.1.2'],syn2['Family.1.2']))
out=[]
for O in ['Carnivora','Rodentia','Chiroptera','Primates']:
    e=full[full.order==O].copy(); e['lx']=np.log10(e.M); e['ly']=np.log10(e.W); e['fam']=e.tip.map(fam)
    b=np.polyfit(e.lx,e.ly,1); e['res']=e.ly-np.polyval(b,e.lx)
    r0=smf.ols('ly~lx',e).fit(); r1=smf.ols('ly~lx+C(fam)',e).fit()
    print(f'{O}: n={len(e)} fams={e.fam.nunique()} slope {r0.params.lx:.3f}±{r0.bse.lx:.3f} -> +family {r1.params.lx:.3f}±{r1.bse.lx:.3f}')
    if O=='Carnivora':
        print(e.groupby('fam').agg(n=('M','size'),Mmed=('M','median'),res=('res','mean')).round(3).sort_values('Mmed').to_string())
