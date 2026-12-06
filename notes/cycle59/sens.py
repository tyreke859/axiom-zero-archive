
exec(open('hinge_cov.py').read().split("for name,S in series.items():")[0])
S=series['MLO_thoning_1960_2025']; yy=S.index.values.astype(float); z=S.values; P=np.array([pdo[int(y)] for y in yy])
for lab,cov in [('raw PDO',P),('PDO lag1',np.array([pdo[int(y)-1] for y in yy])),('PDO 1960-2019 only',None)]:
    if cov is None:
        m=yy<=2019; y2=yy[m]; z2=z[m]; c2=P[m]-np.polyval(np.polyfit(y2,P[m],1),y2)
        _,b,_=rss(design(y2,c2,1985),z2); print(lab,'fixed-1985 slopes',round(b[1]*10,3),round((b[1]+b[-1])*10,3)); continue
    _,b,_=rss(design(yy,cov,1985),z); print(lab,'fixed-1985 slopes',round(b[1]*10,3),round((b[1]+b[-1])*10,3),'pdo coef',round(b[2],3))
print('mean annual PDO 1960-76 %.2f, 1977-98 %.2f, 1999-2025 %.2f'%(np.mean([pdo[y] for y in range(1960,1977)]),np.mean([pdo[y] for y in range(1977,1999)]),np.mean([pdo[y] for y in range(1999,2026)])))
B=series['BRW_thoning_1974_2025'].loc[1974:2020]; yy=B.index.values.astype(float); z=B.values
F,k=sup(yy,z,None,range(1980,2015)); r0,b0,res0=rss(design(yy,None),z); sd=np.std(res0)
Fs=np.array([sup(yy,design(yy,None)@b0+rng.normal(0,sd,len(z)),None,range(1980,2015))[0] for _ in range(1000)])
print('BRW 1974-2020 (before intake change): trend',round(b0[1]*10,3),'best break',k,'supF',round(F,2),'p',np.mean(Fs>=F))

