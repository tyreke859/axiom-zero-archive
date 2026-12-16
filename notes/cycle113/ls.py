
import csv, pickle, numpy as np, collections
from scipy import stats
D='/workspace/axiom-zero/notes/'
exec(open(D+'cycle113/fu.py').read().split('# county -> cbsa')[0])
fu=pickle.load(open(D+'cycle113/fu.pkl','rb')); C=fu['C']
M=np.array([r[2] for r in rows]); P=np.array([r[4] for r in rows]); W=np.array([r[6] for r in rows]); E=np.array([r[5] for r in rows])
m=(M==1)&np.isfinite(C)
lw,lc,lp=np.log10(W[m]),np.log10(C[m]),np.log10(P[m])
b,e=ols(lc,[lp]); print('POSTHOC core on CBSA pop beta %.3f±%.3f n %d; corr(lc,lp) %.3f'%(b[1],e[1],m.sum(),np.corrcoef(lc,lp)[0,1]))
b,e=ols(lw,[lc]); br,er=ols(lc,[lw]); print('W on core %.3f ; reverse-regression bound 1/%.3f = %.3f'%(b[1],br[1],1/br[1]))
b,e=ols(lw,[lp]); br,er=ols(lp,[lw]); print('W on CBSA %.3f ; reverse bound %.3f'%(b[1],1/br[1]))
b,e=ols(lw,[lc,lp]); print('W on core+CBSA: core %.3f±%.3f CBSA %.3f±%.3f'%(b[1],e[1],b[2],e[2]))
b,e=ols(np.log10(E[m]),[lc,lp]); print('emp on core+CBSA: core %.3f±%.3f CBSA %.3f±%.3f'%(b[1],e[1],b[2],e[2]))
sh=C[m]/P[m]; print('core share median %.2f; share>1 count %d'%(np.median(sh),(sh>1).sum()))
# LS-B, LS-C
pl={}
for r in csv.DictReader(open(D+'cycle113/sub-est2023.csv',encoding='latin-1')):
    if r['SUMLEV']=='162': pl[(r['STATE'],r['PLACE'])]=(int(r['ESTIMATESBASE2020']),int(r['POPESTIMATE2023']),r['NAME'],r['STNAME'])
print('places',len(pl))
for col,nm in [(0,'base2020'),(1,'est2023')]:
    v=np.array([x[col] for x in pl.values()])
    Ts=list(range(20000,100001,2500)); R={}
    for T in Ts:
        a=((v>=T)&(v<1.04*T)).sum(); bb=((v>=0.96*T)&(v<T)).sum(); R[T]=(a/bb if bb else np.nan,a,bb)
    plac=[R[T][0] for T in Ts if T!=50000]
    rank=1+sum(x>=R[50000][0] for x in plac)
    print('LS-B',nm,'R(50k)=%.2f (%d/%d)'%R[50000],'rank',rank,'of',len(plac)+1,'placebo median %.2f max %.2f'%(np.nanmedian(plac),np.nanmax(plac)),'->','PASS' if rank==1 else 'FAIL')
    print('   R at 10k %s 25k %s 100k %s'%tuple('%.2f(%d/%d)'%(lambda a,b:(a/b,a,b))(((v>=T)&(v<1.04*T)).sum(),((v>=0.96*T)&(v<T)).sum()) for T in (10000,25000,100000)))
vb=np.array([x[0] for x in pl.values()]); ve=np.array([x[1] for x in pl.values()])
g=(vb>=47500)&(vb<50000); c=(vb>=45000)&(vb<47500)
a1,n1=(ve[g]>=50000).sum(),g.sum(); a2,n2=(ve[c]>=47500).sum(),c.sum()
odds,p=stats.fisher_exact([[a1,n1-a1],[a2,n2-a2]],alternative='greater')
print('LS-C crossing 50k %d/%d vs control %d/%d Fisher one-sided P %.3g ->'%(a1,n1,a2,n2,p),'PASS' if p<0.05 and a1/n1>a2/n2 else 'FAIL')
print('   crossers:',[pl[k][2]+', '+pl[k][3] for k in np.array(list(pl.keys()),dtype=object)[g&(ve>=50000)][:10]] if False else '')
