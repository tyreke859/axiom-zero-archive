#!/usr/bin/env python3
import glob,json,datetime,io
from collections import defaultdict
import numpy as np,pandas as pd
from scipy.signal import find_peaks,peak_prominences
from scipy.stats import spearmanr

R='/workspace/axiom-zero/'
O=R+'notes/cycle150/'

def cross(t,y,p,level,direction):
    i=p
    while 0<=i+direction<len(y):
        j=i+direction
        if not np.isfinite(y[j]):return np.nan,None
        if y[j]<=level:
            den=y[i]-y[j]
            f=(y[i]-level)/den if den>0 else 0.
            return float(t[i]+f*(t[j]-t[i])),j
        i=j
    return np.nan,None

def measure(t,y,p,base):
    A=y[p]-base
    if not np.isfinite(A) or A<=0:return None
    z=y-base
    r75,i=cross(t,z,p,.75*A,-1)
    if i is None:return None
    r25,j=cross(t,z,i,.25*A,-1)
    if j is None:return None
    d75,i2=cross(t,z,p,.75*A,+1)
    if i2 is None:return None
    d25,j2=cross(t,z,i2,.25*A,+1)
    if j2 is None:return None
    tr=r75-r25;td=d25-d75
    if tr<=0 or td<=0:return None
    return float(A),float(tr),float(td)

def continuous(t,y,years,distance,prominence,domain,series):
    rows=[]
    # Split at missing values and time discontinuities.
    good=np.isfinite(y)
    dt=np.diff(t)
    step=np.median(dt) if len(dt) else 1
    cuts=[0]
    for i in range(1,len(t)):
        if good[i]!=good[i-1] or dt[i-1]>1.5*step:
            cuts.append(i)
    cuts.append(len(t))
    for a,b in zip(cuts[:-1],cuts[1:]):
        if b-a<5 or not good[a]:continue
        tt=t[a:b];yy=y[a:b];yr=years[a:b]
        pk,_=find_peaks(yy,distance=distance)
        if len(pk)==0:continue
        pr,_,_=peak_prominences(yy,pk)
        for p,prom in zip(pk,pr):
            if prom<prominence:continue
            m=measure(tt,yy,int(p),float(yy[p]-prom))
            if m:
                rows.append((*m,int(yr[p]),domain,series))
    return rows

def cyclones():
    cols=['SID','SEASON','BASIN','ISO_TIME','NATURE','LAT','TRACK_TYPE','USA_WIND']
    d=pd.read_csv(R+'notes/cycle89/ib80.csv',usecols=cols,skiprows=[1],low_memory=False,dtype={'SID':str})
    d=d[d.TRACK_TYPE.eq('main')].copy()
    d['USA_WIND']=pd.to_numeric(d.USA_WIND,errors='coerce')
    d['SEASON']=pd.to_numeric(d.SEASON,errors='coerce')
    d['time']=pd.to_datetime(d.ISO_TIME)
    d=d[(d.time.dt.hour%6==0)&(d.time.dt.minute==0)&(d.SEASON>=1980)].dropna(subset=['USA_WIND'])
    d=d.sort_values(['SID','time']).drop_duplicates(['SID','time'])
    rows=[];total=0
    for sid,g in d.groupby('SID',sort=False):
        total+=1
        y=g.USA_WIND.to_numpy(float)
        if len(y)<5:continue
        t=(g.time-g.time.iloc[0]).dt.total_seconds().to_numpy()/86400
        # insert gaps as missing values
        tt=[t[0]];yy=[y[0]]
        for i in range(1,len(t)):
            if t[i]-t[i-1]>.26:
                tt.append((t[i]+t[i-1])/2);yy.append(np.nan)
            tt.append(t[i]);yy.append(y[i])
        tt=np.array(tt);yy=np.array(yy)
        if np.nanmax(yy)<34:continue
        p=int(np.nanargmax(yy))
        m=measure(tt,yy,p,15.)
        if m:
            rows.append((*m,int(g.SEASON.iloc[0]),'cyclones',str(g.BASIN.iloc[p])))
    print('cyclone storms',total,'measured',len(rows),flush=True)
    return rows

def rivers():
    rows=[]
    for p in sorted(glob.glob(R+'notes/cycle139/usgs/*.rdb')):
        txt=''.join(l for l in open(p) if not l.startswith('#'))
        d=pd.read_csv(io.StringIO(txt),sep='\t',skiprows=[1],dtype=str)
        cols=[c for c in d.columns if '_00060_' in c and not c.endswith('_cd')]
        # Use discharge column with most observations to avoid mixing measures.
        col=max(cols,key=lambda c:d[c].notna().sum())
        dates=pd.to_datetime(d['datetime'])
        y=pd.Series(pd.to_numeric(d[col],errors='coerce').to_numpy(),index=dates)
        y=y[~y.index.duplicated()].asfreq('D')
        med=np.nanmedian(y);hi=np.nanquantile(y,.95)
        prom=max(.5*(hi-med),.1)
        site=p.split('/')[-1].split('.')[0]
        rr=continuous(np.arange(len(y),dtype=float),y.to_numpy(),y.index.year.to_numpy(),5,prom,'rivers',site)
        print('river',site,col,'prominence',prom,'events',len(rr),flush=True)
        rows+=rr
    return rows

def geomag():
    ts=[];ys=[];yrs=[]
    base=datetime.datetime(1963,1,1)
    for fn in sorted(glob.glob(R+'notes/cycle139/omni/omni2_*.dat')):
        for line in open(fn):
            p=line.split()
            if len(p)<50:continue
            yr,doy,hr=map(int,p[:3])
            dt=datetime.datetime(yr,1,1)+datetime.timedelta(days=doy-1,hours=hr)
            ts.append((dt-base).total_seconds()/86400)
            v=int(p[40]);ys.append(np.nan if v==99999 else -float(v));yrs.append(yr)
    rr=continuous(np.array(ts),np.array(ys),np.array(yrs),2,50,'geomagnetic','Dst')
    print('geomagnetic',len(rr),flush=True)
    return rr

def sunspots():
    rows=[]
    groups=defaultdict(list)
    for fn in sorted(glob.glob(R+'notes/cycle97/g*.txt')):
        yr=int(fn.split('/g')[-1][:4])
        for ln in open(fn):
            ln=ln.rstrip('\r\n')
            if len(ln)<60:continue
            try:
                y=int(ln[0:4]);mo=int(ln[4:6]);day=float(ln[6:12]);gid=ln[12:20].strip()
                t=ln[20:].split()[-9:]
                area=float(t[3]);cmd=float(t[8])
                if gid.strip('0')=='':continue
                dt=(datetime.date(y,mo,1)-datetime.date(1874,1,1)).days+day-1
                groups[(gid,'RGO' if y<1977 else 'USAF')].append((dt,area,cmd,y))
            except Exception:continue
    episodes=[]
    for (gid,era),g in groups.items():
        g=sorted(g)
        cur=[g[0]]
        for a in g[1:]:
            if a[0]-cur[-1][0]>30:
                episodes.append((era,cur));cur=[a]
            else:cur.append(a)
        episodes.append((era,cur))
    for era,g in episodes:
        if len(g)<3:continue
        t=np.array([a[0] for a in g]);y=np.array([a[1] for a in g])
        # Require observed birth and disappearance near the visible disk.
        if abs(g[0][2])>60 or abs(g[-1][2])>70:continue
        if np.max(y)<100:continue
        if np.any(np.diff(t)>2.1):continue
        tt=np.r_[t[0]-1,t,t[-1]+1]
        yy=np.r_[0.,y,0.]
        p=int(np.argmax(yy))
        m=measure(tt,yy,p,0.)
        if m:rows.append((*m,int(g[p-1][3]),'sunspots',era))
    print('sunspots',len(episodes),'episodes',len(rows),'measured',flush=True)
    return rows

def stats(g):
    out={'n':int(len(g))}
    if len(g)<10:return out
    for name in ['rise','decay']:
        rho=float(spearmanr(g.A,g[name]).statistic)
        slope=float(np.polyfit(np.log(g.A),np.log(g[name]),1)[0])
        out[name+'_rho']=rho;out[name+'_slope']=slope
        out[name+'_median']=float(g[name].median())
    out['ratio_rho']=float(spearmanr(g.A,np.log(g.rise/g.decay)).statistic)
    return out

def normalize_rivers(d):
    d=d.copy()
    mask=d.domain.eq('rivers')
    for c in ['A','rise','decay']:
        d.loc[mask,c]=d.loc[mask,c]/d.loc[mask].groupby('series')[c].transform('median')
    return d

def main():
    rows=cyclones()+rivers()+geomag()+sunspots()
    d=pd.DataFrame(rows,columns=['A','rise','decay','year','domain','series'])
    d.to_csv(O+'pulses.csv.gz',index=False)
    d=normalize_rivers(d)
    result={}
    rng=np.random.default_rng(150)
    for dom,g in d.groupby('domain'):
        out=stats(g)
        mid=g.year.median()
        out['early']=stats(g[g.year<=mid]);out['late']=stats(g[g.year>mid])
        out['years']=[int(g.year.min()),int(g.year.max())]
        out['series']={str(s):stats(h) for s,h in g.groupby('series')}
        boots=[]
        # Year-block bootstrap preserves dependence among events in the same year.
        years=g.year.unique()
        idx={y:np.flatnonzero(g.year.to_numpy()==y) for y in years}
        for _ in range(200):
            take=np.concatenate([idx[y] for y in rng.choice(years,len(years),replace=True)])
            h=g.iloc[take]
            boots.append([spearmanr(h.A,h.rise).statistic,np.polyfit(np.log(h.A),np.log(h.rise),1)[0],
                          spearmanr(h.A,h.decay).statistic,np.polyfit(np.log(h.A),np.log(h.decay),1)[0]])
        out['bootstrap95']=dict(zip(['rise_rho','rise_slope','decay_rho','decay_slope'],np.nanquantile(boots,[.025,.975],axis=0).T.tolist()))
        q=pd.qcut(g.A.rank(method='first'),4,labels=False)
        out['quartiles']=[{'A':float(g.A[q==i].median()),'rise':float(g.rise[q==i].median()),'decay':float(g.decay[q==i].median())} for i in range(4)]
        result[dom]=out
        print(dom,json.dumps({k:v for k,v in out.items() if k!='series'}),flush=True)
    json.dump(result,open(O+'pulses.json','w'),indent=2)

if __name__=='__main__':main()
