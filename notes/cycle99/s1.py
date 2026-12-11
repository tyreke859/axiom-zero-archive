
import numpy as np, glob, datetime, re
rng=np.random.default_rng(9901)
def gc(l1,b1,l2,b2):
    l1,b1,l2,b2=map(np.radians,(l1,b1,l2,b2))
    c=np.sin(b1)*np.sin(b2)+np.cos(b1)*np.cos(b2)*np.cos(l1-l2)
    return np.degrees(np.arccos(np.clip(c,-1,1)))
# NOAA/RGO
z=np.load('../cycle97/groups.npz',allow_pickle=True); AR=z['R']; AG=z['G']
ayr=1874+AR[:,0]/365.25
# DPD
rows=[]
for fn in sorted(glob.glob('../cycle98/gDPD*.txt')):
    for ln in open(fn):
        t=ln.split()
        if len(t)<17 or t[0]!='g': continue
        try:
            y,mo,d,h,mi,s=map(int,t[1:7]); gid=t[7]; W=float(t[11]); lat=float(t[12]); L=float(t[13]); lcm=float(t[14])
        except Exception: continue
        rows.append(((datetime.date(y,mo,d)-datetime.date(1874,1,1)).days+(h+mi/60)/24,W,L,lat,lcm,gid))
D=np.array([r[:5] for r in rows]); DG=np.array([r[5] for r in rows])
key=np.floor(D[:,0]).astype(int)
_,u=np.unique(np.char.add(DG.astype(str),np.char.add('_',key.astype(str))),return_index=True)
u=np.sort(u); D=D[u]; DG=DG[u]
common=set(np.floor(D[:,0]).astype(int))&set(np.floor(AR[ayr>=1977,0]).astype(int))
edges=np.arange(0,21,1.0)
def prep(R,G):
    o=np.lexsort((R[:,0],G)); R=R[o]; G=G[o]
    ep=np.zeros(len(R),int); k=0
    for i in range(1,len(R)):
        if G[i]!=G[i-1] or R[i,0]-R[i-1,0]>30: k+=1
        ep[i]=k
    return R,G,ep
def run(R,G,matched,NS=200):
    R,G,ep=prep(R,G)
    t=R[:,0]; day=np.floor(t).astype(int); area=R[:,1]; lon=R[:,2]; lat=R[:,3]; cmd=R[:,4]
    first=np.r_[True,ep[1:]!=ep[:-1]]; fi=np.where(first)[0]
    last=np.r_[ep[1:]!=ep[:-1],True]; li=np.where(last)[0]
    nep=ep.max()+1; fday=np.zeros(nep,int); fday[ep[fi]]=day[fi]; lidx=np.zeros(nep,int); lidx[ep[li]]=li
    ok=np.abs(cmd[fi])<=60
    if matched: ok&=np.array([x in common for x in day[fi]])
    E=fi[ok]
    order=np.argsort(day,kind='stable'); ds=day[order]
    out=[]
    for i in E:
        a=np.searchsorted(ds,day[i]); b=np.searchsorted(ds,day[i],side='right'); r=order[a:b]
        r=r[(ep[r]!=ep[i])&(fday[ep[r]]<day[i])]
        if len(r)==0: continue
        d=gc(lon[i],lat[i],lon[r],lat[r])
        cn=rng.uniform(-60,60,NS); lnn=lon[i]+(cn-cmd[i])
        dn=gc(lnn[:,None],lat[i],lon[r][None,:],lat[r][None,:])
        o=np.histogram(d,edges)[0]; e=np.histogram(dn.ravel(),edges)[0]/NS
        j=r[np.argmin(d)]; L=lidx[ep[j]]
        cont=(area[i]>0 and area[L]>0 and 0.5<=area[i]/area[L]<=2 and gc(lon[i],lat[i],lon[L],lat[L])<2)
        out.append(dict(t=t[i],o=o,e=e,dmin=d.min(),cont=cont,gid=G[i],lgid=G[j],lend=day[L]-day[i]))
    return out
def ratio(out,lo,hi,sel=lambda x:True):
    O=sum(x['o'][lo:hi].sum() for x in out if sel(x)); Ee=sum(x['e'][lo:hi].sum() for x in out if sel(x)); return O,Ee
def crossing(out):
    O=sum(x['o'] for x in out); Ee=sum(x['e'] for x in out); rr=O/Ee
    for k in range(len(rr)-1):
        if rr[k]>=1.0 and rr[k+1]>=0.95: return edges[k],rr
    return None,rr
res={}
sets={'RGO':(AR[ayr<1977],AG[ayr<1977],False),'N77':(AR[(ayr>=1977)&(ayr<1997)],AG[(ayr>=1977)&(ayr<1997)],False),
      'N97':(AR[(ayr>=1977+20)&(ayr<2017)],AG[(ayr>=1997)&(ayr<2017)],False),'NOAAm':(AR[ayr>=1977],AG[ayr>=1977],True),'DPDm':(D,DG,True)}
for k,(R,G,m) in sets.items():
    res[k]=run(R,G,m); c,rr=crossing(res[k])
    print(k,'n',len(res[k]),'crossing',c,' '.join(f'{x:.2f}' for x in rr),flush=True)
import pickle; pickle.dump(res,open('s1.pkl','wb'))
# H36.3
o=res['N77']
core=[x for x in o if x['dmin']<3]; sh=[x for x in o if 6<=x['dmin']<10]
print('H36.3 core n',len(core),'cont',np.mean([x['cont'] for x in core]),'| 6-10 n',len(sh),'cont',np.mean([x['cont'] for x in sh]))
print('  core lend<=1 share',np.mean([x['lend']<=1 for x in core]))
# LS-B: NOAA 2-year blocks 1985-2008, all NOAA (unmatched)
allN=run(AR[ayr>=1977],AG[ayr>=1977],False)
yrs=np.array([1874+x['t']/365.25 for x in allN])
blocks=list(range(1985,2009,2)); Ob=[];Eb=[]
for b0 in blocks:
    s=[x for x,y in zip(allN,yrs) if b0<=y<b0+2]; O,Ee=ratio(s,0,3); Ob.append(O); Eb.append(Ee)
Ob=np.array(Ob); Eb=np.array(Eb); print('LS-B blocks',' '.join(f'{b}:{o:.0f}/{e:.1f}={o/e:.2f}' for b,o,e in zip(blocks,Ob,Eb)))
def ll(rate): return np.sum(Ob*np.log(rate*Eb)-rate*Eb)
best=(-1e9,None)
for k in range(1,len(blocks)):
    r1=Ob[:k].sum()/Eb[:k].sum(); r2=Ob[k:].sum()/Eb[k:].sum(); L=ll(np.r_[np.full(k,r1),np.full(len(blocks)-k,r2)])
    if L>best[0]: best=(L,blocks[k])
from scipy.optimize import minimize
x=np.arange(len(blocks))
f=lambda p: -ll(np.exp(p[0]+p[1]*x))
mt=minimize(f,[np.log(Ob.sum()/Eb.sum()),0.0],method='Nelder-Mead'); Ltr=-mt.fun
print('LS-B step logL',best[0],'boundary',best[1],'trend logL',Ltr,'dlogL',best[0]-Ltr)
# LS-C
dpd_base=set(re.sub('[a-z]+$','',g) for g in DG)
cm=[x for x in res['NOAAm'] if x['dmin']<3]; sh=[x for x in res['NOAAm'] if 6<=x['dmin']<10]
def absent(x): 
    g=x['gid'].lstrip('0'); return g not in set(s.lstrip('0') for s in dpd_base)
dpdb=set(s.lstrip('0') for s in dpd_base)
print('LS-C core n',len(cm),'new NOAA number absent from DPD',np.mean([x['gid'].lstrip('0') not in dpdb for x in cm]),'| 6-10 n',len(sh),np.mean([x['gid'].lstrip('0') not in dpdb for x in sh]))
print('  NOAA number formats sample',[x['gid'] for x in cm[:5]],list(dpd_base)[:5])
