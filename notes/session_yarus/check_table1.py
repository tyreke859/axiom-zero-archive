"""Checks on Yarus, Widmann & Knight 2009 Table 1 (transcribed in table1.tsv)."""
import csv, math, itertools
from scipy import stats
rows=list(csv.DictReader(open('table1.tsv'),delimiter='\t'))
f=lambda s: None if s=='-' else float(s)
# 1. column sums
aas={}
for r in rows: aas[r['aa']]=(int(r['sites']),int(r['totnt']),int(r['sitent']))
print("1. sums sites/totnt/sitent:",[sum(v[i] for v in aas.values()) for i in range(3)],"(paper: 337/18551/4945)")
print("   site-nt fraction per aa:",{a:round(v[2]/v[1],3) for a,v in aas.items()})
# 2. implicated sets under Corr P <= 0.01
cod=[r['codon'] for r in rows if f(r['CorrPc']) is not None and f(r['CorrPc'])<=0.01]
anti=[r['anticodon'] for r in rows if f(r['CorrPa']) is not None and f(r['CorrPa'])<=0.01]
rc=lambda s: s[::-1].translate(str.maketrans('ACGU','UGCA'))
print("2. codons CorrP<=0.01:",cod,"  anticodons:",anti)
for r in rows: assert rc(r['codon'])==r['anticodon'], r
print("   all anticodon columns are reverse complements of codons: OK")
impl=sorted(set(cod)|{rc(a) for a in anti})
e039=sorted("AGG CGG CGA AUU AUA CAC UUC UGG UAU UAC".split())
print("   implied codon set:",impl,"\n   E039 set equal:",impl==e039)
# near-threshold entries
print("   near-threshold (0.001<CorrP<=0.05):",[(r['aa'],k,r[k2],r[c]) for r in rows for k,k2,c in [('codon','codon','CorrPc'),('anti','anticodon','CorrPa')] if f(r[c]) is not None and 0.001<f(r[c])<=0.05])
# 3. Corr P = 1-(1-P)^N : infer N per aa
print("3. Corr P check, N = 2 x (#codons of aa):")
ncod={a:sum(1 for r in rows if r['aa']==a) for a in aas}
worst=0
for r in rows:
    for P,C in [(r['Pc'],r['CorrPc']),(r['Pa'],r['CorrPa'])]:
        P,C=f(P),f(C)
        if P is None: continue
        N=2*ncod[r['aa']]
        pred=-math.expm1(N*math.log1p(-P)) if P<1 else 1.0
        rel=abs(pred-C)/C
        worst=max(worst,rel)
        if rel>0.06: print("   MISMATCH",r['aa'],P,C,round(pred,4),N)
    # also with N = #codons only
print("   worst relative mismatch with N=2*ncod:",round(worst,3))
alt=[]
for r in rows:
    P,C=f(r['Pc']),f(r['CorrPc'])
    if P is not None and 1e-30<P<0.5: alt.append((r['aa'],P,C,round(-math.expm1(ncod[r['aa']]*math.log1p(-P)),4)))
print("   with N=#codons instead (codon col, P<0.5):",alt)
# 4. Fisher combination over per-triplet P (not what the paper did) for comparison
def fisher(ps):
    X=-2*sum(math.log(p) for p in ps); return X,2*len(ps),stats.chi2.sf(X,2*len(ps))
pc=[f(r['Pc']) for r in rows if f(r['Pc']) is not None]
pa=[f(r['Pa']) for r in rows if f(r['Pa']) is not None]
for name,ps in [('codons',pc),('anticodons',pa)]:
    X,df,p=fisher(ps); print(f"4. Fisher over per-triplet {name}: n={len(ps)} X2={X:.1f} df={df} p={p:.2e}")
    X,df,p=fisher([q for q in ps if q>1e-50]); print(f"   excluding the Ile extreme: X2={X:.1f} df={df} p={p:.2e}")
print("   paper (Fisher over per-aa set G-tests): codons 5.3e-45, anticodons 2.1e-46")
# What chi2 for 8 sets (df 16) gives 5.3e-45?
from scipy.optimize import brentq
for target in [5.3e-45,2.1e-46]:
    X=brentq(lambda x: stats.chi2.logsf(x,16)-math.log(target),10,1000)
    print(f"   X2 on 16 df giving {target}: {X:.1f}  (sum of -ln p over 8 sets = {X/2:.1f})")
print("   -ln(8.0e-110) for AUU alone =",round(-math.log(8.0e-110),1))
