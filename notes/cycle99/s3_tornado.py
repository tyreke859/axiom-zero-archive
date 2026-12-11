
import numpy as np, csv, collections
rng=np.random.default_rng(9902)
rows=list(csv.DictReader(open('torn.csv')))
print('sg',collections.Counter(r['sg'] for r in rows).most_common(5))
T=[]
for r in rows:
    if r['sg'] not in ('1','-9'): continue
    if r['tz'] not in ('3','9'): continue
    hh,mm,ss=map(int,r['time'].split(':')); m=hh*60+mm-(360 if r['tz']=='9' else 0)
    sla,slo,ela,elo=map(float,(r['slat'],r['slon'],r['elat'],r['elon']))
    if sla==0: continue
    if ela==0 or elo==0: ela,elo=sla,slo
    T.append((r['date'],int(r['yr']),m,sla,slo,ela,elo))
print('tornadoes',len(T))
byd=collections.defaultdict(list)
for x in T: byd[x[0]].append(x)
def hav(la1,lo1,la2,lo2):
    la1,lo1,la2,lo2=map(np.radians,(la1,lo1,la2,lo2))
    a=np.sin((la2-la1)/2)**2+np.cos(la1)*np.cos(la2)*np.sin((lo2-lo1)/2)**2
    return 6371*2*np.arcsin(np.sqrt(a))
wins=[(1950,1972),(1973,1989),(1990,2006),(2007,2023)]
bins=[0,1,3,6,10,15,30]
NS=200
acc={w:[np.zeros(len(bins)-1),np.zeros(len(bins)-1)] for w in wins}
acc2={w:[np.zeros(len(bins)-1),np.zeros(len(bins)-1)] for w in wins}  # start-start
for d,L in byd.items():
    if len(L)<2: continue
    y=L[0][1]; w=[w for w in wins if w[0]<=y<=w[1]][0]
    tm=np.array([x[2] for x in L],float); sla=np.array([x[3] for x in L]); slo=np.array([x[4] for x in L]); ela=np.array([x[5] for x in L]); elo=np.array([x[6] for x in L])
    D=hav(ela[:,None],elo[:,None],sla[None,:],slo[None,:])  # A end -> B start
    S=hav(sla[:,None],slo[:,None],sla[None,:],slo[None,:])
    np.fill_diagonal(D,1e9); np.fill_diagonal(S,1e9)
    def cnt(t,M):
        dt=t[None,:]-t[:,None]; m=(dt>0)&(dt<=60)
        return np.histogram(M[m],bins)[0]
    acc[w][0]+=cnt(tm,D); acc2[w][0]+=cnt(tm,S)
    for k in range(NS):
        p=rng.permutation(tm); acc[w][1]+=cnt(p,D)/NS; acc2[w][1]+=cnt(p,S)/NS
for lab,A in [('end->start',acc),('start-start',acc2)]:
    print(lab)
    for w in wins:
        o,e=A[w]; r=o/e
        core=o[:2].sum()/e[:2].sum(); shell=o[2:5].sum()/e[2:5].sum()
        print(f'  {w}',' '.join(f'{bins[i]}-{bins[i+1]}:{o[i]:.0f}/{e[i]:.1f}={r[i]:.2f}' for i in range(len(r))),f'| core<3 {core:.2f} shell3-15 {shell:.2f} core/shell {core/shell:.2f}')
