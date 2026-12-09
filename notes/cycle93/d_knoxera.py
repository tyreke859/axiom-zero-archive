import numpy as np, sys
sys.argv=['x','ts']
exec(open('/workspace/axiom-zero/notes/cycle88/ls4.py').read().split("def run(")[0])
rng=np.random.default_rng(9304)
def knox(lab,H,y0,y1,R=750,T=3,B=3000):
    H=[h for h in H if y0<=h[0]<=y1]; yrs=sorted(set(h[0] for h in H))
    S=[np.array([h[1:] for h in H if h[0]==y]) for y in yrs]; S=[s for s in S if len(s)>=2]
    near=[hav(s[:,1][:,None],s[:,2][:,None],s[:,1][None,:],s[:,2][None,:])<R for s in S]
    iu=[np.triu_indices(len(s),1) for s in S]
    def stat(perm):
        tot=0
        for s,nr,(a,b),p in zip(S,near,iu,perm):
            t=s[:,0][p]; tot+=np.sum(nr[a,b]&(np.abs(t[a]-t[b])<T))
        return tot
    obs=stat([np.arange(len(s)) for s in S]); sims=np.array([stat([rng.permutation(len(s)) for s in S]) for _ in range(B)])
    print(f'{lab} n={sum(len(s) for s in S)} R<{R} T<{T}: obs {obs} exp {sims.mean():.1f} ratio {obs/sims.mean():.2f} P<= {np.mean(sims<=obs):.4f}',flush=True)
    return obs,sims
EP=parse(N+'cycle88/nepac.txt'); EP=[h for h in EP if h[3]>-140]
for T in (3,1):
    a=knox('EP pre 1966-1987',EP,1966,1987,750,T); b=knox('EP post 1988-2025',EP,1988,2025,750,T)
    print('  diff pre-post ratio', round(a[0]/a[1].mean()-b[0]/b[1].mean(),3))
