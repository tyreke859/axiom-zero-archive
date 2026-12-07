# Correlation scan: load every time-indexed series already in the archive (no downloads).
# Returns monthly and annual pandas Series (index: pandas Period). Counts summed, others averaged.
import numpy as np, pandas as pd, csv, json, collections, datetime as dt, sys
N='/workspace/axiom-zero/notes/'
sys.path.insert(0,N+'cycle84'); import load as L84   # reuse E122 loaders where possible

def _m(years,months,vals):
    idx=pd.PeriodIndex([pd.Period(year=int(y),month=int(m),freq='M') for y,m in zip(years,months)])
    s=pd.Series(np.asarray(vals,float),index=idx).groupby(level=0).mean().sort_index()
    return s.asfreq('M')  # explicit NaN for gaps

def gistemp_m():
    Y=[];M=[];V=[]
    for l in open(N+'cycle81/gis.txt').read().splitlines()[2:]:
        p=l.split(',')
        if not p[0].isdigit(): continue
        for m in range(1,13):
            if '*' not in p[m]: Y.append(int(p[0]));M.append(m);V.append(float(p[m]))
    return _m(Y,M,V)
def hadcrut_nh_a():
    r=[l.split(',') for l in open(N+'cycle63/hadcrut_nh.csv').read().splitlines()[1:]]
    return pd.Series([float(x[1]) for x in r],index=pd.PeriodIndex([pd.Period(int(x[0]),freq='Y') for x in r]))
def cet_m():
    d=collections.defaultdict(list)
    for l in open(N+'cycle63/cet_daily.txt').read().splitlines()[1:]:
        p=l.split()
        if len(p)==2:
            try: d[(int(p[0][:4]),int(p[0][5:7]))].append(float(p[1]))
            except: pass
    ks=[k for k in d if len(d[k])>=28]
    return _m([k[0] for k in ks],[k[1] for k in ks],[np.mean(d[k]) for k in ks])
def europe_m():
    Y=[];M=[];V=[]
    for l in open(N+'cycle64/europe-TAVG-Trend.txt'):
        if l.startswith('%') or not l.strip(): continue
        p=l.split()
        if p[2]!='NaN': Y.append(int(p[0]));M.append(int(p[1]));V.append(float(p[2]))
    return _m(Y,M,V)
def sunspot_m():
    Y=[];M=[];V=[]
    for l in open(N+'cycle82/SN_m_tot_V2.0_fetched20261206.csv'):
        p=l.split(';')
        if float(p[3])>=0: Y.append(int(p[0]));M.append(int(p[1]));V.append(float(p[3]))
    return _m(Y,M,V)
def ssarea_m():
    Y=[];M=[];V=[]
    for l in open(N+'cycle40/sunspot_area.txt').read().splitlines()[1:]:
        p=l.split()
        if len(p)==3 and float(p[2])>=0: Y.append(int(p[0]));M.append(int(p[1]));V.append(float(p[2]))
    return _m(Y,M,V)
def nino34_m():
    Y=[];M=[];V=[]
    for l in open(N+'cycle47/nino.txt').read().splitlines()[1:]:
        p=l.split()
        if len(p)>=10: Y.append(int(p[0]));M.append(int(p[1]));V.append(float(p[9]))
    return _m(Y,M,V)
def pdo_m():
    Y=[];M=[];V=[]
    for l in open(N+'cycle58/pdo.txt').read().splitlines()[2:]:
        p=l.split()
        if len(p)==13:
            for m in range(12):
                v=float(p[m+1])
                if v<90: Y.append(int(p[0]));M.append(m+1);V.append(v)
    return _m(Y,M,V)
def amo_m():
    Y=[];M=[];V=[]
    for l in open(N+'cycle77/amo.txt').read().splitlines()[1:]:
        p=l.split()
        if len(p)==13:
            for m in range(12):
                v=float(p[m+1])
                if v>-90: Y.append(int(p[0]));M.append(m+1);V.append(v)
    return _m(Y,M,V)
def aod_m():
    Y=[];M=[];V=[]
    for l in open(N+'cycle81/aod.txt'):
        p=l.split()
        try: t=float(p[0]); v=float(p[1])
        except: continue
        y=int(t); m=int(round((t-y)*12+0.5)); Y.append(y);M.append(min(max(m,1),12));V.append(v)
    return _m(Y,M,V)
def lod_m():
    e=np.load(N+'cycle43/eop.npz')
    s=pd.Series(e['lod'],index=pd.PeriodIndex([pd.Period(year=int(y),month=int(m),freq='M') for y,m in zip(e['yr'],e['mo'])]))
    g=s.groupby(level=0); s=g.mean()[g.size()>=25]; return s.sort_index().asfreq('M')
def co2_m():  # deseasonalized MLO level; growth rate derived below
    Y=[];M=[];V=[]
    for l in open(N+'cycle58/co2_mm_mlo.txt'):
        if l.startswith('#'): continue
        p=l.split()
        if len(p)>=5 and float(p[4])>0: Y.append(int(p[0]));M.append(int(p[1]));V.append(float(p[4]))
    return _m(Y,M,V)
def co2growth_m():
    s=co2_m(); return (s-s.shift(12)).dropna().asfreq('M')   # 12-month difference (ppm/yr), centred at month t-6 nominally
def gmsl_m():
    df=pd.read_csv(N+'cycle48/slr_sla_gbl_free_all_66.csv',comment='#')
    t=df.iloc[:,0].values; v=df.iloc[:,1:].mean(axis=1,skipna=True).values
    y=t.astype(int); m=np.clip((((t-y)*12)//1+1).astype(int),1,12)
    return _m(y,m,v)
def births_m():
    a=pd.read_csv(N+'cycle42/US_births_1994-2003_CDC_NCHS.csv'); b=pd.read_csv(N+'cycle42/US_births_2000-2014_SSA.csv')
    a=a[a.year<2000]; d=pd.concat([a,b])
    g=d.groupby(['year','month']).births.sum().reset_index()
    # births per day in month (removes month-length effect)
    days=pd.PeriodIndex([pd.Period(year=y,month=m,freq='M') for y,m in zip(g.year,g.month)]).days_in_month
    return _m(g.year,g.month,g.births.values/days)
def q55_m():
    t=[r['time'] for r in csv.DictReader(open(N+'cycle57/usgs_m55_1973_2025.csv')) if r['type']=='earthquake' and float(r['mag'])>=5.5]
    c=collections.Counter((int(x[:4]),int(x[5:7])) for x in t)
    idx=pd.period_range('1973-01','2025-12',freq='M')
    return pd.Series([c.get((p.year,p.month),0) for p in idx],index=idx,dtype=float)
def q7decl_m():
    rows=[r for r in csv.DictReader(open(N+'cycle83/usgs_m7_1900_2026.csv')) if r['type']=='earthquake']
    t=np.array([dt.datetime.fromisoformat(r['time'].replace('Z','+00:00')).timestamp() for r in rows]); Mg=np.array([float(r['mag']) for r in rows])
    o=np.argsort(t); keep=np.load(N+'cycle83/keepAS.npy'); sel=keep&(Mg[o]>=7.0)
    ts=[dt.datetime.fromtimestamp(x,dt.timezone.utc) for x in t[o][sel]]
    c=collections.Counter((x.year,x.month) for x in ts); idx=pd.period_range('1900-01','2025-12',freq='M')
    return pd.Series([c.get((p.year,p.month),0) for p in idx],index=idx,dtype=float)
def _ann(f):
    y,v=f(); return pd.Series(v,index=pd.PeriodIndex([pd.Period(int(k),freq='Y') for k in y]))
def co2amp_a():
    d=pd.read_csv(N+'cycle58/amp.csv'); return pd.Series(d.A.values,index=pd.PeriodIndex([pd.Period(int(k),freq='Y') for k in d.year]))

# name: (monthly loader or None, annual loader or None, kind, source, note)
SERIES={
 'GISTEMP':      (gistemp_m,None,'mean','E (cycle81) gis.txt','NASA GISTEMP v4 global land-ocean anomaly'),
 'HadCRUT_NH':   (None,hadcrut_nh_a,'mean','cycle63 hadcrut_nh.csv','HadCRUT5 NH annual anomaly'),
 'CET':          (cet_m,None,'mean','cycle63 cet_daily.txt','Hadley Central England daily mean T'),
 'Europe_BEST':  (europe_m,None,'mean','cycle64 europe-TAVG-Trend.txt','Berkeley Earth Europe land anomaly'),
 'Sunspot':      (sunspot_m,None,'mean','cycle82 SN_m_tot_V2.0','SILSO monthly sunspot number v2'),
 'SunspotArea':  (ssarea_m,None,'mean','cycle40 sunspot_area.txt','monthly total sunspot area (MSFC/RGO)'),
 'Nino34':       (nino34_m,None,'mean','cycle47 nino.txt','Nino3.4 SST anomaly (ERSST)'),
 'PDO':          (pdo_m,None,'mean','cycle58 pdo.txt','ERSST PDO index'),
 'AMO':          (amo_m,None,'mean','cycle77 amo.txt','Kaplan AMO unsmoothed'),
 'VolcAOD':      (aod_m,None,'mean','cycle81 aod.txt','GISS stratospheric aerosol optical depth 550nm (global)'),
 'LOD':          (lod_m,None,'mean','cycle43 eop.npz (eopc04)','IERS excess length of day, ms'),
 'CO2growth':    (co2growth_m,None,'mean','cycle58 co2_mm_mlo.txt','MLO deseasonalized CO2, 12-month difference (ppm/yr)'),
 'GMSL':         (gmsl_m,None,'mean','cycle48 slr_sla_gbl_free_all_66.csv','NOAA altimetry global mean sea level (missions averaged)'),
 'USBirths':     (births_m,None,'mean','cycle42 US_births CDC+SSA','US births per day, monthly'),
 'Quakes_M5.5':  (q55_m,None,'sum','cycle57 usgs_m55_1973_2025.csv','USGS M>=5.5 counts, not declustered'),
 'Quakes_M7decl':(q7decl_m,None,'sum','cycle83 usgs_m7 + keepAS.npy','USGS M>=7 counts, E121 declustered'),
 'SeaIce_Sep':   (None,lambda:_ann(L84.seaice),'mean','cycle51 N_09_v4.0.csv','NSIDC September Arctic extent'),
 'AtlStorms':    (None,lambda:_ann(L84.storms),'sum','cycle77 storms2.json','HURDAT2 Atlantic storms lasting >2 d per year'),
 'CO2amp':       (None,co2amp_a,'mean','cycle58 amp.csv','MLO seasonal-cycle amplitude (E-cycle58 derived)'),
}
def annual_from_monthly(s,kind):
    g=s.dropna().groupby(s.dropna().index.year); ok=g.size()==12
    a=(g.sum() if kind=='sum' else g.mean())[ok]
    return pd.Series(a.values,index=pd.PeriodIndex([pd.Period(int(y),freq='Y') for y in a.index]))
def load():
    M={};A={}
    for k,(fm,fa,kind,src,note) in SERIES.items():
        if fm: M[k]=fm(); A[k]=annual_from_monthly(M[k],kind)
        else: A[k]=fa()
    return M,A
if __name__=='__main__':
    M,A=load()
    for k in SERIES:
        a=A[k]; s=M.get(k)
        print(f"{k:14s} A {a.index[0]}-{a.index[-1]} n={len(a)} gaps={a.index[-1].year-a.index[0].year+1-len(a)}", f"| M {s.first_valid_index()}-{s.last_valid_index()} n={s.notna().sum()} nan={s.isna().sum()}" if s is not None else '')
