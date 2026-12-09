# LS-2 (prereg.md + addendum): cross-basin co-genesis |dt|<3 d; null = basin B's seasons swapped with random other seasons
import numpy as np, pandas as pd
G=pd.read_csv('/workspace/axiom-zero/notes/cycle89/genesis.csv',keep_default_na=False)
S=G[(G['def']=='usa')&(G.season>=1981)&(G.season<=2025)]
Y=np.arange(1981,2026); YR=365.2422
T={(b,s):g.t.values.astype(float) for (b,s),g in S.groupby(['basin','season'])}
def get(b,y): return T.get((b,y),np.array([]))
def cnt(A,Bb,assign):
    c=0
    for y in Y:
        a=get(A,y); yb=assign[y]; bb=get(Bb,yb)+(y-yb)*YR
        if len(a) and len(bb): c+=np.sum(np.abs(a[:,None]-bb[None,:])<3)
    return c
rng=np.random.default_rng(9101); B=2000
for A,Bb in [('NA','EP'),('WP','NA'),('WP','EP'),('NI','WP'),('SI','SP')]:
    obs=cnt(A,Bb,{y:y for y in Y})
    sims=[]
    for _ in range(B):
        asg={y:rng.choice(Y[Y!=y]) for y in Y}; sims.append(cnt(A,Bb,asg))
    sims=np.array(sims)
    print(f'{A}-{Bb} |dt|<3 d: obs {obs} null {sims.mean():.1f} ratio {obs/sims.mean():.3f} P(>=) {np.mean(sims>=obs):.4f} P(<=) {np.mean(sims<=obs):.4f}',flush=True)
