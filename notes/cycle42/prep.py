
import numpy as np, pandas as pd, ephem, datetime as dt, json
a=pd.read_csv('US_births_1994-2003_CDC_NCHS.csv'); b=pd.read_csv('US_births_2000-2014_SSA.csv')
d=pd.concat([a,b[b.year>=2004]]).reset_index(drop=True)
d['date']=pd.to_datetime(dict(year=d.year,month=d.month,day=d.date_of_month))
# overlap check
m=a.merge(b,on=['year','month','date_of_month']); print('overlap days',len(m),'SSA/CDC ratio mean',(m.births_y/m.births_x).mean().round(4),'corr',np.corrcoef(np.log(m.births_x),np.log(m.births_y))[0,1].round(4))
# lunar phase at 17:00 UT (~noon Eastern)
ph=[];fm=[]
for t in d.date:
    e=ephem.Date(dt.datetime(t.year,t.month,t.day,17))
    pn=ephem.previous_new_moon(e); nn=ephem.next_new_moon(e)
    ph.append((e-pn)/(nn-pn))
    # full moon instant falls within this calendar day (UT-5)
    f=ephem.next_full_moon(ephem.Date(dt.datetime(t.year,t.month,t.day,5)))
    fm.append(f < ephem.Date(dt.datetime(t.year,t.month,t.day,5))+1)
d['phase']=ph; d['fullday']=fm
# holidays: drop windows
def hol(t):
    md=(t.month,t.day)
    fixed={(1,1),(1,2),(7,4),(7,3),(7,5),(12,24),(12,25),(12,26),(12,31),(12,30),(11,11)}
    if md in fixed: return True
    wd=t.weekday()
    if t.month==5 and wd==0 and t.day>24: return True  # Memorial
    if t.month==5 and wd==1 and t.day>25: return True
    if t.month==9 and wd==0 and t.day<=7: return True  # Labor
    if t.month==9 and wd==1 and 2<=t.day<=8: return True
    if t.month==11 and wd in (3,4) and 22<=t.day-(wd-3)<=28: return True # Thanksgiving Thu/Fri
    if t.month==1 and wd==0 and 15<=t.day<=21: return True
    if t.month==2 and wd==0 and 15<=t.day<=21: return True
    return False
d['hol']=[hol(t) for t in d.date]
d['d13']=(d.date_of_month==13)
d['y']=np.log(d.births)
d.to_pickle('births.pkl')
print(len(d),'days', d.hol.sum(),'holiday-window days dropped', d.fullday.sum(),'full-moon days')
