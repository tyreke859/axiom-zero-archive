# Second null for every pair passing correction in any family: circular time-shift surrogates.
# Shifting x against y keeps each series' full own structure (incl. variance changes, bursts, catalog eras),
# which phase randomization does not. p-resolution is limited by the number of admissible shifts.
import warnings; warnings.filterwarnings('ignore')
import numpy as np, pandas as pd, load_all, scan
M,A=load_all.load(); S=pd.read_csv('pairs_summary.csv'); S['known']=S.known.fillna('')
fam={'pw':'q_primary_pw','detr':'q_detr','hp':'q_hp','mi':'q_mi'}
rows=[]
for _,s in S.iterrows():
    for f,qc in fam.items():
        if not (s[qc]<0.05): continue
        res=s.res; D=A if res=='annual' else M; c=scan.CFG[res]; L=c['lags']
        idx,x,y=scan.prep(res,s.a,s.b,D); mo=np.array([p.month for p in idx]) if res=='monthly' else None
        xd,yd=scan.deseason(scan.detrend(x),mo),scan.deseason(scan.detrend(y),mo)
        if f=='hp': h=lambda v:(v-np.convolve(v,np.ones(121)/121,'same'))[60:-60]; u,v=h(xd),h(yd)
        elif f=='detr': u,v=xd,yd
        else:
            u,_=scan.ar_resid(xd,c['pmax']); v,_=scan.ar_resid(yd,c['pmax']); m=min(len(u),len(v)); u,v=u[-m:],v[-m:]
        n=len(u); gap=10 if res=='annual' else 60
        shifts=[k for k in range(gap,n-gap)]
        U=np.array([np.roll(u,k) for k in shifts])
        if f=='mi':
            B=int(max(3,round(n**(1/3)))); obs=scan.lagmi(scan.qbins(u,B),scan.qbins(v,B),B,L)[0]; null=scan.lagmi(scan.qbins(U,B),scan.qbins(v,B),B,L)
            stat=obs.max(); nulls=null.max(1)
        else:
            obs=np.abs(scan.lagcorr(u,v,L)[0]); stat=obs.max(); nulls=np.abs(scan.lagcorr(U,v,L)).max(1)
        rows.append(dict(res=res,a=s.a,b=s.b,family=f,known=s.known,q_family=s[qc],n=n,n_shifts=len(shifts),p_shift=(1+(nulls>=stat).sum())/(len(shifts)+1)))
R=pd.DataFrame(rows); R.to_csv('shiftcheck.csv',index=False); pd.set_option('display.width',250); print(R.round(4).to_string(index=False))
