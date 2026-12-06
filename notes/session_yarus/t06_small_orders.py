"""T06 open item 'small orders (n<15) untested': can they constrain the within-order slope at all?
Plain OLS log10(W) ~ log10(M) per order (no phylogeny, no temperature term), on the BAS mammal set
used in E029-E038 (notes/session_kleiber/bas_mammals_used.csv; orders from gbif_orders.csv)."""
import pandas as pd, numpy as np
from scipy import stats
K='../session_kleiber/'
d=pd.read_csv(K+'bas_mammals_used.csv'); o=pd.read_csv(K+'gbif_orders.csv')
om=dict(zip(o.Species,o.order)); d['order']=d.species.map(om)
print("rows",len(d),"unmapped order",d.order.isna().sum())
d=d.dropna(subset=['order']); d['x']=np.log10(d.M); d['y']=np.log10(d.W)
vc=d.order.value_counts(); print(vc.to_dict())
rows=[]
for g,c in vc.items():
    s=d[d.order==g]
    if c<3: rows.append((g,c,np.ptp(s.x),np.nan,np.nan,np.nan)); continue
    r=stats.linregress(s.x,s.y); rows.append((g,c,np.ptp(s.x),r.slope,r.stderr,stats.t.ppf(.975,c-2)*r.stderr))
t=pd.DataFrame(rows,columns=['order','n','log10M_range','slope','se','ci95_half'])
pd.set_option('display.width',200); print(t.round(3).to_string(index=False))
small=t[(t.n<15)&(t.n>=3)]
print("\nsmall orders (3<=n<15):",len(small),"; with n<3:",int((t.n<3).sum()))
# pooled small-order test: common within-order slope with own intercepts, vs 0.725 (E038) -- OLS
s=d[d.order.isin(small.order)]
X=pd.get_dummies(s.order).astype(float); X['x']=s.x
b,res,rk,sv=np.linalg.lstsq(X.values,s.y.values,rcond=None)
resid=s.y.values-X.values@b; dof=len(s)-X.shape[1]; s2=resid@resid/dof
cov=s2*np.linalg.inv([email redacted]); se=np.sqrt(cov[-1,-1])
print(f"small orders pooled, own intercepts: n={len(s)}, common slope {b[-1]:.3f} ± {se:.3f} (95% CI {b[-1]-1.96*se:.3f}–{b[-1]+1.96*se:.3f})")
# heterogeneity among small orders (OLS F test: separate slopes vs common)
X2=X.copy()
for g in small.order[1:]: X2['x_'+g]=(s.order==g)*s.x
b2=np.linalg.lstsq(X2.values,s.y.values,rcond=None)[0]; r2=s.y.values-X2.values@b2
F=((resid@resid-r2@r2)/(X2.shape[1]-X.shape[1]))/((r2@r2)/(len(s)-X2.shape[1]))
print(f"slope heterogeneity among small orders (OLS F): F={F:.2f}, df=({X2.shape[1]-X.shape[1]},{len(s)-X2.shape[1]}), p={stats.f.sf(F,X2.shape[1]-X.shape[1],len(s)-X2.shape[1]):.3f}")

# like-for-like comparison: same OLS model (own intercepts, common slope) for the 8 big orders, and a test small vs big slope
big=t[t.n>=15].order.tolist(); u=d[d.order.isin(big+small.order.tolist())].copy()
u['grp_small']=u.order.isin(small.order).astype(float)
X=pd.get_dummies(u.order).astype(float); X['x']=u.x; X['x_small']=u.x*u.grp_small
b=np.linalg.lstsq(X.values,u.y.values,rcond=None)[0]; r=u.y.values-X.values@b; dof=len(u)-X.shape[1]
cov=(r@r/dof)*np.linalg.inv([email redacted])
print(f"\nOLS own intercepts, big orders common slope {b[-2]:.3f} ± {np.sqrt(cov[-2,-2]):.3f}; small-order slope difference {b[-1]:+.3f} ± {np.sqrt(cov[-1,-1]):.3f} (t={b[-1]/np.sqrt(cov[-1,-1]):.2f}, p={2*stats.t.sf(abs(b[-1]/np.sqrt(cov[-1,-1])),dof):.3f})")
