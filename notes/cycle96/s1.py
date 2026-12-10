import numpy as np, sys
N='/workspace/axiom-zero/notes/'
def parse(fn):
    S=[];cur=None
    for line in open(fn):
        f=[x.strip() for x in line.split(',')]
        if f[0][:2] in('AL','EP','CP') and len(f)<=4:
            cur={'sid':f[0],'fx':[]}; S.append(cur); continue
        if f[1] not in('0000','0600','1200','1800'): continue
        d=f[0]; yr=int(d[:4])
        day=(np.datetime64(d[:4]+'-'+d[4:6]+'-'+d[6:])-np.datetime64('1900-01-01')).astype(int)+int(f[1][:2])/24
        lat=float(f[4][:-1])*(1 if f[4][-1]=='N' else -1); lon=float(f[5][:-1])*(-1 if f[5][-1]=='W' else 1)
        cur['fx'].append((yr,day,f[3],lat,lon,int(f[6])))
    return S
def gen(S,g):
    out=[]
    for s in S:
        for fx in s['fx']:
            yr,day,st,lat,lon,w=fx
            ok={'G0':w>=34,'G1':True,'G2':st in('TD','TS','HU','SD','SS'),'G3':st in('TS','HU','SS') and w>=34,'G4':w>=64}[g]
            if ok: out.append((yr,day,lat,lon,s['sid'])); break
    return out
def hav(la1,lo1,la2,lo2):
    la1,lo1,la2,lo2=map(np.radians,(la1,lo1,la2,lo2))
    a=np.sin((la2-la1)/2)**2+np.cos(la1)*np.cos(la2)*np.sin((lo2-lo1)/2)**2
    return 2*6371*np.arcsin(np.sqrt(np.clip(a,0,1)))
NA=parse(N+'cycle92/hurdat2-1851-2025-092326.txt'); EP=parse(N+'cycle92/hurdat2-nepac-1949-2025-092926.txt')
def arr(L): return np.array([x[:4] for x in L],float)
def lagcount(a,b,Y,mp):
    c=np.zeros(2)
    for y in Y:
        aa=a[a[:,0]==y]; bb=b[b[:,0]==mp[y]]
        if len(aa)==0 or len(bb)==0: continue
        s=(bb[:,1][None,:]+np.round((y-mp[y])*365.2422*4)/4)-aa[:,1][:,None]
        c[0]+=np.sum((s>=1)&(s<7)); c[1]+=np.sum((-s>=1)&(-s<7))
    return c
def directional(a,b,Y,rng,B=2000):
    obs=lagcount(a,b,Y,{y:y for y in Y})
    sims=np.array([lagcount(a,b,Y,{y:rng.choice(Y[Y!=y]) for y in Y}) for _ in range(B)])
    m=sims.mean(0); return obs,m,np.mean(sims<=obs,0)
def knox(g,y0,y1,rng,R=750,T=3,B=2000):
    S=[g[g[:,0]==y] for y in range(y0,y1+1)]; S=[s for s in S if len(s)>=2]
    near=[hav(s[:,2][:,None],s[:,3][:,None],s[:,2][None,:],s[:,3][None,:])<R for s in S]
    iu=[np.triu_indices(len(s),1) for s in S]
    def stat(P):
        return sum(np.sum(nr[i,j]&(np.abs(s[p,1][i]-s[p,1][j])<T)) for s,nr,(i,j),p in zip(S,near,iu,P))
    obs=stat([np.arange(len(s)) for s in S]); sims=np.array([stat([rng.permutation(len(s)) for s in S]) for _ in range(B)])
    return obs,sims.mean(),np.mean(sims<=obs)
if __name__=='__main__':
    rng=np.random.default_rng(9601); Y=np.arange(1988,2026)
    for g in ('G0','G1','G2','G3','G4'):
        na=arr(gen(NA,g)); ep=arr(gen(EP,g)); ep=ep[ep[:,3]>-140]
        tr=na[na[:,3]<=-75]
        nt=np.sum((tr[:,0]>=1988)&(tr[:,0]<=2025)); ne=np.sum((ep[:,0]>=1988)&(ep[:,0]<=2025))
        o,m,p=directional(tr,ep,Y,rng)
        kn=knox(na,1988,2025,rng); ke=knox(ep,1988,2025,rng)
        print(f'{g} nTrig={nt} nEP={ne} | after 1-7d {o[0]:.0f}/{m[0]:.1f}={o[0]/m[0]:.2f} P<={p[0]:.4f} | before {o[1]:.0f}/{m[1]:.1f}={o[1]/m[1]:.2f} P<={p[1]:.3f} | Knox NA {kn[0]}/{kn[1]:.1f}={kn[0]/kn[1]:.2f} P {kn[2]:.4f} | EP {ke[0]}/{ke[1]:.1f}={ke[0]/ke[1]:.2f} P {ke[2]:.4f}',flush=True)
    # genesis-time shifts between definitions (post 1988)
    for B,lab in ((NA,'NA'),(EP,'EP')):
        d0={x[4]:x[1] for x in gen(B,'G0') if x[0]>=1988}; 
        for g in ('G1','G2','G3'):
            dg={x[4]:x[1] for x in gen(B,g) if x[0]>=1988}; dd=np.array([d0[k]-dg[k] for k in d0 if k in dg])
            print(lab,g,'G0 minus',g,'days: mean',round(dd.mean(),2),'median',np.median(dd),'share 0',round(np.mean(dd==0),2),'n',len(dd))
