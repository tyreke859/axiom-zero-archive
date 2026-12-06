import numpy as np, json
out={}
for f in ["real_10_20","real_20_40","real_20_40_rep","real_40_60","brw_20_40","brw_40_60"]:
    d=np.loadtxt(f+".txt"); m2,s2,m10,s10=d[:,1],d[:,2],d[:,3],d[:,4]
    res={}
    for name,m,s in [("log2",m2,s2),("log10",m10,s10)]:
        w=1/s**2; mu=np.sum(w*m)/np.sum(w); chi=float(np.sum(w*(m-mu)**2))
        F=np.fft.rfft(m-m.mean())/len(m)*2; amp=np.abs(F)
        se_amp=np.sqrt(2*np.mean(s**2)/len(m))  # approx noise sd of a harmonic amplitude
        top=np.argsort(amp[1:40])[::-1][:5]+1
        res[name]=dict(mean=float(mu),chi2_flat=chi,dof=len(m)-1,range=[float(m.min()),float(m.max())],
                       top_harmonics={int(k):round(float(amp[k]),4) for k in top},amp_noise=round(float(se_amp),4))
    out[f]=res
    print(f,json.dumps(res))
# correlation of profiles across ranges and real vs brw
P={f:np.loadtxt(f+".txt")[:,1] for f in out}
for a,b in [("real_20_40","real_40_60"),("real_20_40","real_20_40_rep"),("real_10_20","real_20_40"),("brw_20_40","brw_40_60"),("real_20_40","brw_20_40"),("real_40_60","brw_40_60")]:
    print(a,b,"r=%.3f"%np.corrcoef(P[a],P[b])[0,1])
json.dump(out,open("fine_analysis.json","w"),indent=1)
