
# H30.1: split >2-day storms by peak intensity and subtropical status; era means and trends
import numpy as np, datetime as dt
from scipy import stats
L=open('hurdat2.txt').read().splitlines()
S=[];i=0
while i<len(L):
    h=[x.strip() for x in L[i].split(',')]; n=int(h[2]); recs=[]
    for r in L[i+1:i+1+n]:
        f=[x.strip() for x in r.split(',')]
        recs.append((f[0],f[1],f[3],int(f[6]),f[4],f[5]))
    i+=1+n
    syn=[r for r in recs if r[1] in('0000','0600','1200','1800')]
    ts=[r for r in syn if r[2] in('TS','HU','SS') and r[3]>=34]
    if not ts: continue
    yr=int(h[0][-4:]); dur=len(ts)*0.25
    vmax=max(r[3] for r in recs)
    tropTS=[r for r in ts if r[2] in('TS','HU')]
    ss_any=any(r[2]=='SS' for r in ts)
    ss_only=len(tropTS)==0                 # never tropical at >=34 kt
    tropdur=len(tropTS)*0.25               # duration at tropical TS/HU status only
    S.append(dict(yr=yr,dur=dur,tropdur=tropdur,vmax=vmax,hu=any(r[2]=='HU' for r in recs),ss_any=ss_any,ss_only=ss_only,name=h[1]))
def santer(y,x):
    b,a=np.polyfit(x,y,1); r=y-(a+b*x); n=len(y)
    r1=np.corrcoef(r[:-1],r[1:])[0,1]; ne=n*(1-r1)/(1+r1)
    se=np.sqrt(np.sum(r**2)/(ne-2))/np.sqrt(np.sum((x-x.mean())**2))
    return b*100,2*stats.t.sf(abs(b/se),ne-2)
cats={
 'long_all':lambda s:s['dur']>2,
 'long_TSonly(vmax<64)':lambda s:s['dur']>2 and s['vmax']<64,
 'long_HU(vmax>=64)':lambda s:s['dur']>2 and s['vmax']>=64,
 'long_ss_any':lambda s:s['dur']>2 and s['ss_any'],
 'long_ss_only':lambda s:s['dur']>2 and s['ss_only'],
 'long_tropdur>2':lambda s:s['tropdur']>2,
 'long_trop>2_TSonly':lambda s:s['tropdur']>2 and s['vmax']<64,
 'short_all':lambda s:s['dur']<=2,
 'short_ss_any':lambda s:s['dur']<=2 and s['ss_any'],
}
eras=((1878,1899),(1900,1943),(1944,1965),(1966,1989),(1990,2004),(2005,2025))
def series(f,lo,hi): 
    yrs=np.arange(lo,hi+1); return yrs,np.array([sum(1 for s in S if s['yr']==y and f(s)) for y in yrs],float)
print('era means /yr:', [f'{a}-{b}' for a,b in eras])
for k,f in cats.items():
    m=[series(f,a,b)[1].mean() for a,b in eras]
    print(f'{k:24s}', ' '.join(f'{x:5.2f}' for x in m))
print('\nOLS trend /yr per century (lag-1 dof p):')
for k,f in cats.items():
    out=[]
    for lo,hi in ((1878,2008),(1878,2025),(1900,2025),(1966,2025)):
        yrs,y=series(f,lo,hi); b,p=santer(y,yrs); out.append(f'{lo}-{hi} {b:+.2f} (p {p:.3f})')
    print(f'{k:24s}',' | '.join(out))
# share of 2005-25 vs 1966-2004 increase in long storms carried by each subgroup
d={k:series(f,2005,2025)[1].mean()-series(f,1966,2004)[1].mean() for k,f in cats.items()}
print('\nincrease 2005-25 minus 1966-2004 (/yr):',{k:round(v,2) for k,v in d.items()})
import json; json.dump(S,open('storms2.json','w'))
