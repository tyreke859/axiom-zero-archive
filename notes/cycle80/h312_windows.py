
import json, math, datetime as dt, statistics as st, csv, glob, collections
M=json.load(open('/workspace/axiom-zero/notes/cycle79/matches.json'))
for m in M: m['D']=dt.date.fromisoformat(m['d'])
# which files lack HR
miss=collections.Counter()
for f in sorted(glob.glob('/workspace/axiom-zero/notes/cycle79/data/*.csv')):
    rows=list(csv.DictReader(open(f,encoding='latin-1'))); bad=sum(1 for r in rows if not r.get('HR','').strip())
    if bad: miss[f.split('/')[-1]]=(bad,len(rows))
print('files with missing HR:',dict(miss))
# permissive (crowds possibly admitted) windows within ghost era, from retrieved sources
D=dt.date
win={'D1':[(D(2020,9,18),D(2020,11,1))],'D2':[(D(2020,9,18),D(2020,11,1))],
 'I1':[(D(2020,9,19),D(2020,10,25))],'I2':[(D(2020,9,19),D(2020,10,25))],
 'F1':[(D(2020,8,21),D(2020,10,29))],'F2':[(D(2020,8,21),D(2020,10,29))],
 'E0':[(D(2020,12,2),D(2020,12,30)),(D(2021,5,17),D(2021,5,31))],'E1':[(D(2020,12,2),D(2020,12,30)),(D(2021,5,17),D(2021,5,31))],
 'SP1':[(D(2021,5,15),D(2021,5,31))],'SP2':[(D(2021,5,15),D(2021,5,31))]}
def perm(m): return any(a<=m['D']<=b for a,b in win[m['lg']])
GD=lambda m:m['hg']-m['ag']; YD=lambda m:None if m['hy'] is None else m['ay']-m['hy']
def mse(v):
    v=[x for x in v if x is not None]; n=len(v); mu=sum(v)/n; return mu,st.stdev(v)/math.sqrt(n),n
# calendar-matched baseline: same month-day window shifted to other full seasons (pre/post seasons with full data: 1516..1819, 2122..2324)
def shifted(lg,a,b,f):
    vals=[]
    for y in (2015,2016,2017,2018,2021,2022,2023):
        dy=y-2020
        if a.year==2021: dy=y-2020  # season offset same
        aa=D(a.year+dy,a.month,a.day); bb=D(b.year+dy,b.month,b.day)
        vals+= [f(m) for m in M if m['lg']==lg and aa<=m['D']<=bb]
    return vals
for name,f in (('GD',GD),('YD',YD)):
    print('==',name)
    P_eff=[];S_eff=[]
    for lg in sorted(win):
        g=[m for m in M if m['lg']==lg and m['era']=='ghost' and m['D']>=D(2020,8,1)]  # 2020-21 season only
        p=[m for m in g if perm(m)]; s=[m for m in g if not perm(m)]
        # baselines: permissive window shifted; strict = rest of the season shifted -> use all baseline-season matches minus window
        pb=[]; 
        for a,b in win[lg]: pb+=shifted(lg,a,b,f)
        allb=[f(m) for m in M if m['lg']==lg and m['s'] in ('1516','1617','1718','1819','2122','2223','2324')]
        # strict baseline approx: all baseline matches minus permissive-window ones
        n_all=len([x for x in allb if x is not None]); 
        mp=mse([f(m) for m in p]); ms=mse([f(m) for m in s]); mpb=mse(pb)
        sb_vals=[x for x in allb if x is not None]; s_sum=sum(sb_vals)-sum(x for x in pb if x is not None); s_n=len(sb_vals)-len([x for x in pb if x is not None])
        msb=s_sum/s_n
        ep=mp[0]-mpb[0]; es=ms[0]-msb
        P_eff.append((ep,math.hypot(mp[1],mpb[1]),mp[2])); S_eff.append((es,ms[1],ms[2]))
        print(f'{lg}: permissive n{mp[2]} {mp[0]:+.3f} (cal. baseline {mpb[0]:+.3f}) eff {ep:+.3f}±{math.hypot(mp[1],mpb[1]):.3f} | strict n{ms[2]} {ms[0]:+.3f} (baseline {msb:+.3f}) eff {es:+.3f}±{ms[1]:.3f}')
    def pool(E):
        w=[1/s**2 for e,s,n in E]; return sum(wi*e for wi,(e,s,n) in zip(w,E))/sum(w), 1/math.sqrt(sum(w)), sum(n for e,s,n in E)
    pp=pool(P_eff); ps=pool(S_eff)
    print(f'pooled permissive {pp[0]:+.3f}±{pp[1]:.3f} (n{pp[2]})  strict {ps[0]:+.3f}±{ps[1]:.3f} (n{ps[2]})  diff {pp[0]-ps[0]:+.3f}±{math.hypot(pp[1],ps[1]):.3f}')
    # subgroup without E/SP (where permissive windows had few matches with fans)
    sub=[e for e,lg in zip(P_eff,sorted(win)) if lg in ('D1','D2','F1','F2','I1','I2')]; subs=[e for e,lg in zip(S_eff,sorted(win)) if lg in ('D1','D2','F1','F2','I1','I2')]
    a=pool(sub); b=pool(subs); print(f' DE/FR/IT only: permissive {a[0]:+.3f}±{a[1]:.3f} (n{a[2]}) strict {b[0]:+.3f}±{b[1]:.3f} (n{b[2]}) diff {a[0]-b[0]:+.3f}±{math.hypot(a[1],b[1]):.3f}')
