# F1: T41 diagnostic validation by simulation (cycle108)
import numpy as np
rng=np.random.default_rng(108)
def zstat(y,x,g):
    u,ii=np.unique(g,return_inverse=True); n=np.bincount(ii).astype(float)
    my=np.bincount(ii,y)/n; mx=np.bincount(ii,x)/n
    T=((y-my[ii])*(x-mx[ii])).sum()
    ssy=np.bincount(ii,(y-my[ii])**2); ssx=np.bincount(ii,(x-mx[ii])**2)
    ok=n>1; V=(ssy[ok]*ssx[ok]/(n[ok]-1)).sum()
    return T/np.sqrt(V) if V>0 else 0.0
def zinj(y,x,g,d,reps=30):
    u,ii=np.unique(g,return_inverse=True); n=np.bincount(ii).astype(float)
    my=np.bincount(ii,y)/n; mx=np.bincount(ii,x)/n
    p=np.clip(my[ii]+d*(x-mx[ii]),0.001,0.999)
    return np.median([zstat((rng.random(len(y))<p).astype(float),x,g) for _ in range(reps)])
def marg(y,x): return y[x==1].mean()-y[x==0].mean()
sig=lambda t:1/(1+np.exp(-t))
def world(kind,N=20000):
    fine=rng.integers(0,500,N); med=fine//10; coarse=fine//100
    bc=rng.normal(0,0.5,5); bm=rng.normal(0,0.5,50); bf=rng.normal(0,0.5,500)
    b=-1+bc[coarse]+bm[med]+bf[fine]
    if kind=='W':
        a=rng.normal(0,0.8,500)[fine]; x=(rng.random(N)<sig(a)).astype(float); y=(rng.random(N)<sig(b+0.25*x)).astype(float)
    elif kind=='C1':
        btot=(bc[coarse]+bm[med]+bf[fine]); a=0.9*btot/0.87+rng.normal(0,0.4,N)*0
        x=(rng.random(N)<sig(a)).astype(float); y=(rng.random(N)<sig(b)).astype(float)
    else: # C2 composition only at fine level
        a=1.8*bf[fine]; x=(rng.random(N)<sig(a)).astype(float); y=(rng.random(N)<sig(b)).astype(float)
    return y,x,{'none':np.zeros(N,int),'coarse':coarse,'medium':med,'fine':fine}
res={}
for kind in ['W','C1','C2']:
    rows=[]
    for r in range(100):
        y,x,S=world(kind); d=marg(y,x); row=[d]
        for s in ['none','coarse','medium','fine']:
            zo=zstat(y,x,S[s]); zi=zinj(y,x,S[s],d,reps=15); row+= [zo,zi,zo/zi if zi>0 else np.nan]
        rows.append(row)
    R=np.array(rows); res[kind]=R
    print(kind,'marginal PM diff median',round(np.median(R[:,0]),4))
    for j,s in enumerate(['none','coarse','medium','fine']):
        zo,zi,rr=R[:,1+3*j],R[:,2+3*j],R[:,3+3*j]
        print(f'   {s:7s} z_obs med {np.median(zo):+.2f} z_inj med {np.median(zi):+.2f} r med {np.median(rr):+.2f} IQR {np.percentile(rr,25):+.2f}..{np.percentile(rr,75):+.2f} frac r>=0.5 {(rr>=0.5).mean():.2f}')
W=res['W'][:,12]; print('F1 verdict input: W frac r_fine>=0.5',(W>=0.5).mean(),'| C1 frac r_fine<0.5',(res['C1'][:,12]<0.5).mean(),'| C2',(res['C2'][:,12]<0.5).mean())
