# Cycle 84: load archived annual series from earlier cycles (no new downloads)
import numpy as np, csv, json, collections, datetime as dt
N='/workspace/axiom-zero/notes/'
def gistemp():
    y=[];v=[]
    for l in open(N+'cycle81/gis.txt').read().splitlines()[2:]:
        p=l.split(',')
        if p[0].isdigit() and '*' not in p[13]: y.append(int(p[0])); v.append(float(p[13]))
    return np.array(y),np.array(v)
def sunspot():
    d=collections.defaultdict(list)
    for l in open(N+'cycle82/SN_m_tot_V2.0_fetched20261206.csv'):
        p=l.split(';'); yy=int(p[0]); s=float(p[3])
        if s>=0: d[yy].append(s)
    ys=[k for k in sorted(d) if len(d[k])==12]
    return np.array(ys),np.array([np.mean(d[k]) for k in ys])
def nino():
    d=collections.defaultdict(list)
    for l in open(N+'cycle47/nino.txt').read().splitlines()[1:]:
        p=l.split()
        if len(p)>=10: d[int(p[0])].append(float(p[9]))
    ys=[k for k in sorted(d) if len(d[k])==12]
    return np.array(ys),np.array([np.mean(d[k]) for k in ys])
def seaice():
    y=[];v=[]
    for r in csv.reader(open(N+'cycle51/N_09_v4.0.csv')):
        try: yy=int(r[0]); e=float(r[4])
        except: continue
        if e>0: y.append(yy); v.append(e)
    return np.array(y),np.array(v)
def storms():
    s=json.load(open(N+'cycle77/storms2.json'))
    c=collections.Counter(x['yr'] for x in s if x['dur']>2)  # >2 d storms (E115-E116 robust subset)
    ys=np.arange(1851,2026); return ys,np.array([c.get(k,0) for k in ys],float)
def lod():
    e=np.load(N+'cycle43/eop.npz'); d=collections.defaultdict(list)
    for yy,l in zip(e['yr'],e['lod']): d[int(yy)].append(l)
    ys=[k for k in sorted(d) if len(d[k])>=360]
    return np.array(ys),np.array([np.mean(d[k]) for k in ys])
def cet():
    d=collections.defaultdict(list)
    for l in open(N+'cycle63/cet_daily.txt').read().splitlines()[1:]:
        p=l.split()
        if len(p)==2: 
            try: d[int(p[0][:4])].append(float(p[1]))
            except: pass
    ys=[k for k in sorted(d) if len(d[k])>=365]
    return np.array(ys),np.array([np.mean(d[k]) for k in ys])
def quakes(mmin=7.0):
    rows=[r for r in csv.DictReader(open(N+'cycle83/usgs_m7_1900_2026.csv')) if r['type']=='earthquake']
    t=np.array([dt.datetime.fromisoformat(r['time'].replace('Z','+00:00')).timestamp()/86400 for r in rows])
    M=np.array([float(r['mag']) for r in rows]); o=np.argsort(t); M=M[o]
    T0=dt.datetime(1900,1,1,tzinfo=dt.timezone.utc).timestamp()/86400; yr=1900+(t[o]-T0)/365.2425
    keep=np.load(N+'cycle83/keepAS.npy')  # E121 declustering (3 yr / 1000 km)
    sel=keep&(M>=mmin); ys=np.arange(1900,2026)
    return ys,np.histogram(yr[sel],bins=np.arange(1900,2027))[0].astype(float)
ALL={'GISTEMP':gistemp,'CET':cet,'Sunspot':sunspot,'Nino34':nino,'SeaIce_Sep':seaice,'AtlStorms>2d':storms,'LOD':lod,'Quakes_M7_decl':quakes}
if __name__=='__main__':
    for k,f in ALL.items():
        y,v=f(); print(k,y[0],y[-1],len(y),round(v.mean(),3),round(v.std(),3))
