import numpy as np, pandas as pd
N='/workspace/axiom-zero/notes/'
o=pd.read_csv(N+'cycle94/omi.1x.txt',sep=r'\s+',header=None,names=['y','m','d','pc1','pc2','amp'])
o['dn']=(pd.to_datetime(dict(year=o.y,month=o.m,day=o.d))-pd.Timestamp('1900-01-01')).dt.days
oc=np.floor((np.arctan2(o.pc2,o.pc1)+np.pi)/(np.pi/4)).astype(int).clip(0,7)+1
st=dict(zip(o.dn,np.where(o.amp>=1,oc,0)))
ENH={1,2,3}  # top-3 EP-enhancing states in s1.out (3:1.72, 1:1.47, 2:1.09)
def hav(la1,lo1,la2,lo2):
    la1,lo1,la2,lo2=map(np.radians,(la1,lo1,la2,lo2))
    a=np.sin((la2-la1)/2)**2+np.cos(la1)*np.cos(la2)*np.sin((lo2-lo1)/2)**2
    return 2*6371*np.arcsin(np.sqrt(a))
rng=np.random.default_rng(9403)
def count(df,t):
    e=o_=0
    for y,g in df.groupby('yr'):
        idx=g.index.values; tt=t[idx]; la=g.lat.values; lo=g.lon.values
        dt=tt[None,:]-tt[:,None]; dd=hav(la[:,None],lo[:,None],la[None,:],lo[None,:])
        i,j=np.where((dt>0)&(dt<3)&(dd<1500))
        for a in i:
            s=st.get(int(np.floor(tt[a])),-1)
            if s in ENH: e+=1
            else: o_+=1
    return e,o_
for nm,f in [('NA',N+'cycle92/na_gen.csv'),('EP',N+'cycle92/ep_gen.csv')]:
    df=pd.read_csv(f)
    if nm=='EP': df=df[df.lon>-140]
    df=df[(df.yr>=1991)&(df.yr<=2025)].reset_index(drop=True)
    t=df.d.values.copy(); oe,oo=count(df,t)
    sims=[]
    for _ in range(2000):
        tp=t.copy()
        for y,g in df.groupby('yr'): tp[g.index.values]=rng.permutation(t[g.index.values])
        sims.append(count(df,tp))
    sims=np.array(sims); m=sims.mean(0)
    print(f'{nm} n={len(df)}: ENH pairs {oe}/{m[0]:.1f}={oe/m[0]:.2f}  other {oo}/{m[1]:.1f}={oo/m[1]:.2f}  diff {oe/m[0]-oo/m[1]:+.2f}',flush=True)
