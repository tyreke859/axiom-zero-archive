import csv,glob,numpy as np,datetime as dt
R=[]
for f in sorted(glob.glob('/workspace/axiom-zero/notes/cycle100/glob_*.csv')):
    for r in csv.DictReader(open(f)):
        if r['type']!='earthquake' or not r['mag']: continue
        t=dt.datetime.strptime(r['time'][:19],'%Y-%m-%dT%H:%M:%S').replace(tzinfo=dt.timezone.utc)
        R.append((t.timestamp(),float(r['latitude']),float(r['longitude']),float(r['mag']),r['magType'].lower(),r['net'],t))
R.sort(key=lambda x:x[0])
TS=np.array([x[0] for x in R]); LAT=np.array([x[1] for x in R]); LON=np.array([x[2] for x in R]); MAG=np.array([x[3] for x in R])
MT=[x[4] for x in R]; NET=np.array([x[5] for x in R]); TT=[x[6] for x in R]
# Gardner-Knopoff (same windows as cycle57/phase.py), all events
J=TS/86400.0; LA=np.radians(LAT); LO=np.radians(LON)
o=np.argsort(-MAG,kind='stable'); flag=np.zeros(len(MAG),bool)
def dist(i,idx):
    c=np.sin(LA[i])*np.sin(LA[idx])+np.cos(LA[i])*np.cos(LA[idx])*np.cos(LO[idx]-LO[i])
    return 6371*np.arccos(np.clip(c,-1,1))
for i in o:
    if flag[i]: continue
    m=MAG[i]; L=10**(0.1238*m+0.983); T=10**(0.032*m+2.7389) if m>=6.5 else 10**(0.5409*m-0.547)
    a=np.searchsorted(J,J[i]); b=np.searchsorted(J,J[i]+T)
    idx=np.arange(a,b); idx=idx[(idx!=i)&(MAG[idx]<=m)]
    if len(idx): flag[idx[dist(i,idx)<=L]]=True
MAIN=~flag
