
import numpy as np
z=np.load('../cycle97/groups.npz',allow_pickle=True); R=z['R']; ep=z['ep']
rng=np.random.default_rng(9803)
t=R[:,0]; day=np.floor(t).astype(int); lon=R[:,2]; lat=R[:,3]; cmd=R[:,4]; area=R[:,1]
first=np.r_[True,ep[1:]!=ep[:-1]]; fi=np.where(first)[0]; last=np.r_[ep[1:]!=ep[:-1],True]; li=np.where(last)[0]
nep=ep.max()+1; fday=np.zeros(nep,int); fday[ep[fi]]=day[fi]; lday=np.zeros(nep,int); lday[ep[li]]=day[li]
llon=np.zeros(nep); llat=np.zeros(nep); llon[ep[li]]=lon[li]; llat[ep[li]]=lat[li]
yr=1874+day/365.25
def gc(l1,b1,l2,b2):
    l1,b1,l2,b2=map(np.radians,(l1,b1,l2,b2))
    c=np.sin(b1)*np.sin(b2)+np.cos(b1)*np.cos(b2)*np.cos(l1-l2)
    return np.degrees(np.arccos(np.clip(c,-1,1)))
order=np.argsort(day,kind='stable'); ds=day[order]
lo_ord=np.argsort(lday); lds=lday[lo_ord]
def analyse(lbl,ymask):
    E=fi[(np.abs(cmd[fi])<=60)&ymask[fi]]
    res={'shell':[0,0,0.0],'far':[0,0,0.0]}
    for i in E:
        a=np.searchsorted(ds,day[i]); b=np.searchsorted(ds,day[i],side='right'); r=order[a:b]
        r=r[(ep[r]!=ep[i])&(fday[ep[r]]<day[i])]
        dmin=gc(lon[i],lat[i],lon[r],lat[r]).min() if len(r) else 999
        cls='shell' if 6<=dmin<10 else ('far' if dmin>=20 else None)
        if cls is None: continue
        a=np.searchsorted(lds,day[i]-60); b=np.searchsorted(lds,day[i]-1,side='right'); dec=lo_ord[a:b]
        dec=dec[dec!=ep[i]]
        hit=len(dec)>0 and gc(lon[i],lat[i],llon[dec],llat[dec]).min()<5
        # null: CMD redrawn (same date & latitude), 50 draws
        if len(dec): 
            cn=rng.uniform(-60,60,50); ln=lon[i]+(cn-cmd[i])
            nh=np.mean(gc(ln[:,None],lat[i],llon[dec][None,:],llat[dec][None,:]).min(1)<5)
        else: nh=0.0
        res[cls][0]+=1; res[cls][1]+=hit; res[cls][2]+=nh
    fs=res['shell'][1]/res['shell'][0]; ff=res['far'][1]/res['far'][0]
    print(lbl,'shell n',res['shell'][0],'frac',round(fs,3),'null',round(res['shell'][2]/res['shell'][0],3),'| far n',res['far'][0],'frac',round(ff,3),'null',round(res['far'][2]/res['far'][0],3),'| ratio shell/far',round(fs/ff,2))
analyse('RGO 1874-1976',yr<1977)
analyse('NOAA 1977-2016',yr>=1977)
