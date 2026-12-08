import numpy as np, datetime as dt
N='/workspace/axiom-zero/notes/'
rng=np.random.default_rng(882)
import sys
LO,HI=float(sys.argv[1]),float(sys.argv[2])
def ll(s):
    v=float(s[:-1]); return -v if s[-1] in 'SW' else v
def parse(f):
    out=[]; L=open(f).read().splitlines(); i=0
    while i<len(L):
        h=[x.strip() for x in L[i].split(',')]; n=int(h[2]); fx=[]
        for l in L[i+1:i+1+n]:
            p=[x.strip() for x in l.split(',')]
            fx.append((dt.datetime.strptime(p[0]+p[1],'%Y%m%d%H%M'),p[3],ll(p[4]),ll(p[5])))
        i+=n+1
        hu=[f for f in fx if f[1]=='HU']
        if hu:
            t,_,la,lo=hu[0]; out.append((t.year,(t-dt.datetime(t.year,1,1)).total_seconds()/86400,la,lo))
    return out
def hav(a,b,c,d):
    a,b,c,d=map(np.radians,(a,b,c,d)); return 2*6371*np.arcsin(np.sqrt(np.sin((c-a)/2)**2+np.cos(a)*np.cos(c)*np.sin((d-b)/2)**2))
def run(lab,H,y0,y1):
    H=[h for h in H if y0<=h[0]<=y1]; yrs=sorted(set(h[0] for h in H))
    S={y:np.array([h[1:] for h in H if h[0]==y]) for y in yrs}
    pool=np.concatenate([S[y][:,0] for y in yrs]); med=np.median(pool)
    def pairstats(S,times):
        close_near=close_far=0; succ=[]
        for y in yrs:
            t=times[y]; la=S[y][:,1]; lo=S[y][:,2]
            o=np.argsort(t); succ+=list(np.diff(t[o]))
            for i in range(len(t)):
                for j in range(i+1,len(t)):
                    if LO<=abs(t[i]-t[j])<HI:
                        if hav(la[i],lo[i],la[j],lo[j])<1500: close_near+=1
                        else: close_far+=1
        return close_near,close_far,np.mean(np.array(succ)<3)
    obs=pairstats(S,{y:S[y][:,0] for y in yrs})
    for nul in ('year-shifted',):
        sims=[]
        for _ in range(800):
            tm={}
            for y in yrs:
                n=len(S[y]); sh=(np.median(S[y][:,0])-med) if nul=='year-shifted' and n>=3 else 0
                tm[y]=rng.choice(pool,n)+rng.uniform(-3,3,n)+sh
            sims.append(pairstats(S,tm))
        sims=np.array(sims)
        print(f'{lab} null={nul}: obs close(<3d) pairs near(<1500km) {obs[0]} far {obs[1]} succ<3d {obs[2]:.3f} | null mean near {sims[:,0].mean():.1f} far {sims[:,1].mean():.1f} succ {sims[:,2].mean():.3f} | P(null<=obs) near {np.mean(sims[:,0]<=obs[0]):.3f} far {np.mean(sims[:,1]<=obs[1]):.3f} succ {np.mean(sims[:,2]<=obs[2]):.3f}')
run('AT 1966-2025',parse(N+'cycle77/hurdat2.txt'),1966,2025)
run('EP 1971-2025',parse(N+'cycle88/nepac.txt'),1971,2025)
