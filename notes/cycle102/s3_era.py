import json, numpy as np, datetime as dt
D=json.load(open('/workspace/axiom-zero/notes/cycle102/fireball_velcomp.json'))
F=D['fields']; ev=[]
for r in D['data']:
    r=dict(zip(F,r))
    if r['lat'] is None: continue
    t=dt.datetime.strptime(r['date'],'%Y-%m-%d %H:%M:%S'); lon=float(r['lon'])*(1 if r['lon-dir']=='E' else -1)
    h=(t.hour+t.minute/60+t.second/3600+lon/15)%24
    ev.append((t,h,None if r['vel'] is None else float(r['vel']), float(r['impact-e'])))
def harm(h,k):
    m=np.mean(np.exp(2j*np.pi*k*np.array(h)/24)); return 2*abs(m),(np.angle(m)*24/(2*np.pi*k))%(24/k),np.exp(-len(h)*abs(m)**2)
cut=dt.datetime(2018,1,1)
for name,S in [('pre2018',[e for e in ev if e[0]<cut]),('post2018',[e for e in ev if e[0]>=cut]),('all',ev)]:
    h=[e[1] for e in S]; a1,t1,p1=harm(h,1); a2,t2,p2=harm(h,2)
    print(f'LS4 {name} n={len(h)} A1 {a1:.2f} t1 {t1:.1f} p1 {p1:.2g} | A2 {a2:.2f} t2 {t2:.1f} p2 {p2:.2g}  4bins(0-3,3-9,9-15,15-21,21-24 merged as night/dawn/noon/dusk):',
      [sum(1 for x in h if x<3 or x>=21), sum(1 for x in h if 3<=x<9), sum(1 for x in h if 9<=x<15), sum(1 for x in h if 15<=x<21)])
    # with vs without speed
    for lab,SS in [('withvel',[e for e in S if e[2] is not None]),('novel',[e for e in S if e[2] is None])]:
        if len(SS)>20:
            hh=[e[1] for e in SS]; a2,t2,p2=harm(hh,2); a1,t1,p1=harm(hh,1)
            print(f'    {lab} n={len(hh)} A1 {a1:.2f} t1 {t1:.1f} p1 {p1:.2g} | A2 {a2:.2f} t2 {t2:.1f} p2 {p2:.2g}')
P=[e for e in ev if e[0]>=cut and e[2] is not None]; vs=np.array([e[2] for e in P]); q=np.quantile(vs,[1/3,2/3])
print('LS5 n',len(P),'cuts',np.round(q,2))
for name,sel in [('slow',vs<q[0]),('mid',(vs>=q[0])&(vs<q[1])),('fast',vs>=q[1])]:
    h=[e[1] for e,s in zip(P,sel) if s]; a1,t1,p1=harm(h,1); a2,t2,p2=harm(h,2)
    print(f'  {name} n={len(h)} A1 {a1:.2f} t1 {t1:.1f} p1 {p1:.2g} | A2 {a2:.2f} t2 {t2:.1f} p2 {p2:.2g}')
