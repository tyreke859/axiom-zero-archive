
import csv, numpy as np, collections, math
from scipy import stats
D='/workspace/axiom-zero/notes/'
exec(open(D+'cycle113/fu.py').read().split('# county -> cbsa')[0])
c2b={}; cpop={}
for r in csv.DictReader(open(D+'cycle112/cbsa_pop.csv',encoding='latin-1')):
    if r['STCOU']: c2b[r['STCOU']]=r['CBSA']; cpop[r['STCOU']]=float(r['POPESTIMATE2021'])
f=D+'cycle114/CAINC4__ALL_AREAS_1969_2025.csv'
hdr=None; val=collections.defaultdict(dict)
for r in csv.reader(open(f,encoding='latin-1')):
    if hdr is None: hdr=r; i21=hdr.index('2021'); continue
    if len(r)<=i21: continue
    g=r[0].strip().strip('"').strip(); lc=r[4].strip()
    try: val[lc][g]=float(r[i21])
    except: pass
L=('35','36','42','45','46','47')
agg={}
for lc in L:
    s=collections.defaultdict(float); bad=set()
    for cty,b in c2b.items():
        if cty in val[lc]: s[b]+=val[lc][cty]
        else: bad.add(b)
    agg[lc]={b:v for b,v in s.items() if b not in bad}
M=np.array([r[2] for r in rows]); P=np.array([r[4] for r in rows]); k=[r[0] for r in rows]
A={lc:np.array([agg[lc].get(x,np.nan) for x in k]) for lc in L}
NW=A['35']-A['36']; NR=A['45']; ADJ=A['42']
print('identity check max |NR-(NW+ADJ)|/NR:', np.nanmax(np.abs(NR-(NW+ADJ))/NR))
ok=np.isfinite(NW)&np.isfinite(NR)&(NW>0)&(NR>0)
ov=(P>=P[M==1].min())&(P<=P[M==0].max())&ok
res={}
for nm,Y in [('NW/pop',NW),('NR/pop',NR)]:
    b,e=ols(np.log10(Y/P)[ov],[np.log10(P[ov]),M[ov]]); res[nm]=(b[2],e[2]); print('step %s %.4f +- %.4f n %d'%(nm,b[2],e[2],ov.sum()))
ratio=res['NR/pop'][0]/res['NW/pop'][0]
print('FU-A ratio %.3f ->'%ratio, 'PASS' if res['NW/pop'][0]>0 and ratio<=0.4 else 'FAIL')
sh=ADJ/NW
b,e=ols(sh[ov],[np.log10(P[ov]),M[ov]]); z=b[2]/e[2]
print('FU-B metro coef on ADJ/NW %.4f +- %.4f z %.2f one-sided P %.2g ->'%(b[2],e[2],z,stats.norm.cdf(z)),'PASS' if stats.norm.cdf(z)<0.05 else 'FAIL')
print('  mean ADJ/NW overlap metros %.3f micros %.3f; all metros %.3f all micros %.3f'%(np.mean(sh[ov&(M==1)]),np.mean(sh[ov&(M==0)]),np.nanmean(sh[ok&(M==1)]),np.nanmean(sh[ok&(M==0)])))
# LS-1
mt=ok&(M==1); lp=np.log10(P[mt])
bc={nm:ols(np.log10(Y[mt]),[lp])[0][1] for nm,Y in [('NW',NW),('NR',NR)]}
metroset=set(np.array(k)[mt])
cx=[c for c,b in c2b.items() if b in metroset and all(c in val[lc] for lc in ('35','36','45')) and cpop[c]>0]
cp=np.array([cpop[c] for c in cx]); cNW=np.array([val['35'][c]-val['36'][c] for c in cx]); cNR=np.array([val['45'][c] for c in cx])
g=(cNW>0)&(cNR>0)
bk={'NW':ols(np.log10(cNW[g]),[np.log10(cp[g])])[0][1],'NR':ols(np.log10(cNR[g]),[np.log10(cp[g])])[0][1]}
dW=bk['NW']-bc['NW']; dR=bk['NR']-bc['NR']
print('LS-1 CBSA n %d beta NW %.4f NR %.4f | county n %d beta NW %.4f NR %.4f | dNW %.4f dNR %.4f ->'%(mt.sum(),bc['NW'],bc['NR'],g.sum(),bk['NW'],bk['NR'],dW,dR),'PASS' if abs(dW)>=0.03 and abs(dW)>=2*abs(dR) else 'FAIL')
# LS-2
rng=np.random.default_rng(114); n=mt.sum()
y46=np.log10(A['46'][mt]); y45=np.log10(NR[mt]); y47=np.log10(A['47'][mt])
b46=ols(y46,[lp])[0][1]; b45=ols(y45,[lp])[0][1]; b47=ols(y47,[lp])[0][1]
d=[];d47=[]
for _ in range(1000):
    i=rng.integers(0,n,n); d.append(ols(y46[i],[lp[i]])[0][1]-ols(y45[i],[lp[i]])[0][1]); d47.append(ols(y47[i],[lp[i]])[0][1])
lo,hi=np.percentile(d,[2.5,97.5]); l7,h7=np.percentile(d47,[2.5,97.5])
print('LS-2 beta DIR %.4f beta NR %.4f diff %.4f CI [%.4f,%.4f] ->'%(b46,b45,b46-b45,lo,hi),'PASS' if lo>0 else 'FAIL')
print('LS-2b beta transfers %.4f CI [%.4f,%.4f] ->'%(b47,l7,h7),'PASS' if h7<1 else 'FAIL')
# LS-3
gz={}
for r in csv.DictReader(open(D+'cycle114/2021_Gaz_cbsa_national.txt'),delimiter='\t'):
    r={kk.strip():v.strip() for kk,v in r.items()}; gz[r['GEOID']]=(float(r['INTPTLAT']),float(r['INTPTLONG']))
def hav(a,b):
    la1,lo1=map(math.radians,a); la2,lo2=map(math.radians,b)
    h=math.sin((la2-la1)/2)**2+math.cos(la1)*math.cos(la2)*math.sin((lo2-lo1)/2)**2
    return 6371*2*math.asin(math.sqrt(h))
mets=[(k[i],P[i]) for i in range(len(k)) if M[i]==1 and k[i] in gz]
xs=[];ys=[];miss=0
for i in range(len(k)):
    if M[i]==0 and ok[i]:
        if k[i] not in gz: miss+=1; continue
        G=sum(p/max(hav(gz[k[i]],gz[m]),10)**2 for m,p in mets)
        xs.append(math.log10(G)); ys.append(sh[i])
rho,p=stats.spearmanr(xs,ys)
print('LS-3 micros n %d (missing gaz %d) rho %.3f P %.2g ->'%(len(xs),miss,rho,p),'PASS' if rho>=0.3 and p<0.01 else 'FAIL')
np.save(D+'cycle114/ls3.npy',np.array([xs,ys]))
