
exec(open('amv.py').read().split("print('AMO ASO")[0])
for k,lo in (('HU_VK11adj',1900),('long_all',1878),('long_HU',1878)):
    yrs=np.arange(lo,2023); y=ser(k,yrs); t=(yrs-yrs.mean())/100
    print(k,lo,' '.join(f'bl{bl}: p {mbb_p(y,t,B=3000,bl=bl)[1]:.3f}' for bl in (5,10,30,40)))
# long hurricanes by peak intensity: era means
eras=((1878,1899),(1900,1943),(1944,1965),(1966,1989),(1990,2004),(2005,2025))
for nm,f in (('HU 64-79',lambda s:s['dur']>2 and 64<=s['vmax']<80),('HU 80-95',lambda s:s['dur']>2 and 80<=s['vmax']<96),('MH>=96',lambda s:s['dur']>2 and s['vmax']>=96),('TS 34-49',lambda s:s['dur']>2 and s['vmax']<50),('TS 50-63',lambda s:s['dur']>2 and 50<=s['vmax']<64)):
    print(f'{nm:9s}',' '.join(f"{np.mean([sum(1 for s in S if s['yr']==y and f(s)) for y in range(a,b+1)]):5.2f}" for a,b in eras))
