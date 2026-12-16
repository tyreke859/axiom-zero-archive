
exec(open('/workspace/axiom-zero/notes/cycle114/run.py').read().split('# LS-3')[0].replace("print(","(lambda *a,**k:None)("))
import numpy as np, math, csv
from scipy import stats, optimize
D='/workspace/axiom-zero/notes/'
# cluster bootstrap LS-1
kk=np.array(k); mets_ids=kk[mt]; byb=collections.defaultdict(list)
for j,c in enumerate(cx):
    if g[j]: byb[c2b[c]].append(j)
idx={b:i for i,b in enumerate(kk)}
yNWc=np.log10(cNW); yNRc=np.log10(cNR); lcp=np.log10(cp)
rng=np.random.default_rng(1141); dws=[];drs=[]
ids=[b for b in mets_ids if b in byb]
for _ in range(1000):
    s=rng.choice(ids,len(ids))
    ci=np.concatenate([byb[b] for b in s]); bi=np.array([idx[b] for b in s])
    lb=np.log10(P[bi])
    dws.append(ols(yNWc[ci],[lcp[ci]])[0][1]-ols(np.log10(NW[bi]),[lb])[0][1])
    drs.append(ols(yNRc[ci],[lcp[ci]])[0][1]-ols(np.log10(NR[bi]),[lb])[0][1])
print('LS-1 cluster boot dNW 95%% [%.4f,%.4f]  dNR [%.4f,%.4f]  P(|dNW|>=2|dNR|) %.3f'%(*np.percentile(dws,[2.5,97.5]),*np.percentile(drs,[2.5,97.5]),np.mean(np.abs(dws)>=2*np.abs(drs))))
# LS-3 partial
gz={}
for r in csv.DictReader(open(D+'cycle114/2021_Gaz_cbsa_national.txt'),delimiter='\t'):
    r={a.strip():v.strip() for a,v in r.items()}; gz[r['GEOID']]=(float(r['INTPTLAT']),float(r['INTPTLONG']))
def hav(a,b):
    la1,lo1=map(math.radians,a); la2,lo2=map(math.radians,b)
    h=math.sin((la2-la1)/2)**2+math.cos(la1)*math.cos(la2)*math.sin((lo2-lo1)/2)**2
    return 6371*2*math.asin(math.sqrt(h))
mets=[(k[i],P[i]) for i in range(len(k)) if M[i]==1 and k[i] in gz]
G=[];Y=[];LP=[];DN=[]
for i in range(len(k)):
    if M[i]==0 and ok[i] and k[i] in gz:
        ds=[(hav(gz[k[i]],gz[m]),p) for m,p in mets]
        G.append(math.log10(sum(p/max(d,10)**2 for d,p in ds))); Y.append(sh[i]); LP.append(math.log10(P[i])); DN.append(min(d for d,p in ds))
G,Y,LP,DN=map(np.array,(G,Y,LP,DN))
rk=lambda v: stats.rankdata(v)
def resid(a,b): bb=np.polyfit(b,a,1); return a-np.polyval(bb,b)
pr=np.corrcoef(resid(rk(G),rk(LP)),resid(rk(Y),rk(LP)))[0,1]
print('LS-3 partial Spearman (ctrl log pop) %.3f; rho(logpop, ADJ/NW) %.3f'%(pr,stats.spearmanr(LP,Y)[0]))
# LS-4
f=lambda d,a,lam,c: a*np.exp(-d/lam)+c
p0=[0.2,60,0.02]
popt,_=optimize.curve_fit(f,DN,Y,p0=p0,maxfev=20000)
bs=[]
for _ in range(500):
    i=rng.integers(0,len(DN),len(DN))
    try: bs.append(optimize.curve_fit(f,DN[i],Y[i],p0=popt,maxfev=20000)[0][1])
    except Exception: pass
lo,hi=np.percentile(bs,[2.5,97.5])
print('LS-4 n %d a %.3f lam %.1f km c %.3f; boot lam 95%% [%.1f,%.1f] (%d fits) ->'%(len(DN),*popt,lo,hi,len(bs)),'PASS' if 30<=popt[1]<=120 and lo>=15 and hi<=200 else 'FAIL')
print('  nearest-metro distance quartiles', np.percentile(DN,[25,50,75]).round(0))
for a_,b_ in [(0,50),(50,80),(80,120),(120,200),(200,2000)]:
    s=(DN>=a_)&(DN<b_); print('  d %d-%d n %d mean ADJ/NW %.3f median %.3f'%(a_,b_,s.sum(),Y[s].mean(),np.median(Y[s])))
