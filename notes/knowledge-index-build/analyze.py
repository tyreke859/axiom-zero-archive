import re,json,math,random,itertools,csv,collections
exec(open('/tmp/kx/build/nums.py').read())
RR={}
for f in ('rec1','rec2','rec3'):
    d={};exec(open(f'/tmp/kx/build/{f}.py').read(),d);RR.update(d['R'])
# journal meta
t=open('/workspace/axiom-zero/journal.md').read().split('\n')
st=[i for i,l in enumerate(t) if re.match(r'### E\d{3}:',l)]+[len(t)]
meta={}
for k in range(len(st)-1):
    eid=t[st[k]][4:8]; blk=t[st[k]:st[k]+4]
    dm=re.search(r'\*\*Date:\*\*\s*(\d{4}-\d\d-\d\d)',' '.join(blk)); 
    tm=re.search(r'\*\*Threads?:\*\*\s*([^\n]*)',' '.join(blk))
    ths=re.findall(r'T\d\d',tm.group(1)) if tm else []
    meta[eid]=(dm.group(1) if dm else '?', ths[0] if ths else '?', ths)
ids=sorted(meta)
missing=[i for i in ids if i not in RR]; print('missing records',missing)
thread={e:meta[e][1] for e in ids}
import pickle; pickle.dump((RR,meta,N),open('/tmp/kx/build/data.pkl','wb'))
# ---- numeric parsing
def parse_unc(v,unc):
    lo=hi=v
    if unc.startswith('range') or ('range' in unc):
        m=re.search(r'range\s*(-?[\d.]+)\s*(?:–|-|…)\s*(-?[\d.]+)',unc.replace('…','–'))
        if m:
            lo,hi=sorted((float(m.group(1)),float(m.group(2))))
            if 'range' in unc and not re.match(r'range',unc): pass
    else:
        m=re.match(r'^\s*(-?[\d.]+(?:e-?\d+)?)\s*$',unc)
        if m: u=abs(float(m.group(1))); lo,hi=v-u,v+u
    return lo,hi
unit_yr={'yr':1,'s':1/31557600,'month':1/12}
rows=[]
for r in N:
    e,q,v,unc,units,typ,status,uf,ufn=r
    lo,hi=parse_unc(v,unc)
    rows.append(dict(entry=e,quantity=q,value=v,unc=unc,units=units,type=typ,status=status,uf=uf if uf!='' else None,ufn=ufn,lo=lo,hi=hi,thread=thread[e]))
# pools
D=[r for r in rows if r['type'] in('exponent','ratio','fraction','corr') and r['value']!=0 and 'count' not in r['units']]
def key(r): return abs(r['value'])
# exclude trivially restated duplicates inside same thread by thread rule
def match(a,b,tol=0.05):
    x,y=abs(a['value']),abs(b['value'])
    rel=abs(x-y)/max(x,y)
    ov=not(max(abs(a['lo']),abs(a['hi']))<min(abs(b['lo']),abs(b['hi'])) and False)
    # uncertainty overlap on abs scale
    al,ah=sorted((abs(a['lo']),abs(a['hi']))); bl,bh=sorted((abs(b['lo']),abs(b['hi'])))
    over = (al<=bh and bl<=ah) and (a['lo']!=a['hi'] or b['lo']!=b['hi'])
    return rel,over
pairs=[]
for a_,b_ in itertools.combinations(D,2):
    if a_['thread']==b_['thread']: continue
    rel,over=match(a_,b_)
    if rel<=0.05 or over: pairs.append((rel,over,a_,b_))
n5=sum(1 for p in pairs if p[0]<=0.05); nov=sum(1 for p in pairs if p[1] and p[0]>0.05)
print('dimless pool',len(D),'cross-thread pairs total',sum(1 for a_,b_ in itertools.combinations(D,2) if a_['thread']!=b_['thread']),'within5%',n5,'unc-overlap only',nov)
# baseline
random.seed(1)
vals=[abs(r['value']) for r in D]; lv=[math.log(v) for v in vals]
mu=sum(lv)/len(lv); sd=(sum((x-mu)**2 for x in lv)/len(lv))**.5
th=[r['thread'] for r in D]
def count5(vs):
    c=0
    for i in range(len(vs)):
        for j in range(i+1,len(vs)):
            if th[i]!=th[j] and abs(vs[i]-vs[j])/max(vs[i],vs[j])<=0.05: c+=1
    return c
base_ln=[count5([math.exp(random.gauss(mu,sd)) for _ in vs_ ]) for vs_ in [vals]*300]
base_bs=[count5([random.choice(vals)*math.exp(random.gauss(0,0.1)) for _ in vals]) for _ in range(300)]
# label shuffle baseline: shuffle thread labels
def countlab(perm):
    c=0
    for i in range(len(vals)):
        for j in range(i+1,len(vals)):
            if perm[i]!=perm[j] and abs(vals[i]-vals[j])/max(vals[i],vals[j])<=0.05: c+=1
    return c
base_lab=[]
for _ in range(300):
    p=th[:];random.shuffle(p);base_lab.append(countlab(p))
def ms(x): 
    m=sum(x)/len(x);s=(sum((y-m)**2 for y in x)/len(x))**.5;return m,s
print('baseline lognormal',ms(base_ln),'bootstrap+jitter',ms(base_bs),'label shuffle',ms(base_lab))
res=dict(nD=len(D),n5=n5,nov=nov,base_ln=ms(base_ln),base_bs=ms(base_bs),base_lab=ms(base_lab),
 tot=sum(1 for a_,b_ in itertools.combinations(D,2) if a_['thread']!=b_['thread']))
# ---- rate pool (unit-free per-yr or ratios)
Rt=[r for r in rows if r['uf'] is not None and r['uf']!=0]
rp=[]
for a_,b_ in itertools.combinations(Rt,2):
    if a_['thread']==b_['thread']: continue
    x,y=abs(a_['uf']),abs(b_['uf']); rel=abs(x-y)/max(x,y)
    if rel<=0.05: rp.append((rel,a_,b_))
print('rate pool',len(Rt),'matches',len(rp))
# baseline for rate pool
rv=[abs(r['uf']) for r in Rt]; rl=[math.log(v) for v in rv]
rmu=sum(rl)/len(rl); rsd=(sum((x-rmu)**2 for x in rl)/len(rl))**.5
rth=[r['thread'] for r in Rt]
def rcount(vs):
    return sum(1 for i in range(len(vs)) for j in range(i+1,len(vs)) if rth[i]!=rth[j] and abs(vs[i]-vs[j])/max(vs[i],vs[j])<=0.05)
rb=[rcount([math.exp(random.gauss(rmu,rsd)) for _ in rv]) for _ in range(500)]
res.update(nR=len(Rt),rn=len(rp),rbase=ms(rb),rtot=sum(1 for i in range(len(rv)) for j in range(i+1,len(rv)) if rth[i]!=rth[j]))
# ---- timescale pool (years)
Ts=[]
for r in rows:
    if r['type']=='timescale':
        u=r['units']; f=unit_yr.get(u)
        if f: Ts.append((r,abs(r['value'])*f))
tp=[]
for (a_,x),(b_,y) in itertools.combinations(Ts,2):
    if a_['thread']==b_['thread']: continue
    rel=abs(x-y)/max(x,y)
    if rel<=0.05: tp.append((rel,a_,b_,x,y))
tv=[x for _,x in Ts]; tl=[math.log(v) for v in tv]; tmu=sum(tl)/len(tl); tsd=(sum((x-tmu)**2 for x in tl)/len(tl))**.5
tth=[a_['thread'] for a_,_ in Ts]
def tcount(vs): return sum(1 for i in range(len(vs)) for j in range(i+1,len(vs)) if tth[i]!=tth[j] and abs(vs[i]-vs[j])/max(vs[i],vs[j])<=0.05)
tb=[tcount([math.exp(random.gauss(tmu,tsd)) for _ in tv]) for _ in range(500)]
res.update(nT=len(Ts),tn=len(tp),tbase=ms(tb),ttot=sum(1 for i in range(len(tv)) for j in range(i+1,len(tv)) if tth[i]!=tth[j]))
# ---- constants
consts={'1':1,'π':math.pi,'π²':math.pi**2,'e':math.e,'ln2':math.log(2),'φ':(1+5**.5)/2,'√2':2**.5,'√3':3**.5,'γ_E':0.5772156649,'6/π²':6/math.pi**2,'1/π':1/math.pi,'ln3':math.log(3),'ln10':math.log(10)}
ks=[(1,4),(1,3),(1,2),(2,3),(3,4),(1,1),(4,3),(3,2),(2,1),(3,1),(4,1)]
exprs={}
for cn,cv in consts.items():
    for p,q in ks:
        val=cv*p/q
        nm=(cn if (p,q)==(1,1) else (f'{p}/{q}·{cn}' if cn!='1' else f'{p}/{q}')) if cn!='1' or (p,q)!=(1,1) else '1'
        exprs[nm]=val
# dedupe by value
seen={};E2={}
for nm,v in sorted(exprs.items(),key=lambda x:len(x[0])):
    k=round(v,9)
    if k not in seen: seen[k]=nm;E2[nm]=v
exprs=E2
print('expressions',len(exprs))
def hits(v,tol=0.01):
    return [(nm,ev,abs(v-ev)/ev) for nm,ev in exprs.items() if abs(v-ev)/ev<=tol]
chits=[]
for r in D:
    h=hits(abs(r['value']))
    if h: chits.append((r,h))
nhit=len(chits)
bh=[]
for _ in range(500):
    c=0
    for _ in vals:
        if hits(math.exp(random.gauss(mu,sd))): c+=1
    bh.append(c)
res.update(nconst=len(exprs),cvals=len(D),chit=nhit,cbase=ms(bh))
# exclude values <1e-3 or >1e3 from pool? report separately
json.dump(res,open('/tmp/kx/build/res.json','w'))
print(res)
pickle.dump((rows,D,pairs,rp,tp,chits,exprs,res),open('/tmp/kx/build/an.pkl','wb'))

# ---- core-pool refinement
Dc=[r for r in D if 0.01<=abs(r['value'])<=100]
vc=[abs(r['value']) for r in Dc]; thc=[r['thread'] for r in Dc]
lc=[math.log(v) for v in vc]; muc=sum(lc)/len(lc); sdc=(sum((x-muc)**2 for x in lc)/len(lc))**.5
def cnt(vs,th_):
    return sum(1 for i in range(len(vs)) for j in range(i+1,len(vs)) if th_[i]!=th_[j] and abs(vs[i]-vs[j])/max(vs[i],vs[j])<=0.05)
real_c=cnt(vc,thc)
b1=[cnt([math.exp(random.gauss(muc,sdc)) for _ in vc],thc) for _ in range(500)]
b2=[cnt([random.choice(vc)*math.exp(random.gauss(0,0.1)) for _ in vc],thc) for _ in range(500)]
b3=[]
for _ in range(500):
    p=thc[:];random.shuffle(p);b3.append(cnt(vc,p))
tot_c=sum(1 for i in range(len(vc)) for j in range(i+1,len(vc)) if thc[i]!=thc[j])
# uniform log over [0.01,100]
b4=[cnt([math.exp(random.uniform(math.log(.01),math.log(100))) for _ in vc],thc) for _ in range(500)]
cons_real=sum(1 for v in vc if hits(v))
cb1=[sum(1 for _ in vc if hits(math.exp(random.gauss(muc,sdc)))) for _ in range(500)]
cb2=[sum(1 for v in vc if hits(random.choice(vc)*math.exp(random.gauss(0,0.1)))) for _ in range(500)]
cb4=[sum(1 for _ in vc if hits(math.exp(random.uniform(math.log(.01),math.log(100))))) for _ in range(500)]
res2=dict(nDc=len(Dc),real_c=real_c,tot_c=tot_c,b1=ms(b1),b2=ms(b2),b3=ms(b3),b4=ms(b4),cons_real=cons_real,cb1=ms(cb1),cb2=ms(cb2),cb4=ms(cb4),mu=math.exp(muc),sd_ln=sdc)
print(res2)
res.update(res2); json.dump(res,open('/tmp/kx/build/res.json','w'))
pickle.dump((rows,D,Dc,pairs,rp,tp,chits,exprs,res),open('/tmp/kx/build/an.pkl','wb'))
# overlap-only pair detail
ov_only=[p for p in pairs if p[0]>0.05]
print(len(ov_only), sum(1 for p in ov_only if p[0]<=0.15))
