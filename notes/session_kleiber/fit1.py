# Kleiber exponent: method dependence on BAS (Clarke & Johnston 2025) mammal compilation.
import numpy as np, pandas as pd, statsmodels.api as sm
d=pd.read_csv('bas_metabolic_rates.csv',comment='#',encoding='latin1')
d.columns=['ref','phylum','cls','species','M','Tb','MR','unit','use']
for c in ['M','Tb','MR']: d[c]=pd.to_numeric(d[c],errors='coerce')
d['W']=np.where(d.unit.str.strip()=='mW',d.MR/1000,d.MR)
print('units by class:'); print(d.groupby('cls').unit.value_counts().head(20))
mam=d[(d.cls=='Mammalia')]
print('mammal rows',len(mam),'use==1',(mam.use==1).sum(),'unique species',mam.species.nunique(), 'unique species use==1', mam[mam.use==1].species.nunique())
m=mam[(mam.use==1)&(mam.M>0)&(mam.W>0)].copy()
x=np.log10(m.M.values); y=np.log10(m.W.values); n=len(x)
print('n',n,'mass range g',m.M.min(),m.M.max(),'decades',x.max()-x.min())
def ols(x,y):
    X=sm.add_constant(x); r=sm.OLS(y,X).fit(); return r
r=ols(x,y); b=r.params[1]; se=r.bse[1]; rr=np.corrcoef(x,y)[0,1]
print(f'OLS slope {b:.4f} SE {se:.4f} 95%CI [{r.conf_int()[1][0]:.4f},{r.conf_int()[1][1]:.4f}] r={rr:.4f} intercept(log10 W at 1 g) {r.params[0]:.4f}')
rma=np.sign(rr)*np.std(y)/np.std(x); print(f'RMA slope {rma:.4f} (=OLS/r {b/rr:.4f})')
# bootstrap
rng=np.random.default_rng(1); bs=[];bsr=[]
for i in range(5000):
    k=rng.integers(0,n,n); xx,yy=x[k],y[k]; c=np.cov(xx,yy); bs.append(c[0,1]/c[0,0]); bsr.append(np.std(yy)/np.std(xx))
print('bootstrap OLS 2.5/97.5',np.percentile(bs,[2.5,97.5]).round(4),'RMA',np.percentile(bsr,[2.5,97.5]).round(4))
# test vs 2/3 and 3/4
for t in [2/3,0.75]: print(f'z vs {t:.4f}: {(b-t)/se:.2f}')
# quadratic
X=sm.add_constant(np.column_stack([x,x**2])); q=sm.OLS(y,X).fit()
print('quadratic: coef',q.params.round(5),'SE',q.bse.round(5),'t(quad)',round(q.tvalues[2],2),'AIC lin',round(r.aic,2),'quad',round(q.aic,2))
# local slope at quantiles of mass
for xm in np.percentile(x,[5,25,50,75,95]): print(f'  local slope at M=10^{xm:.2f} g: {q.params[1]+2*q.params[2]*xm:.3f}')
# split at 10 kg and other thresholds
for thr in [1e2,1e3,1e4]:
    lo=x<np.log10(thr); a=ols(x[lo],y[lo]); c=ols(x[~lo],y[~lo])
    print(f'split {thr:g} g: below n={lo.sum()} slope {a.params[1]:.3f}±{a.bse[1]:.3f}; above n={(~lo).sum()} slope {c.params[1]:.3f}±{c.bse[1]:.3f}')
# temperature correction: Arrhenius E=0.65 eV (Gillooly) to 37C; and Q10=2.5? report both
k=8.617e-5
mt=m[m.Tb.notna()]; xt=np.log10(mt.M.values); yt=np.log10(mt.W.values); T=mt.Tb.values+273.15
print('rows with Tb',len(mt), 'Tb range',mt.Tb.min(),mt.Tb.max(),'corr(logM,Tb)',np.corrcoef(xt,mt.Tb)[0,1].round(3))
print(f' OLS same subset uncorrected {ols(xt,yt).params[1]:.4f}')
for E in [0.65,0.4,0.8]:
    yc=yt+ (E/k)*(1/T-1/310.15)/np.log(10)
    print(f' Arrhenius E={E}: slope {ols(xt,yc).params[1]:.4f}±{ols(xt,yc).bse[1]:.4f}')
# multiple regression with Tb as covariate
X=sm.add_constant(np.column_stack([xt,1/(k*T)])); mr=sm.OLS(yt*np.log(10),X).fit()
print(' joint fit ln MR ~ lnM*... : slope(log10M->lnMR scaled)',(mr.params[1]/np.log(10)).round(4),'SE',(mr.bse[1]/np.log(10)).round(4),' fitted E (eV)',(-mr.params[2]).round(3),'±',mr.bse[2].round(3))
m.to_csv('bas_mammals_used.csv',index=False)
