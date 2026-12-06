
exec(open('deconv.py').read().split("# intrinsic distribution")[0])
NB=40; edges=np.linspace(np.log10(0.5),1.0,NB+1); wid=edges[1]-edges[0]
obs_h=np.histogram(np.clip(obs_lr,edges[0],edges[-1]-1e-9),edges)[0].astype(float)
Pall=np.concatenate([P for P,lr,k in S]); kall=np.concatenate([np.full(len(P),k) for P,lr,k in S])
obs_snr=np.log10(kall*(10**obs_lr)**2*Pall**(-1/3))   # model SNR using system-median k
real_snr=np.log10(mult.koi_model_snr.values)
print('obs log SNR (k-model) median %.3f; actual koi_model_snr median %.1f'%(np.median(obs_snr),10**np.median(real_snr)))
for thrSN in [7.1,10,15]:
    thr=0.5*np.log10(thrSN*Pall**(1/3)/kall)
    below=np.mean(obs_lr<thr-1e-9); below_real=np.mean(mult.koi_model_snr.values<thrSN)
    pdet=np.clip((edges[1:][None,:]-np.maximum(edges[:-1][None,:],thr[:,None]))/wid,0,1)
    w=np.ones(NB)/NB
    for it in range(2000):
        q=pdet*w; Z=q.sum(1,keepdims=True); Z[Z==0]=1; e=(q/Z).sum(0); w=w*(obs_h+1e-9)/(e+1e-9); w/=w.sum()
    sims=[]
    for i in range(20):
        lr=[]
        for j in range(len(thr)):
            pr=w*pdet[j]; bb=rng.choice(NB,p=pr/pr.sum()); l=max(edges[bb],thr[j]); lr.append(l+rng.random()*(edges[bb+1]-l))
        sims.append(np.log10(kall*(10**np.array(lr))**2*Pall**(-1/3)))
    sims=np.concatenate(sims)
    D=st.ks_2samp(sims,obs_snr).statistic
    print('S/N %4.1f: observed planets below assumed threshold %.3f (actual SNR<thr %.3f); sim SNR median %.1f vs obs %.1f; frac SNR<20 sim %.3f obs %.3f; KS D(SNR) %.3f'%(thrSN,below,below_real,10**np.median(sims),10**np.median(obs_snr),np.mean(sims<np.log10(20)),np.mean(obs_snr<np.log10(20)),D))

