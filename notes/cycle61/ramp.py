
exec(open('deconv.py').read().split("# intrinsic distribution")[0])
NB=200; edges=np.linspace(np.log10(0.5),1.0,NB+1); cen=(edges[:-1]+edges[1:])/2; wid=edges[1]-edges[0]
obs_h=np.histogram(np.clip(obs_lr,edges[0],edges[-1]-1e-9),edges)[0].astype(float)
Pall=np.concatenate([P for P,lr,k in S]); kall=np.concatenate([np.full(len(P),k) for P,lr,k in S])
nslot=np.array([len(P) for P,lr,k in S]); starts=np.concatenate([[0],np.cumsum(nslot)[:-1]])
obs_snr=np.log10(kall*(10**obs_lr)**2*Pall**(-1/3))
for full in [7.1001,10,15,20,30]:
    snr=np.log10(kall[:,None]*(10**cen[None,:])**2*Pall[:,None]**(-1/3))
    pdet=np.clip((snr-np.log10(7.1))/(np.log10(full)-np.log10(7.1)),0,1)
    # observed likelihood-weighted: we condition on detection; to fit marginal use smoothed obs hist
    w=np.ones(NB)/NB; oh=np.convolve(obs_h,np.ones(5)/5,'same')
    for it in range(1500):
        q=pdet*w; Z=q.sum(1,keepdims=True); Z[Z==0]=1; e=(q/Z).sum(0); w=w*(oh+1e-9)/(e+1e-9); w/=w.sum()
    rs=[];snrs=[];lrs=[]
    cdf=np.cumsum(pdet*w,1); cdf/=cdf[:,-1:]
    for i in range(150):
        u=rng.random(len(Pall)); b=(cdf<u[:,None]).sum(1); b=np.minimum(b,NB-1)
        lr=edges[b]+rng.random(len(b))*wid
        a=[];c=[]
        for s0,n in zip(starts,nslot): a+=list(lr[s0:s0+n-1]); c+=list(lr[s0+1:s0+n])
        rs.append(np.corrcoef(a,c)[0,1])
        if i<10: snrs.append(np.log10(kall*(10**lr)**2*Pall**(-1/3))); lrs.append(lr)
    snrs=np.concatenate(snrs); lrs=np.concatenate(lrs)
    print('ramp full at S/N %5.1f: null r_adj %.3f ± %.3f | KS D radius %.3f | KS D SNR %.3f (sim med SNR %.1f, obs %.1f)'%(full,np.mean(rs),np.std(rs),st.ks_2samp(lrs,obs_lr).statistic,st.ks_2samp(snrs,obs_snr).statistic,10**np.median(snrs),10**np.median(obs_snr)))

