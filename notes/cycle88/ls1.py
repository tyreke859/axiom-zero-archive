import numpy as np, datetime as dt
N='/workspace/axiom-zero/notes/'
rng=np.random.default_rng(88)
def parse(f):
    out=[]; L=open(f).read().splitlines(); i=0
    while i<len(L):
        h=[x.strip() for x in L[i].split(',')]; n=int(h[2]); fixes=[]
        for l in L[i+1:i+1+n]:
            p=[x.strip() for x in l.split(',')]
            t=dt.datetime.strptime(p[0]+p[1],'%Y%m%d%H%M'); fixes.append((t,p[3],int(p[6])))
        i+=n+1
        hu=[t for t,s,v in fixes if s=='HU']
        ts=any(s in('TS','HU') for t,s,v in fixes)
        yr=fixes[0][0].year
        out.append(dict(id=h[0],yr=yr,hu=len(hu)>0,huform=min(hu) if hu else None,ts=ts))
    return out
def readpsl(f):
    d={}
    for line in open(f).read().splitlines()[1:]:
        p=line.split()
        if len(p)==13 and p[0].isdigit():
            v=np.array(p[1:],float); v[v<-90]=np.nan; d[int(p[0])]=v
    return d
amo=readpsl(N+'cycle77/amo.txt'); nino=readpsl(N+'cycle81/nino.txt')
def irls(X,y,it=60):
    b=np.zeros(X.shape[1]); b[0]=np.log(y.mean())
    for _ in range(it):
        mu=np.exp(X@b); z=X@b+(y-mu)/mu; b=np.linalg.solve(X.T@(mu[:,None]*X),X.T@(mu*z))
    return b,np.exp(X@b)
def disp(X,y):
    b,mu=irls(X,y); return np.sum((y-mu)**2/mu)/(len(y)-X.shape[1]),mu
def run(lab,S,sel,y0,y1,covs):
    yrs=np.arange(y0,y1+1); y=np.array([sum(1 for s in S if s['yr']==t and sel(s)) for t in yrs],float)
    cols=[np.ones(len(yrs)),(yrs-yrs.mean())/30]
    if 'amo' in covs: cols.append(np.array([np.nanmean(amo[t][5:11]) for t in yrs]))
    if 'nino' in covs: cols.append(np.array([np.nanmean(nino[t][7:10]) for t in yrs]))
    X=np.vstack(cols).T; D,mu=disp(X,y)
    sims=np.array([disp(X,rng.poisson(mu).astype(float))[0] for _ in range(4000)])
    print(f'{lab:34s} {y0}-{y1} {"+".join(covs) or "trend":9s} mean {y.mean():5.2f} D {D:.3f} P(sim<=obs) {np.mean(sims<=D):.3f} sim5/50/95 {np.percentile(sims,[5,50,95]).round(2)}')
    return y
EP=parse(N+'cycle88/nepac.txt'); AT=parse(N+'cycle77/hurdat2.txt')
print('EP storms',len(EP),'AT storms',len(AT), 'AT last yr', max(s['yr'] for s in AT))
hu=lambda s:s['hu']; tsonly=lambda s:s['ts'] and not s['hu']
print('== P1a/P1b NE Pacific (pre-registered: trend+nino) ==')
run('EP hurricanes',EP,hu,1971,2025,['nino'])
run('EP TS-only',EP,tsonly,1971,2025,['nino'])
run('EP hurricanes (trend only)',EP,hu,1971,2025,[])
run('EP hurricanes 1966-2025',EP,hu,1966,2025,['nino'])
print('== P1c Atlantic 1900-1965 (trend+amo+nino) ==')
run('AT hurricanes (amo only; nino starts 1948)',AT,hu,1900,1965,['amo'])
run('AT TS-only (amo only)',AT,tsonly,1900,1965,['amo'])
run('AT hurricanes',AT,hu,1948,1965,['amo','nino'])
print('== reference: E125 setup reproduced on this parse ==')
run('AT hurricanes',AT,hu,1966,2022,['amo','nino'])
run('AT TS-only',AT,tsonly,1966,2022,['amo','nino'])
# LS3 within-season spacing
def spacing(S,y0,y1,lab,thr=3.0):
    seasons={}
    for s in S:
        if s['hu'] and y0<=s['yr']<=y1:
            t=s['huform']; doy=(t-dt.datetime(t.year,1,1)).total_seconds()/86400
            seasons.setdefault(s['yr'],[]).append(doy)
    pool=np.concatenate([np.array(v) for v in seasons.values()])
    def stat(ss):
        g=[]; 
        for v in ss:
            v=np.sort(v); g+=list(np.diff(v))
        g=np.array(g); return np.mean(g<thr), len(g)
    obs,ng=stat(seasons.values())
    sims=[]
    for _ in range(4000):
        ss=[rng.choice(pool,len(v))+rng.uniform(-3,3,len(v)) for v in seasons.values()]
        sims.append(stat(ss)[0])
    sims=np.array(sims)
    print(f'{lab}: gaps {ng}, frac<{thr}d obs {obs:.3f}  null 10/50/90% {np.percentile(sims,[10,50,90]).round(3)}  P(null<=obs) {np.mean(sims<=obs):.3f}')
print('== LS3 within-season formation spacing ==')
for thr in (3.0,1.0,5.0):
    spacing(AT,1966,2025,'AT 1966-2025',thr); spacing(EP,1971,2025,'EP 1971-2025',thr)
