# LS-2b post hoc (prereg addendum 2): distance and lag decomposition of cross-basin co-genesis
import numpy as np, pandas as pd
G=pd.read_csv('/workspace/axiom-zero/notes/cycle89/genesis.csv',keep_default_na=False)
S=G[(G['def']=='usa')&(G.season>=1981)&(G.season<=2025)]
Y=np.arange(1981,2026); YR=365.2422
def hav(a1,o1,a2,o2):
    a1,o1,a2,o2=map(np.radians,(a1,o1,a2,o2))
    return 2*6371*np.arcsin(np.sqrt(np.sin((a2-a1)/2)**2+np.cos(a1)*np.cos(a2)*np.sin((o2-o1)/2)**2))
T={(b,s):g[['t','lat','lon']].values.astype(float) for (b,s),g in S.groupby(['basin','season'])}
E=np.zeros((0,3))
def get(b,y): return T.get((b,y),E)
cells=[(0,1500,0,3),(1500,3000,0,3),(3000,1e9,0,3),(0,1500,10,30),(3000,1e9,10,30)]
def cnt(A,Bb,assign,shift=None):
    c=np.zeros(len(cells))
    for y in Y:
        a=get(A,y); yb=assign[y]; bb=get(Bb,yb).copy()
        if len(a)==0 or len(bb)==0: continue
        bb[:,0]+= (y-yb)*YR + (0 if shift is None else shift[y])
        dt=np.abs(a[:,None,0]-bb[None,:,0]); d=hav(a[:,None,1],a[:,None,2],bb[None,:,1],bb[None,:,2])
        for k,(r0,r1,t0,t1) in enumerate(cells): c[k]+=np.sum((d>=r0)&(d<r1)&(dt>=t0)&(dt<t1))
    return c
rng=np.random.default_rng(9102); B=1000
for A,Bb in [('NA','EP'),('SI','SP'),('WP','NA')]:
    obs=cnt(A,Bb,{y:y for y in Y})
    s1=np.array([cnt(A,Bb,{y:rng.choice(Y[Y!=y]) for y in Y}) for _ in range(B)])
    s2=np.array([cnt(A,Bb,{y:y for y in Y},{y:rng.choice([-1,1])*rng.uniform(10,40) for y in Y}) for _ in range(B)])
    for k,c in enumerate(cells):
        print(f'{A}-{Bb} {c}: obs {obs[k]:.0f} | season-swap {s1[:,k].mean():.1f} ratio {obs[k]/s1[:,k].mean():.2f} P<= {np.mean(s1[:,k]<=obs[k]):.3f} | +-10-40d shift {s2[:,k].mean():.1f} ratio {obs[k]/s2[:,k].mean():.2f} P<= {np.mean(s2[:,k]<=obs[k]):.3f}',flush=True)
