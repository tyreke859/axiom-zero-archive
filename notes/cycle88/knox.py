import numpy as np, sys
sys.argv=['x','ts']
exec(open('/workspace/axiom-zero/notes/cycle88/ls4.py').read().split("def run(")[0])
rng=np.random.default_rng(884)
def knox(lab,H,y0,y1,R=750,T=3,B=4000):
    H=[h for h in H if y0<=h[0]<=y1]; yrs=sorted(set(h[0] for h in H))
    S=[np.array([h[1:] for h in H if h[0]==y]) for y in yrs]
    S=[s for s in S if len(s)>=2]
    near=[hav(s[:,1][:,None],s[:,2][:,None],s[:,1][None,:],s[:,2][None,:])<R for s in S]
    iu=[np.triu_indices(len(s),1) for s in S]
    def stat(perm):
        tot=0
        for s,nr,(a,b),p in zip(S,near,iu,perm):
            t=s[:,0][p]; tot+=np.sum(nr[a,b]&(np.abs(t[a]-t[b])<T))
        return tot
    obs=stat([np.arange(len(s)) for s in S])
    sims=np.array([stat([rng.permutation(len(s)) for s in S]) for _ in range(B)])
    print(f'{lab} Knox R<{R}km T<{T}d: obs {obs} perm mean {sims.mean():.1f} P(perm<=obs) {np.mean(sims<=obs):.4f}')
for mode in ('hu','ts'):
    MODE=mode
    AT=parse(N+'cycle77/hurdat2.txt'); EP=parse(N+'cycle88/nepac.txt')
    for R,T in ((750,3),(1500,3),(750,7),(750,14)):
        knox('AT 1966-2025 '+mode,AT,1966,2025,R,T); knox('EP 1971-2025 '+mode,EP,1971,2025,R,T)
