exec(open('fit.py').read().split('# LS1')[0])
from math import erfc,sqrt
c=collections.Counter(st[m]); ss=[s for s in sorted(set(st[m])) if c[s]>=3]
mx=np.array([lp[m&(st==s)].mean() for s in ss]); my=np.array([np.log10(PAY[m&(st==s)]).mean() for s in ss]); w=np.array([c[s] for s in ss])
b,se,_=ols([np.ones(len(ss)),mx],my); print('between-state slope (state means, unweighted) %.3f±%.3f n %d'%(b[1],se[1],len(ss)))
W=np.sqrt(w); b,se,_=ols([W,mx*W],my*W); print('  weighted by n metros %.3f±%.3f'%(b[1],se[1]))
# state mean wage level vs state mean log pop
mw=np.array([np.log10(PAY[m&(st==s)]/E[m&(st==s)]).mean() for s in ss]); print('  corr(state mean logpop, state mean log wage) %.3f'%np.corrcoef(mx,mw)[0,1])
lo_,hi_=P[m].min(),P[~m].max(); ov=(P>=lo_)&(P<=hi_)
for lab,y in [('emp/pop',np.log10(E/P)),('wage',np.log10(PAY/E)),('est/pop',np.log10(EST/P))]:
    b,se,_=ols([np.ones(ov.sum()),lp[ov],M[ov]],y[ov]); print('LS3 decomposition %s metro coef %.4f±%.4f'%(lab,b[2],se[2]))
b,se,_=ols([np.ones(ov.sum()),lp[ov],lp[ov]**2,lp[ov]**3,M[ov]],np.log10(PAY/P)[ov]); print('LS3 cubic pop metro coef %.4f±%.4f'%(b[-1],se[-1]))
so=sorted(set(st[ov])); D=[(st[ov]==s).astype(float) for s in so]
b,se,_=ols([lp[ov],M[ov]]+D,np.log10(PAY/P)[ov]); print('LS3 + state FE metro coef %.4f±%.4f'%(b[1],se[1]))
# matched pairs within 10% pop
idx_m=np.where(ov&(M==1))[0]; idx_u=np.where(ov&(M==0))[0]; d=[]
for i in idx_m:
    j=idx_u[np.argmin(abs(lp[idx_u]-lp[i]))]
    if abs(lp[j]-lp[i])<0.02: d.append(np.log10(PAY[i]/P[i])-np.log10(PAY[j]/P[j]))
d=np.array(d); print('matched (|dlogpop|<0.02, with replacement) n %d mean %.4f median %.4f frac>0 %.2f'%(len(d),d.mean(),np.median(d),(d>0).mean()))
# micro-only and metro-only slopes of per-capita payroll within overlap
for lab,s in [('metro',ov&(M==1)),('micro',ov&(M==0))]:
    b,se,_=ols([np.ones(s.sum()),lp[s]],np.log10(PAY/P)[s]); print('  %s per-capita slope in overlap %.3f±%.3f'%(lab,b[1],se[1]))
