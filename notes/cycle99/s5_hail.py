
import numpy as np, csv, io, zipfile, collections
z=zipfile.ZipFile('hail.zip'); nm=z.namelist()[0]; print(nm)
rows=list(csv.DictReader(io.TextIOWrapper(z.open(nm),encoding='latin-1')))
print('rows',len(rows),list(rows[0].keys())[:30])
g=collections.defaultdict(list)
for r in rows:
    y=int(r['yr'])
    if y>2023 or r['tz'] not in ('3','9'): continue
    try: hh,mm,_=map(int,r['time'].split(':')); la=float(r['slat']); lo=float(r['slon'])
    except: continue
    if la==0: continue
    t=hh*60+mm-(360 if r['tz']=='9' else 0)
    g[(r['date'],r['stf'],r['f1'])].append((y,t,la,lo))
def hav(la1,lo1,la2,lo2):
    la1,lo1,la2,lo2=map(np.radians,(la1,lo1,la2,lo2))
    a=np.sin((la2-la1)/2)**2+np.cos(la1)*np.cos(la2)*np.sin((lo2-lo1)/2)**2
    return 6371*2*np.arcsin(np.sqrt(np.clip(a,0,1)))
eras=[(1955,1985),(1986,1994),(1995,2023)]+[(y,y+4) for y in range(1955,2024,5)]
acc=collections.defaultdict(lambda: np.zeros(8))
for k,L in g.items():
    if len(L)<2: continue
    A=np.array(L); y=int(A[0,0]); t=A[:,1]; D=hav(A[:,2][:,None],A[:,3][:,None],A[:,2][None,:],A[:,3][None,:])
    iu=np.triu_indices(len(L),1); d=D[iu]; dt=np.abs(t[:,None]-t[None,:])[iu]
    f15=np.mean(dt<15); f30=np.mean((dt>=15)&(dt<30))
    near=d<16; far=(d>=16)&(d<30)
    v=np.array([np.sum(near&(dt<15)),near.sum()*f15,np.sum(near&(dt>=15)&(dt<30)),near.sum()*f30,
                np.sum(far&(dt<15)),far.sum()*f15,np.sum(near&(dt==0)&(d<0.5)),len(L)])
    for e in eras:
        if e[0]<=y<=e[1]: acc[e]+=v
for e in eras:
    a=acc[e]; core=a[0]/a[1]; ctl=a[2]/a[3]; far=a[4]/a[5]
    print(e,f'core(d<16,dt<15) {a[0]:.0f}/{a[1]:.1f}={core:.2f}  ctl(d<16,15-30) {a[2]:.0f}/{a[3]:.1f}={ctl:.2f}  far(16-30,dt<15) {far:.2f}  core/ctl {core/ctl:.2f}  exactdup {a[6]:.0f}  reports {a[7]:.0f}')
