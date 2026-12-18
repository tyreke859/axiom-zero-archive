"""Cycle 119 F2 (amended A1): largest-mass adult row per species."""
import numpy as np, collections
import fu_dupoue as F
def species_adult(data,T0=30,window=(25,35),prefer_smr=True):
    by=collections.defaultdict(list)
    for d in data: by[d['sp']].append(d)
    out=[]
    for sp,L in by.items():
        cand=[d for d in L if window[0]<=d['T']<=window[1]]
        if not cand: continue
        if prefer_smr and any(d['state']=='SMR' for d in cand): cand=[d for d in cand if d['state']=='SMR']
        tbest=min(abs(d['T']-T0) for d in cand); cand=[d for d in cand if abs(abs(d['T']-T0)-tbest)<1e-9]
        mx=max(d['m'] for d in cand); cand=[d for d in cand if d['m']==mx]
        out.append(dict(sp=sp,g=sp.split()[0],lm=np.log10(mx),lv=np.mean([np.log10(d['vo2']) for d in cand]),T=cand[0]['T'],state=cand[0]['state'],fm=cand[0]['fm']))
    return out
if __name__=='__main__':
    S=species_adult(F.D)
    print('species retained',len(S),'T',collections.Counter(s['T'] for s in S),'state',collections.Counter(s['state'] for s in S))
    F.report('A1 Dupoue adult (largest mass) nearest 30C SMR pref',S)
    F.report('A1 + trial T covariate',S,['T'])
    F.report('A1 no SMR preference',species_adult(F.D,prefer_smr=False))
    F.report('A1 nearest 25C (20-30)',species_adult(F.D,T0=25,window=(20,30)))
    x=np.array([s['lm'] for s in S]); y=np.array([s['lv'] for s in S]); g=np.array([s['g'] for s in S])
    print('\nQualifying genera:')
    for u in sorted(set(g)):
        k=g==u
        if k.sum()>=2 and np.ptp(x[k])>=0.3:
            print(f"  {u:15s} nsp={k.sum()} range={np.ptp(x[k]):.2f} slope={F.ols(x[k],y[k])[1]:.3f} :: "+'; '.join(f"{S[j]['sp']} {10**S[j]['lm']:.0f}g {S[j]['T']:.0f}C {S[j]['state']}" for j in np.where(k)[0]))
    # leave-one-genus-out
    bp0=F.ols_multi(x,y,None); bw0=F.within_multi(x,y,g)[0]
    print('\nLOO genus: ', end='')
    for u in sorted(set(g)):
        m=g!=u; bw=F.within_multi(x[m],y[m],g[m])[0]
        print(f"{u}:{bw:.3f}/{bw-F.ols_multi(x[m],y[m],None):+.3f}",end='  ')
    print()
