
import sys; sys.path.insert(0,"/workspace/axiom-zero/notes/cycle81")
from load import *
import statsmodels.api as sm
best=[]
for el in range(0,7):
  for al in range(0,13,1):
    y,t,e,a=build(elag=el,alag=al)
    X=np.column_stack([np.ones_like(t),t-2000,e,a])
    r=sm.OLS(y,X).fit()
    best.append((r.ssr,el,al,r.params.round(4)))
best.sort(key=lambda z:z[0])
for b in best[:5]: print(b)
y,t,e,a=build()
print(len(y), t[0], t[-1], 'nino', e.min(), e.max())
