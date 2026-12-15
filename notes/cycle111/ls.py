import os; os.chdir('/workspace/axiom-zero/notes/cycle110')
exec(open('ls234.py').read().split("print('== LS2")[0])
from global_land_mask import globe
from scipy.spatial import cKDTree
# re-read nst, gap
R2=[]
for f in sorted(glob.glob('/workspace/axiom-zero/notes/cycle100/glob_*.csv')):
    for r in csv.DictReader(open(f)):
        if r['type']!='earthquake' or not r['mag']: continue
        t=dt.datetime.strptime(r['time'][:19],'%Y-%m-%dT%H:%M:%S').replace(tzinfo=dt.timezone.utc)
        R2.append((t.timestamp(),float(r['nst']) if r['nst'] else np.nan,float(r['gap']) if r['gap'] else np.nan))
R2.sort(key=lambda x:x[0]); assert np.allclose([x[0] for x in R2],TS)
NST=np.array([x[1] for x in R2]); GAP=np.array([x[2] for x in R2])
near=np.load('/workspace/axiom-zero/notes/cycle107/near.npy')
fx=np.isin(np.round(DEP,2),[10.0,33.0,35.0]).astype(float)
def base2(s,cs=10):
    m=np.round(MAG[s]*10).astype(int); cols=[np.ones(s.sum())]
    for v in np.unique(m)[1:]: cols.append((m==v).astype(float))
    blk=(YR[s]-2000)//5
    for k in np.unique(blk)[1:]: cols.append((blk==k).astype(float))
    nl=int(360//cs); cell=((LAT[s]+90)//cs).astype(int)*nl+((LON[s]+180)//cs).astype(int)%nl
    u,c=np.unique(cell,return_counts=True); big=u[c>=30]
    for v in big[1:]: cols.append((cell==v).astype(float))
    return np.column_stack(cols)
def xyz(la,lo):
    la=np.radians(la); lo=np.radians(lo); return np.column_stack([np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)])
gla,glo=np.meshgrid(np.arange(-89.5,90,1.0),np.arange(-179.5,180,1.0),indexing='ij')
land=globe.is_land(gla,glo); LLA=gla[land]; LLO=glo[land]; tree=cKDTree(xyz(LLA,LLO))
S=(NET=='us')&(MAG>=4.5)&(MAG<5.0-1e-9)&MAIN&~near
d,i=tree.query(xyz(LAT[S],LON[S])); lonland=np.full(len(TS),np.nan); lonland[S]=LLO[i]
# secondary: circular mean lon of land within 30 deg
r30=2*np.sin(np.radians(30)/2); lon30=np.full(len(TS),np.nan)
idx=np.where(S)[0]
for j,nb in zip(idx,tree.query_ball_point(xyz(LAT[S],LON[S]),r30)):
    if nb: z=np.exp(1j*np.radians(LLO[nb])).mean(); lon30[j]=np.degrees(np.angle(z))
def dlon(a,b): return np.abs(((a-b+180)%360)-180)
print('LS1 sample n',S.sum(),'fixed share',round(fx[S].mean(),4),'median |lon_event-lon_land|',round(np.median(dlon(LON[S],lonland[S])),1),'share >=22.5deg',round(np.mean(dlon(LON[S],lonland[S])>=22.5),3))
def cmp(s,proxy,lab,cs=10,y=None):
    y=fx[s] if y is None else y
    LTp=(UT[s]+proxy[s]/15)%24; B=base2(s,cs)
    d0,_=logit(np.column_stack([B,H(UT[s])]),y)
    dE,_=logit(np.column_stack([B,H(UT[s]),H(LT[s])]),y)
    dP,_=logit(np.column_stack([B,H(UT[s]),H(LTp)]),y)
    dEP,_=logit(np.column_stack([B,H(UT[s]),H(LT[s]),H(LTp)]),y)
    a=dE-dEP; b=dP-dEP
    print(f'{lab:42s} n {s.sum():6d} | LTev|UT {d0-dE:5.1f} P {chi2.sf(d0-dE,4):.3g} | LTproxy|UT {d0-dP:5.1f} P {chi2.sf(d0-dP,4):.3g} | proxy|UT+ev {a:5.1f} P {chi2.sf(a,4):.3g} | ev|UT+proxy {b:5.1f} P {chi2.sf(b,4):.3g}')
    return a,b
print('== LS1')
a,b=cmp(S,lonland,'nearest land (primary)')
ok=~np.isnan(lon30); cmp(S&ok,lon30,'land mean lon within 30deg (secondary)')
sep=S&(dlon(LON,np.nan_to_num(lonland))>=22.5); cmp(sep,lonland,'nearest land, separation>=22.5deg')
LS1pass=(a>b) and chi2.sf(a,4)<0.05
print('LS1 pass:',LS1pass)
print('== LS4')
if LS1pass:
    cmp(S,lonland,'nearest land, 5-deg cells',cs=5)
else: print('not run (LS1 failed)')
print('== LS2 nst')
print('nst present share (sample)',round(np.mean(~np.isnan(NST[S])&(NST[S]>0)),3),' gap present',round(np.mean(~np.isnan(GAP[S])),3))
s2=S&~np.isnan(NST)&(NST>0)
if s2.sum()>2000:
    blk=(YR-2000)//5; low=np.zeros(len(TS))
    for k in np.unique(blk[s2]):
        m=s2&(blk==k); low[m]=(NST[m]<np.median(NST[m])).astype(float)
    lrtest(s2,low[s2],'low-nst indicator (open ocean M4.5-5)')
    prof=[low[s2&((LT//3).astype(int)==k)].mean() for k in range(8)]; print('  low-nst by 3h LT',[round(x,3) for x in prof],'overall',round(low[s2].mean(),3))
    print('  corr(fixed, low-nst)',round(np.corrcoef(fx[s2],low[s2])[0,1],3))
s3=S&~np.isnan(GAP)
if s3.sum()>2000:
    blk=(YR-2000)//5; hg=np.zeros(len(TS))
    for k in np.unique(blk[s3]):
        m=s3&(blk==k); hg[m]=(GAP[m]>np.median(GAP[m])).astype(float)
    lrtest(s3,hg[s3],'high-gap indicator (open ocean M4.5-5)')
    print('  high-gap by 3h LT',[round(hg[s3&((LT//3).astype(int)==k)].mean(),3) for k in range(8)])
print('== LS3 magType carrier')
s=(NET=='us')&(MAG>=5.0-1e-9)&(MAG<5.5)&MAIN&(((YR>=2007)&(YR<=2013))|((YR>=2021)&(YR<=2023)))
u,c=np.unique(MTY[s],return_counts=True); print(dict(zip(u,c)))
for T in u[c>=100]: lrtest(s,(MTY[s]==T).astype(float),'magType '+T)
print('mwb by year', {int(y):int(((MTY=='mwb')&s&(YR==y)).sum()) for y in np.unique(YR[s])})
