
import numpy as np, glob, datetime, re, sys
rng=np.random.default_rng(9801)
bad=0; rows=[]
for fn in sorted(glob.glob('gDPD*.txt')):
    for ln in open(fn):
        t=ln.split()
        if len(t)<17 or t[0]!='g': 
            if ln.strip(): bad+=1
            continue
        try:
            y,mo,d,h,mi,s=map(int,t[1:7]); gid=t[7]
            W=float(t[11]); lat=float(t[12]); L=float(t[13]); lcm=float(t[14])
        except Exception: bad+=1; continue
        tt=(datetime.date(y,mo,d)-datetime.date(1874,1,1)).days+(h+mi/60)/24
        rows.append((tt,W,L,lat,lcm,gid))
print('DPD rows',len(rows),'bad',bad)
D=np.array([r[:5] for r in rows]); DG=np.array([r[5] for r in rows])
z=np.load('../cycle97/groups.npz',allow_pickle=True); NR=z['R']; NG=z['G']
nyr=1874+NR[:,0]/365.25; m=(nyr>=1977); NR=NR[m]; NG=NG[m]
dd=set(np.floor(D[:,0]).astype(int)); nd=set(np.floor(NR[:,0]).astype(int))
common=dd&nd; print('days DPD',len(dd),'NOAA',len(nd),'common',len(common))
shells=[(0,3),(3,6),(6,10),(10,20),(20,40)]
def gc(l1,b1,l2,b2):
    l1,b1,l2,b2=map(np.radians,(l1,b1,l2,b2))
    c=np.sin(b1)*np.sin(b2)+np.cos(b1)*np.cos(b2)*np.cos(l1-l2)
    return np.degrees(np.arccos(np.clip(c,-1,1)))
def prep(R,G):
    o=np.lexsort((R[:,0],G)); R=R[o]; G=G[o]
    ep=np.zeros(len(R),int); k=0
    for i in range(1,len(R)):
        if G[i]!=G[i-1] or R[i,0]-R[i-1,0]>30: k+=1
        ep[i]=k
    return R,G,ep
def analyse(lbl,R,G,NS=200,ret=False):
    R,G,ep=prep(R,G)
    t=R[:,0]; day=np.floor(t).astype(int); lon=R[:,2]; lat=R[:,3]; cmd=R[:,4]
    first=np.r_[True,ep[1:]!=ep[:-1]]; fi=np.where(first)[0]
    nep=ep.max()+1; fday=np.zeros(nep,int); fday[ep[fi]]=day[fi]
    cm=np.array([x in common for x in day])
    E=fi[(np.abs(cmd[fi])<=60)&cm[fi]]
    order=np.argsort(day,kind='stable'); ds=day[order]
    obs=np.zeros(5); exp=np.zeros(5)
    for i in E:
        a=np.searchsorted(ds,day[i]); b=np.searchsorted(ds,day[i],side='right'); r=order[a:b]
        r=r[(ep[r]!=ep[i])&(fday[ep[r]]<day[i])]
        if len(r)==0: continue
        d=gc(lon[i],lat[i],lon[r],lat[r])
        cn=rng.uniform(-60,60,NS); lnn=lon[i]+(cn-cmd[i])
        dn=gc(lnn[:,None],lat[i],lon[r][None,:],lat[r][None,:])
        for k,(a_,b_) in enumerate(shells):
            obs[k]+=np.sum((d>=a_)&(d<b_)); exp[k]+=np.sum((dn>=a_)&(dn<b_))/NS
    print(lbl,'groups',nep,'emerg',len(E),' '.join(f'{a}-{b}:{o:.0f}/{e:.1f}={o/e:.2f}' for (a,b),o,e in zip(shells,obs,exp)),flush=True)
    return obs,exp
# daily dedupe for DPD: one observation per day per group (keep first)
key=np.floor(D[:,0]).astype(int)
_,u=np.unique(np.char.add(DG.astype(str),np.char.add('_',key.astype(str))),return_index=True)
D1=D[np.sort(u)]; G1=DG[np.sort(u)]
print('DPD unique group-days',len(D1))
suf=np.array([bool(re.search('[a-z]$',g)) for g in G1]); print('lettered share of group-days',suf.mean())
analyse('NOAA matched',NR,NG)
analyse('DPD matched',D1,G1)
G2=np.array([re.sub('[a-z]+$','',g) for g in G1])
analyse('DPD stripped',D1,G2)
for y0,y1 in [(1977,1996),(1997,2016)]:
    mn=(1874+NR[:,0]/365.25>=y0)&(1874+NR[:,0]/365.25<y1+1); md=(1874+D1[:,0]/365.25>=y0)&(1874+D1[:,0]/365.25<y1+1)
    analyse(f'NOAA {y0}-{y1}',NR[mn],NG[mn]); analyse(f'DPD {y0}-{y1}',D1[md],G1[md])
