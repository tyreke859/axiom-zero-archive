import json, numpy as np
N='/workspace/axiom-zero/notes/'
rng=np.random.default_rng(87)
S=json.load(open(N+'cycle77/storms2.json'))
def readpsl(f):
    d={}
    for line in open(f).read().splitlines()[1:]:
        p=line.split()
        if len(p)==13 and p[0].isdigit():
            v=np.array(p[1:],float); v[v<-90]=np.nan; d[int(p[0])]=v
    return d
amo=readpsl(N+'cycle77/amo.txt'); nino=readpsl(N+'cycle81/nino.txt')
def irls(X,y,it=50):
    b=np.zeros(X.shape[1]); b[0]=np.log(y.mean())
    for _ in range(it):
        mu=np.exp(X@b); z=X@b+(y-mu)/mu; W=mu
        b=np.linalg.solve(X.T@(W[:,None]*X),X.T@(W*z))
    return b, np.exp(X@b)
def disp(X,y):
    b,mu=irls(X,y); return np.sum((y-mu)**2/mu)/(len(y)-X.shape[1]), mu
def run(label,sel,y0,y1,covs):
    yrs=np.arange(y0,y1+1); y=np.array([sum(1 for s in S if s['yr']==t and sel(s)) for t in yrs],float)
    cols=[np.ones(len(yrs)),(yrs-yrs.mean())/30]
    if 'quad' in covs: cols.append(((yrs-yrs.mean())/30)**2)
    if 'amo' in covs: cols.append(np.array([np.nanmean(amo[t][5:11]) for t in yrs]))
    if 'nino' in covs: cols.append(np.array([np.nanmean(nino[t][7:10]) for t in yrs]))
    X=np.vstack(cols).T; D,mu=disp(X,y)
    sims=np.array([disp(X,rng.poisson(mu).astype(float))[0] for _ in range(4000)])
    print(f'{label:28s} {y0}-{y1} covs {"+".join(covs) or "trend":18s} mean {y.mean():5.2f} D {D:.3f}  P(sim<=obs) {np.mean(sims<=D):.3f}  sim D 5/50/95% {np.percentile(sims,[5,50,95]).round(2)}')
long=lambda s:s['dur']>2; allst=lambda s:True; hu=lambda s:s['hu']
for sel,lab in ((long,'>2-day storms'),(allst,'all storms'),(hu,'hurricanes')):
    for covs in ([],['amo'],['amo','nino'],['quad','amo','nino']):
        run(lab,sel,1966,2022,covs)
run('>2-day storms',long,1950,2022,['amo','nino'])
run('hurricanes',hu,1950,2022,['amo','nino'])
