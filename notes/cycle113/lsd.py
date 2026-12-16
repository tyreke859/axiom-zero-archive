
import csv, pickle, numpy as np, collections
D='/workspace/axiom-zero/notes/'
exec(open(D+'cycle113/fu.py').read().split('# county -> cbsa')[0])
c2b={}
for r in csv.DictReader(open(D+'cycle112/cbsa_pop.csv',encoding='latin-1')):
    if r['STCOU']: c2b[r['STCOU']]=r['CBSA']
f=D+'cycle113/CAINC4__ALL_AREAS_1969_2025.csv'
hdr=None; val=collections.defaultdict(dict); desc={}
for r in csv.reader(open(f,encoding='latin-1')):
    if hdr is None: hdr=r; i21=hdr.index('2021'); continue
    if len(r)<=i21: continue
    g=r[0].strip().strip('"'); lc=r[4].strip()
    if g=='01001': desc[lc]=r[6].strip()
    try: val[lc][g]=float(r[i21])
    except: pass
print({k:desc[k] for k in ('10','35','42','45','46','47','50','60','70')  if k in desc})
agg={}
for lc in ('10','35'):
    s=collections.defaultdict(float); bad=set()
    for cty,b in c2b.items():
        if cty in val[lc]: s[b]+=val[lc][cty]
        else: bad.add(b)
    agg[lc]={b:v for b,v in s.items() if b not in bad}
M=np.array([r[2] for r in rows]); P=np.array([r[4] for r in rows]); k=[r[0] for r in rows]
PI=np.array([agg['10'].get(x,np.nan) for x in k]); EW=np.array([agg['35'].get(x,np.nan) for x in k])
m=(M==1)&np.isfinite(PI)&np.isfinite(EW)&(EW>0)
lp=np.log10(P[m]); yw=np.log10(EW[m]); yr=np.log10(PI[m])
bw=ols(yw,[lp])[0][1]; br=ols(yr,[lp])[0][1]
rng=np.random.default_rng(113); d=[]
n=m.sum()
for _ in range(1000):
    i=rng.integers(0,n,n); d.append(ols(yw[i],[lp[i]])[0][1]-ols(yr[i],[lp[i]])[0][1])
lo,hi=np.percentile(d,[2.5,97.5])
print('LS-D n %d beta_work %.4f beta_res %.4f diff %.4f CI [%.4f, %.4f] ->'%(n,bw,br,bw-br,lo,hi),'PASS' if bw-br>=0.03 and lo>0 else 'FAIL')
W=np.array([r[6] for r in rows]); print('  post hoc CBP payroll beta same sample %.4f'%ols(np.log10(W[m]),[lp])[0][1])
ov=(P>=P[M==1].min())&(P<=P[M==0].max())&np.isfinite(PI)&np.isfinite(EW)&(EW>0)
for nm,Y in [('PI/pop',PI),('earn_work/pop',EW)]:
    b,e=ols(np.log10(Y/P)[ov],[np.log10(P[ov]),M[ov]]); print('  post hoc metro step %s %.4f±%.4f n %d'%(nm,b[2],e[2],ov.sum()))
