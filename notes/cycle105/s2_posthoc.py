import io,contextlib
src=open('/workspace/axiom-zero/notes/cycle105/s1.py').read().split('# F2')[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
import numpy as np
print('SD sin(apex alt) total %.3f, within 6h LT bins (pooled) %.3f, within 2h %.3f'%(apx.std(), np.sqrt(np.mean([(apx[ltb==k]-apx[ltb==k].mean())**2 for k in range(4)] and np.concatenate([(apx[ltb==k]-apx[ltb==k].mean()) for k in range(4)])**2)), np.concatenate([(apx[lt2==k]-apx[lt2==k].mean()) for k in range(12)]).std()))
s=y==1; vv=np.array([e['v'] if e['v'] is not None else np.nan for e in loc])
X=np.column_stack([np.ones(s.sum()),apx[s]]); b=np.linalg.lstsq(X,vv[s],rcond=None)[0]; print('speed ~ apex (no LT): slope %.2f km/s per unit sin'%b[1])
X=np.column_stack([np.ones(s.sum())]+[(ltb[s]==k).astype(float) for k in range(1,4)]+[apx[s]]); b,res,_,_=np.linalg.lstsq(X,vv[s],rcond=None)
r=vv[s]-X@b; cov=np.linalg.inv(X.T@X)*r.var()*len(r)/(len(r)-X.shape[1]); print('speed ~ LT6 + apex: slope %.2f SE %.2f'%(b[-1],np.sqrt(cov[-1,-1])))
X=np.column_stack([np.ones(s.sum())]+[(lt2[s]==k).astype(float) for k in range(1,12)]+[apx[s]]); b=np.linalg.lstsq(X,vv[s],rcond=None)[0]; r=vv[s]-X@b; cov=np.linalg.inv(X.T@X)*r.var()*len(r)/(len(r)-X.shape[1]); print('speed ~ LT2 + apex: slope %.2f SE %.2f'%(b[-1],np.sqrt(cov[-1,-1])))
# speed fraction AM/PM in each hemisphere (season-latitude lever), post hoc
for nm,m in [('N',np.array([e['lat']>=0 for e in loc])),('S',np.array([e['lat']<0 for e in loc]))]:
    print(nm,'n',m.sum(),'AM frac %.3f PM frac %.3f'%(y[m&(pm==0)].mean(),y[m&(pm==1)].mean()))
