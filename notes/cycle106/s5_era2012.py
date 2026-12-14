import io,contextlib,numpy as np
with contextlib.redirect_stdout(io.StringIO()): exec(open('s1.py').read())
yrf=np.array([e['t'].year+e['t'].timetuple().tm_yday/365.25 for e in loc])
e12=(yrf>=2012.56).astype(float)
X=np.column_stack([B,e12,pm]); b,se=coef(X,y); d1=logit(X[:,:-1],y); d2=logit(X,y)
print('post hoc: PM coef with extra 2012.56 step %.3f se %.3f LR %.2f P %.4f'%(b[-1],se[-1],d1-d2,chi2.sf(d1-d2,1)))
for nm,m in [('<2012.56',e12==0),('2012.56-2017',(e12==1)&(era==0)),('2018+',era==1)]:
    print('  %s n %d AM %.3f PM %.3f'%(nm,m.sum(),y[m&(pm==0)].mean(),y[m&(pm==1)].mean()))
