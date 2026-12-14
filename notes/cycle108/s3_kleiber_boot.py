# LS4 (T06 x T41): mammal BMR slope vs taxonomic stratum fineness; plus F2 bootstrap of stratified-slope ratio — cycle108
import numpy as np, csv, json, datetime as dt
rng=np.random.default_rng(1081)
K='/workspace/axiom-zero/notes/session_kleiber/'
B=[r for r in csv.DictReader(open(K+'bas_mammals_used.csv')) if r['use']=='1']
G={r['Species']:r for r in csv.DictReader(open(K+'gbif_orders.csv'))}
sp=[];M=[];W=[];O=[];Fm=[];Gn=[]
for r in B:
    s=r['species'].strip(); g=G.get(s)
    if g is None or not g['order'] or not g['family']: continue
    sp.append(s); M.append(float(r['M'])); W.append(float(r['W'])); O.append(g['order']); Fm.append(g['family']); Gn.append(s.split()[0])
lm=np.log10(M); lw=np.log10(W); print('LS4 n species matched',len(sp),'of',len(B),'| orders',len(set(O)),'families',len(set(Fm)),'genera',len(set(Gn)))
def within(lm,lw,grp,minrange=0.0):
    grp=np.array(grp); keep=np.zeros(len(lm),bool); 
    for g in set(grp):
        k=grp==g
        if k.sum()>=2 and np.ptp(lm[k])>=minrange: keep|=k
    u,ii=np.unique(grp[keep],return_inverse=True); n=np.bincount(ii)
    a=lm[keep]-(np.bincount(ii,lm[keep])/n)[ii]; b=lw[keep]-(np.bincount(ii,lw[keep])/n)[ii]
    sl=(a*b).sum()/(a*a).sum(); res=b-sl*a; se=np.sqrt((res**2).sum()/(keep.sum()-len(n)-1)/(a*a).sum())
    return sl,se,keep.sum(),len(n)
print('   pooled OLS slope',round(np.polyfit(lm,lw,1)[0],4))
for nm,g in [('order',O),('family',Fm),('genus',Gn)]:
    for mr in [0.0,0.3]:
        sl,se,n,k=within(lm,lw,g,mr); print(f'   within-{nm:6s} (range>={mr}) slope {sl:.4f} ± {se:.4f}  n {n} strata {k}')
# dilution check: genera split by within-genus mass range
gn=np.array(Gn)
def genus_subset(lo,hi):
    ok=[g for g in set(Gn) if (gn==g).sum()>=2 and lo<=np.ptp(lm[gn==g])<hi]
    k=np.isin(gn,ok); return within(lm[k],lw[k],gn[k])
for lo,hi in [(0.3,0.6),(0.6,9)]:
    sl,se,n,k=genus_subset(lo,hi); print(f'   genera with log-mass range {lo}-{hi}: slope {sl:.4f} ± {se:.4f} n {n} genera {k}')
# bootstrap genus-level slope (resample genera)
gl=[g for g in set(Gn) if (gn==g).sum()>=2 and np.ptp(lm[gn==g])>=0.3]
bs=[]
for _ in range(2000):
    pick=rng.choice(gl,len(gl)); idx=np.concatenate([np.where(gn==g)[0] for g in pick]); lab=np.concatenate([[i]*(gn==g).sum() for i,g in enumerate(pick)])
    bs.append(within(lm[idx],lw[idx],lab)[0])
print('   genus-resampled bootstrap within-genus slope 2.5/50/97.5%',np.round(np.percentile(bs,[2.5,50,97.5]),3))
# F2 bootstrap: stratified PM slope / marginal difference
D=json.load(open('fireball_velcomp.json')); F=D['fields']; ev=[]
for r in D['data']:
    r=dict(zip(F,r))
    if r['lat'] is None: continue
    t=dt.datetime.strptime(r['date'],'%Y-%m-%d %H:%M:%S'); lat=float(r['lat'])*(1 if r['lat-dir']=='N' else -1); lon=float(r['lon'])*(1 if r['lon-dir']=='E' else -1)
    ev.append((t.year+(t.timetuple().tm_yday-1)/365.25,float(r['energy']),lat,lon,t.hour+t.minute/60,r['vel'] is not None))
A=np.array(ev,float); yrf,E,lat,lon,ut,y=A.T; x=(((ut+lon/15)%24)>=12).astype(float)
era=np.digitize(yrf,[2005.0,2009.27,2012.56]); sec=((lon+180)//45).astype(int)%8; et=np.digitize(np.log10(E),np.percentile(np.log10(E),[33.33,66.67])); lb=(np.abs(lat)>=30).astype(int)
g=(((era*8+sec)*3+et)*2+lb)
def ratio(idx):
    yy,xx,gg=y[idx],x[idx],g[idx]; u,ii=np.unique(gg,return_inverse=True); n=np.bincount(ii)
    a=xx-(np.bincount(ii,xx)/n)[ii]; b=yy-(np.bincount(ii,yy)/n)[ii]; return ((a*b).sum()/(a*a).sum())/(yy[xx==1].mean()-yy[xx==0].mean())
print('F2 stratified/marginal ratio (finest)',round(ratio(np.arange(len(y))),3),'event-bootstrap 2.5/50/97.5%',np.round(np.percentile([ratio(rng.integers(0,len(y),len(y))) for _ in range(2000)],[2.5,50,97.5]),3))
