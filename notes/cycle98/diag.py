
import numpy as np
z=np.load('../cycle97/groups.npz',allow_pickle=True); R=z['R']; ep=z['ep']; G=z['G']
t=R[:,0]; day=np.floor(t).astype(int); lon=R[:,2]; lat=R[:,3]; cmd=R[:,4]; area=R[:,1]
first=np.r_[True,ep[1:]!=ep[:-1]]; fi=np.where(first)[0]; last=np.r_[ep[1:]!=ep[:-1],True]; li=np.where(last)[0]
nep=ep.max()+1; fday=np.zeros(nep,int); fday[ep[fi]]=day[fi]; lday=np.zeros(nep,int); lday[ep[li]]=day[li]
maxA=np.zeros(nep); np.maximum.at(maxA,ep,area); ndays=np.bincount(ep)
yr=1874+day/365.25
def gc(l1,b1,l2,b2):
    l1,b1,l2,b2=map(np.radians,(l1,b1,l2,b2))
    c=np.sin(b1)*np.sin(b2)+np.cos(b1)*np.cos(b2)*np.cos(l1-l2)
    return np.degrees(np.arccos(np.clip(c,-1,1)))
order=np.argsort(day,kind='stable'); ds=day[order]
for lbl,m in [('NOAA 1977-1996',(yr>=1977)&(yr<1997)),('NOAA 1997-2016',yr>=1997),('RGO',yr<1977)]:
    E=fi[(np.abs(cmd[fi])<=60)&m[fi]]
    core=[];
    for i in E:
        a=np.searchsorted(ds,day[i]); b=np.searchsorted(ds,day[i],side='right'); r=order[a:b]
        r=r[(ep[r]!=ep[i])&(fday[ep[r]]<day[i])]
        if len(r)==0: continue
        d=gc(lon[i],lat[i],lon[r],lat[r]); j=np.argmin(d)
        if d[j]<3: core.append((i,r[j],d[j]))
    ci=np.array([c[0] for c in core]); cj=np.array([c[1] for c in core])
    def num(g):
        try: return int(g)
        except: return -1
    idd=np.array([num(G[a])-num(G[b]) for a,b in zip(ci,cj)])
    # does the live group end within 2 days of the new group's birth (renumbering)?
    endsoon=np.mean((lday[ep[cj]]-day[ci])<=1)
    print(lbl,'core births',len(core),'of',len(E),
      '| new lifetime days median',np.median(ndays[ep[ci]]),'vs all',np.median(ndays[ep[E]]),
      '| new maxA median',np.median(maxA[ep[ci]]),'vs all',np.median(maxA[ep[E]]),
      '| live ends <=1 d after birth',round(endsoon,2),
      '| id diff median',np.median(idd) if len(idd) else None, 'share |diff|<=2', round(np.mean(np.abs(idd)<=2),2) if len(idd) else None)
