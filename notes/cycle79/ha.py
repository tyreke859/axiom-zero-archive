import glob, csv, datetime as dt, math, random, collections, json
rows=[]
for f in sorted(glob.glob('/workspace/axiom-zero/notes/cycle79/data/*.csv')):
    lg, s = f.split('/')[-1][:-4].split('_')
    with open(f, encoding='latin-1') as fh:
        for r in csv.DictReader(fh):
            try:
                d=r['Date']; d=dt.datetime.strptime(d,'%d/%m/%Y' if len(d.split('/')[-1])==4 else '%d/%m/%y').date()
                hg,ag=int(r['FTHG']),int(r['FTAG'])
            except Exception: continue
            def num(k):
                try: return float(r[k])
                except: return None
            ph,pd,pa=[num(k) for k in (('AvgH','AvgD','AvgA') if r.get('AvgH') else ('BbAvH','BbAvD','BbAvA'))]
            ip=None
            if ph and pd and pa:
                z=1/ph+1/pd+1/pa; ip=( (1/ph)/z, (1/pa)/z )
            rows.append(dict(lg=lg,s=s,d=d,hg=hg,ag=ag,hy=num('HY'),ay=num('AY'),hf=num('HF'),af=num('AF'),hs=num('HS'),as_=num('AS'),hst=num('HST'),ast=num('AST'),ip=ip))
def era(d):
    if d<dt.date(2020,3,15): return 'pre'
    if dt.date(2020,5,16)<=d<=dt.date(2021,5,31): return 'ghost'
    if d>=dt.date(2021,8,1): return 'post'
    return None
for r in rows: r['era']=era(r['d'])
json.dump([{**r,'d':r['d'].isoformat()} for r in rows], open('/workspace/axiom-zero/notes/cycle79/matches.json','w'))
def stats(sub,key):
    v=[key(r) for r in sub]; v=[x for x in v if x is not None]
    n=len(v); m=sum(v)/n; sd=math.sqrt(sum((x-m)**2 for x in v)/(n-1)); return m, sd/math.sqrt(n), n
keys={'GD':lambda r:r['hg']-r['ag'],'HW':lambda r:1.0*(r['hg']>r['ag']),'AW':lambda r:1.0*(r['hg']<r['ag']),
 'Ydiff':lambda r:None if r['hy'] is None else r['ay']-r['hy'],'Fdiff':lambda r:None if r['hf'] is None else r['af']-r['hf'],
 'SOTdiff':lambda r:None if r['hst'] is None else r['hst']-r['ast'],
 'mktHW':lambda r:None if r['ip'] is None else r['ip'][0],'HWminusMkt':lambda r:None if r['ip'] is None else (1.0*(r['hg']>r['ag'])-r['ip'][0])}
print('ALL leagues pooled')
for k,f in keys.items():
    out=[]
    for e in ('pre','ghost','post'):
        m,se,n=stats([r for r in rows if r['era']==e],f); out.append(f'{e} {m:+.3f}±{se:.3f} (n{n})')
    print(k,' | '.join(out))
print()
print('Per league GD and Ydiff (away-home yellows)')
for lg in sorted(set(r['lg'] for r in rows)):
    line=[lg]
    for k in ('GD','Ydiff','HW'):
        for e in ('pre','ghost','post'):
            m,se,n=stats([r for r in rows if r['lg']==lg and r['era']==e],keys[k]); line.append(f'{k}:{e} {m:+.2f}±{se:.2f}')
    print(' '.join(line))
