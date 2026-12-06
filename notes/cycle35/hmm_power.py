
import numpy as np, sys, time
import hetero as H
rng=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 351)
H.rng=rng
lens=[len(s) for _,s in H.players]; ps=[s.mean() for _,s in H.players]
def Q_of(analysis_k, seqs, R, k):
    pass
def analyse_Q(seqs,R,ks=(2,3,4)):
    out={}
    for k in ks:
        obs=np.array([H.Dk(s[None,:],k)[0] for s in seqs])
        nulls=np.array([H.Dk(rng.permuted(np.tile(s,(R,1)),axis=1),k) for s in seqs])
        mu=np.nanmean(nulls,1); sd=np.nanstd(nulls,1)
        dfn=~np.isnan(obs)&(sd>0)
        Nn=nulls[dfn]
        cen_obs=np.mean(obs[dfn]-mu[dfn]); cen_null=np.nanmean(Nn-mu[dfn,None],0)
        z=(obs[dfn]-mu[dfn])/sd[dfn]; Z=(Nn-mu[dfn,None])/sd[dfn,None]
        Q=np.sum((z-z.mean())**2)
        Zm=np.nanmean(Z,0); cnt=(~np.isnan(Z)).sum(0)
        Qn=np.nansum((Z-Zm)**2,0)*(dfn.sum()-1)/np.maximum(cnt-1,1)
        out[k]=dict(cen=cen_obs,p=np.mean(cen_null>=cen_obs),Q=Q,pQ=np.mean(Qn>=Q),zbar=z.mean())
    return out
def hmm_seq(n,p,delta,stay):
    st=rng.random()<0.5; out=np.empty(n,int)
    for t in range(n):
        q=min(max(p+(delta if st else -delta),0.02),0.98)
        out[t]=rng.random()<q
        if rng.random()>stay: st=not st
    return out
def fb_seq(n,p,g):
    out=np.empty(n,int); run=0
    for t in range(n):
        q=min(p+(g if run>=3 else 0),0.98); out[t]=rng.random()<q; run=run+1 if out[t] else 0
    return out
def dataset(deltas,stay):
    if stay=='fb': return [fb_seq(n,p,dl) for n,p,dl in zip(lens,ps,deltas)]
    return [hmm_seq(n,p,dl,stay) if dl>0 else (rng.random(n)<p).astype(int) for n,p,dl in zip(lens,ps,deltas)]
if __name__=='__main__':
    real=analyse_Q([s for _,s in H.players],20000)
    print('REAL',{k:{kk:round(float(v),4) for kk,v in d.items()} for k,d in real.items()})
    mode=sys.argv[1]; nsim=int(sys.argv[3]) if len(sys.argv)>3 else 200
    P=len(lens)
    scen={'common10':([0.10]*P,0.95),'common15':([0.15]*P,0.95),'common20':([0.20]*P,0.95),
          'mix5_30':([0.30]*5+[0]*(P-5),0.95),'mix5_25':([0.25]*5+[0]*(P-5),0.95),'null':([0]*P,0.95),'common15_s80':([0.15]*P,0.80),'common25_s80':([0.25]*P,0.80),'fb15':([0.15]*P,'fb'),'fb10':([0.10]*P,'fb'),'mix5fb35':([0.35]*5+[0]*(P-5),'fb')}
    for name in mode.split(','):
        dl,stay=scen[name]; res=[]
        for i in range(nsim):
            # random assignment of streaky players in mixtures
            dd=list(rng.permutation(dl)) if 'mix' in name else dl
            o=analyse_Q(dataset(dd,stay),2000); res.append([o[k][f] for k in (2,3,4) for f in ('cen','p','Q','pQ')])
        A=np.array(res)
        c2,p2,Q2,pQ2,c3,p3,Q3,pQ3,c4,p4,Q4,pQ4=A.T
        print(f"{name}: mean corrected k2 {c2.mean():+.3f} k3 {c3.mean():+.3f} k4 {c4.mean():+.3f} | power(p<.05) k2 {np.mean(p2<.05):.2f} k3 {np.mean(p3<.05):.2f} k4 {np.mean(p4<.05):.2f} | P(k3 p<.01) {np.mean(p3<.01):.2f} | P(p3<p2) {np.mean(p3<p2):.2f} | hetero k3: mean Q {Q3.mean():.1f}, P(pQ3<.05) {np.mean(pQ3<.05):.2f}, P(Q3<=real {real[3]['Q']:.1f}) {np.mean(Q3<=real[3]['Q']):.2f} | P(c3 within ±0.03 of 0.125) {np.mean(abs(c3-0.125)<0.03):.2f}",flush=True)
