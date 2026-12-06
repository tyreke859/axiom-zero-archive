
import numpy as np, hetero as H
H.rng=np.random.default_rng(7)
seqs=[s for _,s in H.players]
for k in (2,3):
    obs=np.array([H.Dk(s[None,:],k)[0] for s in seqs]); nulls=np.array([H.Dk(H.rng.permuted(np.tile(s,(20000,1)),axis=1),k) for s in seqs])
    mu=np.nanmean(nulls,1); ok=~np.isnan(obs)
    # expected number of raw-negative shooters under iid
    expneg=np.sum(np.nanmean(nulls<0,1)[ok]/np.mean(~np.isnan(nulls),1)[ok])
    print(k,'raw D<0:',int((obs[ok]<0).sum()),'of',ok.sum(),'| expected under iid ~%.1f'%expneg,'| corrected D<0:',int(((obs-mu)[ok]<0).sum()))
