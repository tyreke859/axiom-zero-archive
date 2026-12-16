
import csv, pickle, numpy as np, collections, zipfile, io, math
from scipy import stats
D='/workspace/axiom-zero/notes/'
rows=pickle.load(open(D+'cycle112/rows.pkl','rb'))
def ols(y,X):
    X=np.column_stack([np.ones(len(y))]+X); b=np.linalg.lstsq(X,y,rcond=None)[0]; e=y-X@b
    n,k=X.shape; XtXi=np.linalg.inv(X.T@X); V=XtXi@(X.T*(e**2))@X@XtXi*n/(n-k)
    return b,np.sqrt(np.diag(V))
# county -> cbsa, pop
c2b={}; cpop={}
for r in csv.DictReader(open(D+'cycle112/cbsa_pop.csv',encoding='latin-1')):
    if r['STCOU']: c2b[r['STCOU']]=r['CBSA']
# UA pops and main county by land part
uapop={r['UACE']:int(r['POP']) for r in csv.DictReader(open(D+'cycle75/ua2020.csv'))}
best={}
for line in open(D+'cycle113/ua_county.txt'):
    f=line.rstrip('\n').split('|')
    if f[1]=='' or not f[15].isdigit(): continue
    ua,cty,land=f[1],f[8],int(f[15] or 0)
    if ua not in best or land>best[ua][1]: best[ua]=(cty,land)
core={}
for ua,(cty,_) in best.items():
    b=c2b.get(cty)
    if b and ua in uapop: core[b]=max(core.get(b,0),uapop[ua])
# BEA 2021 total employment
bea={}
for r in csv.reader(open(D+'cycle113/CAEMP25N__ALL_AREAS_2001_2022.csv',encoding='latin-1')):
    if len(r)>=29 and r[4].strip()=='10':
        g=r[0].strip().strip('"').strip()
        try: bea[g]=float(r[28])
        except: pass
beab=collections.defaultdict(float); miss=collections.Counter()
for cty,b in c2b.items():
    if cty in bea: beab[b]+=bea[cty]
    else: miss[b]+=1
# CBP 2019
cbp19={}
with zipfile.ZipFile(D+'cycle113/cbp19msa.zip') as z:
    for r in csv.DictReader(io.TextIOWrapper(z.open('cbp19msa.txt'),encoding='latin-1')):
        if r['naics']=='------': cbp19[r['msa']]=(float(r['emp']),float(r['ap'])*1000)
k=[r[0] for r in rows]; M=np.array([r[2] for r in rows]); P=np.array([r[4] for r in rows]); E=np.array([r[5] for r in rows]); W=np.array([r[6] for r in rows])
lo,hi=P[M==1].min(),P[M==0].max(); ov=(P>=lo)&(P<=hi)
C=np.array([core.get(x,np.nan) for x in k]); B=np.array([beab.get(x,np.nan) if miss[x]==0 else np.nan for x in k])
print('core found',np.isfinite(C).sum(),'of',len(k),'; overlap',ov.sum(),'with core',(ov&np.isfinite(C)).sum(),'with BEA',(ov&np.isfinite(B)).sum())
print('sanity: metros with core<50k',((M==1)&(C<50000)).sum(),'micros with core>=50k',((M==0)&(C>=50000)).sum())
lp=np.log10(P)
s=ov&np.isfinite(C)
b0,e0=ols(np.log10(W/P)[s],[lp[s],M[s]]); b1,e1=ols(np.log10(W/P)[s],[lp[s],M[s],np.log10(C[s])])
print('FU1 n',s.sum(),'metro w/o core %.4f±%.4f ; with core %.4f±%.4f ; core coef %.4f±%.4f ; ratio %.2f -> %s'%(b0[2],e0[2],b1[2],e1[2],b1[3],e1[3],b1[2]/b0[2],'PASS' if b1[2]<0.5*b0[2] else 'FAIL'))
s2=ov&np.isfinite(B)
bc,ec=ols(np.log10(E/P)[s2],[lp[s2],M[s2]]); bb,eb=ols(np.log10(B/P)[s2],[lp[s2],M[s2]])
print('FU2 n',s2.sum(),'CBP emp step %.4f±%.4f ; BEA emp step %.4f±%.4f ; ratio %.2f -> %s'%(bc[2],ec[2],bb[2],eb[2],bb[2]/bc[2],'PASS' if bb[2]<0.5*bc[2] else 'FAIL'))
bn,en=ols(np.log10((B-E)/P)[s2&(B>E)],[lp[s2&(B>E)],M[s2&(B>E)]]); print('  post hoc non-CBP jobs/pop step %.4f±%.4f n %d; share B>E %d/%d'%(bn[2],en[2],(s2&(B>E)).sum(),(s2&(B>E)).sum(),s2.sum()))
W19=np.array([cbp19.get(x,(np.nan,np.nan))[1] for x in k]); s3=ov&np.isfinite(W19)&(W19>0)
b3,e3=ols(np.log10(W19/P)[s3],[lp[s3],M[s3]]); z=b3[2]/e3[2]; p=2*stats.norm.sf(abs(z))
print('FU3 n',s3.sum(),'2019 metro step %.4f±%.4f P %.2g -> %s'%(b3[2],e3[2],p,'PASS' if b3[2]>0 and p<0.05 else 'FAIL'))
m=(M==1)&np.isfinite(C); med=np.median(P[m]); out={}
for nm,X in [('cbsa',P),('core',C)]:
    r=[]
    for h in [P<med,P>=med]:
        ss=m&h; b,e=ols(np.log10(W[ss]),[np.log10(X[ss])]); r.append((b[1],e[1]))
    out[nm]=r; print('LS-A',nm,'low %.3f±%.3f high %.3f±%.3f d %.3f'%(r[0][0],r[0][1],r[1][0],r[1][1],r[1][0]-r[0][0]))
dc=out['core'][1][0]-out['core'][0][0]; db=out['cbsa'][1][0]-out['cbsa'][0][0]
print('LS-A ->','PASS' if dc<0.5*db else 'FAIL')
bf,ef=ols(np.log10(W[m]),[np.log10(C[m])]); print('  post hoc full-metro beta on core %.3f±%.3f'%(bf[1],ef[1]))
pickle.dump(dict(C=C,B=B,W19=W19),open(D+'cycle113/fu.pkl','wb'))
