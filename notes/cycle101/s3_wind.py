# cycle101: P1 (edge), P2 (sub-event position), P3 (masking timescale) on ComCat; LS-B hail order
import csv, glob, numpy as np, datetime as dtm, sys, zipfile, io, collections
D='/workspace/axiom-zero/notes/cycle100/'
def load(pat, net=None):
    T=[];LA=[];LO=[];M=[];N=[];Z=[];ID=[]
    for f in sorted(glob.glob(D+pat)):
        for r in csv.DictReader(open(f)):
            if r['type']!='earthquake' or not r['mag']: continue
            if net and r['net']!=net: continue
            T.append(dtm.datetime.strptime(r['time'],'%Y-%m-%dT%H:%M:%S.%fZ').replace(tzinfo=dtm.timezone.utc).timestamp())
            LA.append(float(r['latitude']));LO.append(float(r['longitude']));M.append(float(r['mag']));N.append(r['net']);Z.append(float(r['depth'] or 'nan'));ID.append(r['time'][:19])
    o=np.argsort(T,kind='stable'); A=lambda x: np.array(x)[o]
    return dict(t=A(T),la=A(LA),lo=A(LO),m=A(M),net=A(N),z=A(Z),id=A(ID))
def hav(la1,lo1,la2,lo2):
    la1,lo1,la2,lo2=map(np.radians,(la1,lo1,la2,lo2))
    a=np.sin((la2-la1)/2)**2+np.cos(la1)*np.cos(la2)*np.sin((lo2-lo1)/2)**2
    return 6371*2*np.arcsin(np.sqrt(np.clip(a,0,1)))
def pairs(E,tmax):
    t=E['t']; I=[];J=[]
    k=1
    while True:
        i=np.arange(len(t)-k); j=i+k; m=(t[j]-t[i])<tmax
        if not m.any(): break
        I.append(i[m]); J.append(j[m]); k+=1
    I=np.concatenate(I); J=np.concatenate(J)
    return I,J,t[J]-t[I],hav(E['la'][I],E['lo'][I],E['la'][J],E['lo'][J])
which=sys.argv[1]
if which=='P1':
    for lab,pat in [('1975-1999','old_*.csv'),('2000-2025','glob_*.csv')]:
        E=load(pat); I,J,dt,d=pairs(E,16); cr=E['net'][I]!=E['net'][J]
        h=np.histogram(d[cr],bins=np.arange(0,210,10))[0]
        print(lab,'cross dt<16 per 10 km 0-200:',list(h))
        if lab=='1975-1999': H=h.copy(); 
        else: H=H+h
        sh=cr&(d>=100)&(d<200); gi=np.isin(E['net'][I],['gcmt','iscgem'])|np.isin(E['net'][J],['gcmt','iscgem'])
        print(' shell pairs',sh.sum(),' involving gcmt/iscgem',(sh&gi).sum(), ' net combos',collections.Counter(tuple(sorted((a,b))) for a,b in zip(E['net'][I][sh],E['net'][J][sh])).most_common(6))
        print(' same-net dt<16 per 10 km 0-200:',list(np.histogram(d[~cr],bins=np.arange(0,210,10))[0]))
    print('POOLED cross:',list(H),' 60-100 total',H[6:10].sum(),' argmax 60-200 bin start',60+10*int(np.argmax(H[6:20])))
if which=='P2':
    for lab,pat in [('2000-2025','glob_*.csv'),('1975-1999','old_*.csv')]:
        E=load(pat); I,J,dt,d=pairs(E,64); same=(E['net'][I]==E['net'][J])&(d<100)
        mb=np.maximum(E['m'][I],E['m'][J]); L=10**(-3.22+0.69*mb); sel=same&(mb>=6.5)
        for a,b in [(0,8),(16,64)]:
            s=sel&(dt>=a)&(dt<b); dz=np.abs(E['z'][I]-E['z'][J])[s]
            print(lab,f'{a}-{b}s n={s.sum()} share d<=L {np.mean(d[s]<=L[s]):.2f}  median d/L {np.median(d[s]/L[s]):.2f}  median |dz| {np.nanmedian(dz):.1f} km  share smaller-first {np.mean(E["m"][I][s]<E["m"][J][s]):.2f}')
            if a==0:
                for k in np.where(s)[0]: print('   ',E['id'][I[k]],E['m'][I[k]],'->',E['m'][J[k]],f'dt {dt[k]:.1f} d {d[k]:.1f} L {L[k]:.0f} dz {abs(E["z"][I[k]]-E["z"][J[k]]):.0f}')
if which=='P3':
    bins=[0,8,16,32,64,128,256,512,1024,2048,3600]
    for lab,pat,net,cls in [('glob 2000-25','glob_*.csv',None,[(4.5,5.0),(5.0,6.0),(6.0,10)]),('glob 1975-99','old_*.csv',None,[(4.5,5.0),(5.0,6.0),(6.0,10)]),('ci 2000-25','ci_*.csv','ci',[(2.5,3.5),(3.5,4.5),(4.5,10)])]:
        E=load(pat,net); I,J,dt,d=pairs(E,3600); mi,mj=E['m'][I],E['m'][J]
        base=(E['net'][I]==E['net'][J])&(d<100)&(mi!=mj); mb=np.maximum(mi,mj)
        print('==',lab,'events',len(E['t']),'pairs<1h',len(I))
        for lo,hi in cls:
            row=[];Ts=None
            for a,b in zip(bins[:-1],bins[1:]):
                s=base&(mb>=lo)&(mb<hi)&(dt>=a)&(dt<b); n=s.sum(); sf=np.sum(mi[s]<mj[s]); sh=sf/n if n else np.nan
                row.append(f'{a}:{sf}/{n}={sh:.2f}')
                if Ts is None and n and sh<0.5: Ts=a
            print(f' Mbig {lo}-{hi}  T*={Ts}  ',' '.join(row))
if which=='LSB':
    z=zipfile.ZipFile('/workspace/axiom-zero/notes/cycle100/wind.zip'); nm=z.namelist()[0]
    g=collections.defaultdict(list)
    for r in csv.DictReader(io.TextIOWrapper(z.open(nm),encoding='latin-1')):
        y=int(r['yr'])
        if y<1996 or y>2023 or r['tz'] not in ('3','9'): continue
        try: hh,mm,_=map(int,r['time'].split(':')); la=float(r['slat']); lo=float(r['slon']); sz=float(r['mag'])
        except: continue
        if la==0: continue
        g[(r['date'],r['stf'],r['f1'])].append((hh*60+mm-(360 if r['tz']=='9' else 0),la,lo,sz))
    acc=collections.Counter()
    for L in g.values():
        if len(L)<2: continue
        A=np.array(L); iu=np.triu_indices(len(A),1)
        t=A[:,0]; dd=hav(A[:,1][:,None],A[:,2][:,None],A[:,1][None,:],A[:,2][None,:])[iu]
        dt=(t[None,:]-t[:,None])[iu]; si=A[:,3][iu[0]]; sj=A[:,3][iu[1]]
        # orient so dt>0: first=earlier
        first=np.where(dt>0,si,sj); second=np.where(dt>0,sj,si); adt=np.abs(dt)
        ok=(dd<16)&(adt>0)&(first!=second)
        for lab,a,b in [('0-15',0,15),('15-60',15,60)]:
            s=ok&(adt>a if a==0 else adt>=a)&(adt<b)
            acc[lab+'n']+=s.sum(); acc[lab+'sf']+=np.sum(first[s]<second[s])
    for lab in ['0-15','15-60']: print('wind 1996-2023',lab,'min: smaller-first',acc[lab+'sf'],'/',acc[lab+'n'],'=',round(acc[lab+'sf']/acc[lab+'n'],3))
