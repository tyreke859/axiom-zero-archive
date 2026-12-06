"""H8.5 check: column composition. Block counts per second-position column, and for greedy (T=0) column-wise growth
with SGC founders, how often each column's amino-acid SET equals the SGC's (Ser counted in both C and G). n=2000, seed 17."""
import numpy as np
from gc_grow3 import *
cols={c:[b for b in range(20) if c in blk_cols[b]] for c in 'UCAG'}
print({c:[AAS[b] for b in v] for c,v in cols.items()})
rng=np.random.default_rng(17); n=2000
for founders in ['SGC','random']:
  for sim in ['PR','KD']:
    D=dist_fn(sim); hits={c:0 for c in 'UCAG'}; allc=0
    for _ in range(n):
        P=grow(D,0,rng,founders); ok=True
        for c,v in cols.items():
            s=sorted(AAS[P[b]] for b in v); same=s==sorted(AAS[b] for b in v); hits[c]+=same; ok&=same
        allc+=ok
    print(founders,sim,{c:round(h/n,3) for c,h in hits.items()},'all four columns =SGC set:',round(allc/n,3))

print('--- softer measure: mean fraction of each column\'s SGC amino acids recovered, and mean KD per column')
sgcKD={c:np.mean([KD[AAS[b]] for b in v]) for c,v in cols.items()}
print('SGC column mean KD:',{c:round(x,2) for c,x in sgcKD.items()})
for founders in ['SGC','random']:
  for sim in ['PR','KD']:
    D=dist_fn(sim); ov={c:[] for c in 'UCAG'}; mk={c:[] for c in 'UCAG'}
    for _ in range(n):
        P=grow(D,0,rng,founders)
        for c,v in cols.items():
            got={AAS[P[b]] for b in v}; want={AAS[b] for b in v}
            ov[c].append(len(got&want)/len(want)); mk[c].append(np.mean([KD[a] for a in got]))
    print(founders,sim,'overlap',{c:round(np.mean(x),2) for c,x in ov.items()},'meanKD',{c:round(np.mean(x),2) for c,x in mk.items()})
