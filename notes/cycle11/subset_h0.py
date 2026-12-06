# Cycle 11 (T03): does the CCHP JWST 11-SN calibrator subset, using SH0ES's own Cepheid distances
# and Pantheon+ magnitudes, give a lower H0 than the full SH0ES calibrator set? And how unusual is that
# under random subsetting? Data: Pantheon+SH0ES.dat (PantheonPlusSH0ES/DataRelease, main).
import numpy as np, pandas as pd, json
d=pd.read_csv('pplus.dat',sep=r'\s+')
cal=d[d.IS_CALIBRATOR==1].copy()
cal['sn']=cal.CID.str.replace('_ANU','').str.replace('_comb','')
cal['M']=cal.m_b_corr-cal.CEPH_DIST
w=1/cal.m_b_corr_err_DIAG**2
# per-SN mean (simple mean over survey rows; also inverse-variance)
sn=cal.groupby('sn').agg(M=('M','mean'),host_mu=('CEPH_DIST','first'),n=('M','size'))
# Hubble flow intercept: SH0ES HF sample, 0.023<z<0.15, q0=-0.55,j0=1 (Riess+2022 convention)
hf=d[(d.USED_IN_SH0ES_HF==1)].copy()
c=299792.458; z=hf.zHD.values; q0=-0.55; j0=1.0
dl_noH = c*z*(1+0.5*(1-q0)*z-(1/6)*(1-q0-3*q0**2+j0)*z**2)   # = H0*d_L
# m = M + 5log10(dL/Mpc)+25 = M + 5log10(dl_noH) - 5log10(H0) + 25
aB = np.mean(np.log10(dl_noH) - 0.2*hf.m_b_corr.values)   # unweighted intercept
def H0(M): return 10**(0.2*M + aB + 5)
Mfull_sn=sn.M.mean(); Mfull_rows=cal.M.mean(); Mfull_w=np.sum(w*cal.M)/np.sum(w)
cchp=['2011fe','2012fr','2015F','2011by','2007sr','2012cg','1981B','1990N','2013aa','2017cbv','2013dy']
assert all(s in sn.index for s in cchp)
Mc=sn.loc[cchp].M.mean()
res=dict(n_hf=len(hf),aB=aB,n_cal_rows=len(cal),n_cal_sn=len(sn),
 H0_full_sn=H0(Mfull_sn),H0_full_rows=H0(Mfull_rows),H0_full_ivw=H0(Mfull_w),
 H0_cchp_subset=H0(Mc),M_full=Mfull_sn,M_cchp=Mc,sd_M_sn=sn.M.std(ddof=1))
rng=np.random.default_rng(11)
Ms=sn.M.values; N=len(Ms); k=len(cchp)
sims=np.array([H0(Ms[rng.choice(N,k,replace=False)].mean()) for _ in range(200000)])
res['sim_mean']=sims.mean(); res['sim_sd']=sims.std(); res['frac_le_cchp']=float(np.mean(sims<=H0(Mc)))
res['delta']=H0(Mc)-H0(Mfull_sn)
# distance-limited view: is low H0 tied to nearby hosts?
sn['near']=sn.host_mu<31.7   # ~D<22 Mpc
res['H0_near']=H0(sn[sn.near].M.mean()); res['n_near']=int(sn.near.sum()); res['H0_far']=H0(sn[~sn.near].M.mean())
r=np.corrcoef(sn.host_mu,sn.M)[0,1]; res['corr_mu_M']=r
b=np.polyfit(sn.host_mu,sn.M,1); res['slope_M_vs_mu']=b[0]
# slope SE
X=sn.host_mu.values; resid=sn.M.values-np.polyval(b,X); res['slope_se']=np.sqrt(np.sum(resid**2)/(N-2)/np.sum((X-X.mean())**2))
print(json.dumps({k:(round(v,4) if isinstance(v,float) else v) for k,v in res.items()},indent=1))
print(sn.loc[cchp].assign(H0=lambda x:H0(x.M)).round(3))
json.dump({k:float(v) for k,v in res.items()},open('subset_h0.json','w'),indent=1)
