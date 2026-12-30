import pandas as pd, numpy as np, ephem, math
d=pd.read_csv('aurora_transformed.csv',low_memory=False)
d['t']=pd.to_datetime(d.time_start,utc=True,errors='coerce')
d=d[d.t.notna() & d.st_y.notna() & d.st_x.notna()].copy()
out=[]
for t,la,lo in zip(d.t,d.st_y,d.st_x):
    o=ephem.Observer(); o.lat=str(la); o.lon=str(lo); o.date=t.tz_convert(None).to_pydatetime(); o.pressure=0
    m=ephem.Moon(o); s=ephem.Sun(o)
    out.append((math.degrees(m.alt), math.degrees(s.alt), m.phase, float(ephem.localtime(o.date).hour)))
    # local solar time
A=np.array(out)
d['moon_alt']=A[:,0]; d['sun_alt']=A[:,1]; d['moon_illum']=A[:,2]
# lunar phase angle via elongation approx: use phase fraction from synodic
NM0=pd.Timestamp('2000-01-06 18:14',tz='UTC'); SYN=29.530588853
d['lphase']=(((d.t-NM0).dt.total_seconds()/86400)/SYN)%1.0
d['lst_h']=((d.t.dt.hour+d.t.dt.minute/60)+d.st_x/15)%24
d.to_csv('aurora_moon.csv',index=False)
print(len(d), d.see_aurora.value_counts().to_dict())
