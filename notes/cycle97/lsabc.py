
import numpy as np
z=np.load('groups.npz',allow_pickle=True); R=z['R']; ep=z['ep']
rng=np.random.default_rng(9701)
t=R[:,0]; day=np.floor(t).astype(int); area=R[:,1]; lon=R[:,2]; lat=R[:,3]; cmd=R[:,4]
# episode stats
first=np.r_[True, ep[1:]!=ep[:-1]]
fi=np.where(first)[0]
nep=ep.max()+1
fday=np.zeros(nep,int); fday[ep[fi]]=day[fi]
maxA=np.zeros(nep); np.maximum.at(maxA,ep,area)
E=fi[np.abs(cmd[fi])<=60]
print('episodes',nep,'emergences |CMD|<=60:',len(E))
# day index of records
order=np.argsort(day,kind='stable'); dsort=day[order]
def recs_on(d):
    a=np.searchsorted(dsort,d); b=np.searchsorted(dsort,d,side='right'); return order[a:b]
def gc(l1,b1,l2,b2):
    l1,b1,l2,b2=map(np.radians,(l1,b1,l2,b2))
    c=np.sin(b1)*np.sin(b2)+np.cos(b1)*np.cos(b2)*np.cos(l1-l2)
    return np.degrees(np.arccos(np.clip(c,-1,1)))
shells=[(0,3),(3,6),(6,10),(10,20),(20,40)]
NS=200
yr=1874+day/365.25
def run(sel_e, live_filter=None):
    obs=np.zeros(len(shells)); exp=np.zeros(len(shells))
    for i in sel_e:
        r=recs_on(day[i]); r=r[(ep[r]!=ep[i]) & (fday[ep[r]]<day[i])]
        if live_filter is not None: r=r[live_filter(r)]
        if len(r)==0: continue
        d=gc(lon[i],lat[i],lon[r],lat[r])
        cn=rng.uniform(-60,60,NS); ln=lon[i]+(cn-cmd[i])
        dn=gc(ln[:,None],lat[i],lon[r][None,:],lat[r][None,:])
        for k,(a,b) in enumerate(shells):
            obs[k]+=np.sum((d>=a)&(d<b)); exp[k]+=np.sum((dn>=a)&(dn<b))/NS
    return obs,exp
def show(lbl,o,e):
    print(lbl, ' '.join(f'{a}-{b}:{oo:.0f}/{ee:.1f}={oo/ee:.2f}' for (a,b),oo,ee in zip(shells,o,e)))
o,e=run(E); show('ALL',o,e)
from math import sqrt
# poisson-ish p for core
from scipy.stats import poisson
print('core P(<=obs) Poisson approx', poisson.cdf(o[0],e[0]))
ol,el=run(E,lambda r: area[r]>=300); show('LIVE large>=300',ol,el)
os_,es=run(E,lambda r: area[r]<50); show('LIVE small<50',os_,es)
pre=E[yr[E]<1977]; post=E[yr[E]>=1977]
o1,e1=run(pre); show('RGO 1874-1976',o1,e1)
o2,e2=run(post); show('USAF/NOAA 1977-2016',o2,e2)
np.savez('lsA.npz',o=o,e=e,ol=ol,el=el,os=os_,es=es,o1=o1,e1=e1,o2=o2,e2=e2)
# LS-B
hem=np.sign(lat[E]); ed=day[E]
trig=E[maxA[ep[E]]>=300]
print('triggers',len(trig))
aft=[];bef=[]
for i in trig:
    m=(np.sign(lat[E])==-np.sign(lat[i]))
    dd=ed[m]-day[i]
    aft.append(np.sum((dd>=1)&(dd<=7))); bef.append(np.sum((dd>=-7)&(dd<=-1)))
aft=np.array(aft);bef=np.array(bef)
bs=[]
for _ in range(2000):
    j=rng.integers(0,len(trig),len(trig)); bs.append(aft[j].sum()/bef[j].sum())
print('LS-B after/before',aft.sum(),bef.sum(),aft.sum()/bef.sum(),'CI',np.percentile(bs,[2.5,97.5]))
# same hemisphere for reference
aft2=[];bef2=[]
for i in trig:
    m=(np.sign(lat[E])==np.sign(lat[i]))&(E!=i)
    dd=ed[m]-day[i]; aft2.append(np.sum((dd>=1)&(dd<=7))); bef2.append(np.sum((dd>=-7)&(dd<=-1)))
print('same-hem ref after/before',sum(aft2),sum(bef2),sum(aft2)/sum(bef2))
# LS-C
obsdays=np.unique(day)
for h,lab in [(1,'N'),(-1,'S')]:
    eh=np.sort(day[E][np.sign(lat[E])==h])
    g=np.diff(eh); fobs=np.mean(g==0)
    cnt=np.zeros(len(obsdays)); idx=np.searchsorted(obsdays,eh); np.add.at(cnt,idx,1)
    k=np.ones(27)/27; rate=np.convolve(cnt,k,mode='same')
    fs=[]
    for _ in range(200):
        c=rng.poisson(rate); tot=c.sum()
        same=np.sum(np.maximum(c-1,0)); fs.append(same/(tot-1))
    print('LS-C',lab,'n',len(eh),'same-day frac',round(fobs,4),'null',round(np.mean(fs),4),'ratio',round(fobs/np.mean(fs),3),'P(>=)',np.mean(np.array(fs)>=fobs))
