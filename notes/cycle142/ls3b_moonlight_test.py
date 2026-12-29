#!/usr/bin/env python3
"""E180 LS-3b: decisive test of the Daisy/Grand lunar-synodic Rayleigh excess: physical (tidal) vs observer-visibility (moonlight) selection.
Prediction (visibility, written before running): excess lives in night-time eruptions, peak phase near full moon, vanishes in daytime (10-16 local) and in electronically-detected records; prediction (tidal): present day and night, peak at both new and full (fortnightly 14.77 d) rather than synodic only."""
import json, numpy as np, datetime
from zoneinfo import ZoneInfo
B='/workspace/axiom-zero/notes/'
NM0=datetime.datetime(2000,1,6,18,14,tzinfo=datetime.timezone.utc).timestamp(); SYN=29.530588853*86400
tz=ZoneInfo('US/Mountain')
def ray(ph):
    N=len(ph); C=np.cos(ph).sum(); S=np.sin(ph).sum(); Z=(C*C+S*S)/N
    return Z, (np.degrees(np.arctan2(S,C))%360)/360.0, N
for name,fn in (('Daisy','gt_4_Daisy.json'),('Grand','gt_13_Grand.json'),('Old Faithful','gt_2_Old_Faithful.json'),('Beehive','gt_1_Beehive.json')):
    d=json.load(open(B+'cycle140/data/'+fn))
    seen=set(); rec=[]
    for e in d:
        if e.get('exact')!='1' or not e.get('time'): continue
        t=int(e['time'])
        if t<1451606400 or t in seen: continue
        seen.add(t); rec.append((t,e.get('E')=='1',e.get('wc')=='1'))
    t=np.array([r[0] for r in rec],float); El=np.array([r[1] for r in rec]); wc=np.array([r[2] for r in rec])
    ph=2*np.pi*(((t-NM0)/SYN)%1.0)   # 0=new moon, 0.5=full
    hr=np.array([datetime.datetime.fromtimestamp(x,tz).hour for x in t])
    day=(hr>=10)&(hr<16); night=(hr>=21)|(hr<5)
    print(f'== {name}: N={len(t)} night share {night.mean():.3f} electronic share {El.mean():.3f} webcam share {wc.mean():.3f}')
    for lab,msk in (('all',np.ones(len(t),bool)),('day10-16',day),('night21-05',night),('electronic',El),('non-electronic',~El)):
        if msk.sum()<50: print('  ',lab,'n<50'); continue
        Z,pk,N=ray(ph[msk]); Z2,pk2,_=ray(2*ph[msk])
        print(f'   {lab:15s} N={N:6d} synodic Z={Z:8.2f} peak phase={pk:.2f} (0.5=full) | fortnightly Z={Z2:7.2f}')
    # night share by lunar phase bin
    b=((ph/(2*np.pi))*8).astype(int)
    print('   night share by phase octant (0=new,4=full):',[round(night[b==k].mean(),3) for k in range(8)])
    # count of eruptions per phase octant (all) normalised
    c=np.bincount(b,minlength=8); print('   counts by octant:',c.tolist())
