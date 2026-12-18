"""Cycle 119 LS-2: within-species (ontogenetic/size-series) slopes in Dupoue 2017 vs interspecific slopes.
Series = same species, same study, same trial temperature, same metabolic state, >=3 distinct masses, mass range >=0.3 dex."""
import numpy as np, collections
import fu_dupoue as F
by=collections.defaultdict(dict)
for d in F.D:
    key=(d['sp'],d['study'],d['T'],d['state'])
    by[key].setdefault(round(d['m'],3),[]).append(d['vo2'])
res=[]
for key,mm in by.items():
    if len(mm)>=3:
        x=np.log10(np.array(sorted(mm))); y=np.array([np.mean(np.log10(mm[m])) for m in sorted(mm)])
        if np.ptp(x)>=0.3:
            b=np.polyfit(x,y,1)[0]; res.append((key,len(x),np.ptp(x),b))
for r in sorted(res,key=lambda r:r[0]): print(f"  {r[0][0]:26s} study {r[0][1]:12s} T={r[0][2]:4.1f} {r[0][3]} nmass={r[1]} range={r[2]:.2f} slope={r[3]:.3f}")
b=np.array([r[3] for r in res])
print(f"series n={len(b)}; median slope={np.median(b):.3f}; mean={b.mean():.3f}; range [{b.min():.3f},{b.max():.3f}]")
# relaxed: >=2 masses, range>=0.3
res2=[]
for key,mm in by.items():
    if len(mm)>=2:
        x=np.log10(np.array(sorted(mm))); y=np.array([np.mean(np.log10(mm[m])) for m in sorted(mm)])
        if np.ptp(x)>=0.3: res2.append(np.polyfit(x,y,1)[0])
b2=np.array(res2); print(f"relaxed (>=2 masses) series n={len(b2)}; median={np.median(b2):.3f}; mean={b2.mean():.3f}")
