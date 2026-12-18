"""Post hoc: Dupoue adult rule WITHOUT SMR preference (largest mass regardless of state), genus detail, and BAS-like subset:
for each BAS snake row, find Dupoue row with same species and same mass (+-5%), prefer trial T closest to BAS Tb."""
import numpy as np, collections
exec(open('outlier.py').read().split("sn=[s")[0])
import fu_dupoue as F, fu_dupoue2 as F2
A=F2.species_adult(F.D,prefer_smr=False)
x=np.array([s['lm'] for s in A]); y=np.array([s['lv'] for s in A]); g=np.array([s['g'] for s in A])
print('no-SMR-pref adult set:')
for u in sorted(set(g)):
    k=g==u
    if k.sum()>=2 and np.ptp(x[k])>=0.3:
        print(f"   {u:14s} n={k.sum()} slope={F.ols(x[k],y[k])[1]:.3f} :: "+'; '.join(f"{A[j]['sp']} {10**A[j]['lm']:.0f}g {A[j]['state']}" for j in np.where(k)[0]))
# BAS-like subset
syn={'boa dumerili':'acrantophis dumerili','pantheropsis gutattus':'pantherophis guttatus','python reticulatus':'broghammerus reticulatus'}
dup=collections.defaultdict(list)
for d in F.D: dup[d['sp'].lower()].append(d)
B=[]
for s in S:
    if s[2]!='S': continue
    nm=syn.get(s[0].lower(),s[0].lower()); m=10**s[3]
    L=[d for d in dup.get(nm,[]) if abs(d['m']-m)/m<0.05]
    if not L: continue
    dt=min(abs(d['T']-s[5]) for d in L); L=[d for d in L if abs(abs(d['T']-s[5])-dt)<1e-9]
    B.append(dict(sp=s[0],g=s[1],lm=np.log10(m),lv=np.mean([np.log10(d['vo2']) for d in L]),T=L[0]['T'],dT=L[0]['T']-s[5],state=L[0]['state']))
print('\nBAS-like subset from Dupoue rows:',len(B),'of 59; |dT|>0.5:',sum(abs(b['dT'])>0.5 for b in B))
F.report('POSTHOC Dupoue rows matched to BAS snake rows (same species & mass)',B)

print('\nmatched subset detail:')
x=np.array([b['lm'] for b in B]); y=np.array([b['lv'] for b in B]); g=np.array([b['g'] for b in B])
for u in sorted(set(g)):
    k=g==u
    if k.sum()>=2 and np.ptp(x[k])>=0.3:
        print(f"   {u:14s} n={k.sum()} slope={F.ols(x[k],y[k])[1]:.3f} :: "+'; '.join(f"{B[j]['sp']} {10**B[j]['lm']:.0f}g T{B[j]['T']:.0f} {B[j]['state']}" for j in np.where(k)[0]))
# BAS slopes on the same matched rows
bm={s[0]:s for s in S}
xb=np.array([bm[b['sp']][3] for b in B]); yb=np.array([bm[b['sp']][4] for b in B])
F.report('POSTHOC BAS values for the same matched snake rows',[dict(lm=a,lv=c,g=b['g']) for a,c,b in zip(xb,yb,B)])
print('matched species:',sorted(b['sp'] for b in B))
