import numpy as np, sys
sys.argv=['x','ts']
exec(open('/workspace/axiom-zero/notes/cycle88/ls4.py').read().split("def run(")[0])
rng=np.random.default_rng(885)
LAGS=[0,1,2,3,5,7,10,14]
AT=parse(N+'cycle77/hurdat2.txt'); EP=parse(N+'cycle88/nepac.txt')
for lab,H,y0 in (('AT',AT,1966),('EP',EP,1971)):
    H=[h for h in H if y0<=h[0]<=2025]; yrs=sorted(set(h[0] for h in H))
    S=[np.array([h[1:] for h in H if h[0]==y]) for y in yrs]; S=[s for s in S if len(s)>=2]
    near=[hav(s[:,1][:,None],s[:,2][:,None],s[:,1][None,:],s[:,2][None,:])<750 for s in S]
    iu=[np.triu_indices(len(s),1) for s in S]
    def stat(perm):
        c=np.zeros(len(LAGS)-1)
        for s,nr,(a,b),p in zip(S,near,iu,perm):
            t=s[:,0][p]; d=np.abs(t[a]-t[b])[nr[a,b]]
            c+=np.histogram(d,bins=LAGS)[0]
        return c
    obs=stat([np.arange(len(s)) for s in S]); sims=np.array([stat([rng.permutation(len(s)) for s in S]) for _ in range(3000)])
    print(lab,'TS genesis <750km, lag bins',LAGS,'obs',obs.astype(int),'perm mean',sims.mean(0).round(1),'ratio',(obs/sims.mean(0)).round(2),'P(perm<=obs)',[round(float(np.mean(sims[:,j]<=obs[j])),3) for j in range(len(obs))])
