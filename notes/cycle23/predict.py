# Model: dev ~ log2(3)*(o-mu) + ..., s integer => e^{-2pi i k L} = e^{2pi i k (o log2 3 + c')} exactly.
# Assume o ~ Gaussian(mu, sd) independent of c'. Then harmonic-k amplitude of the frac(L) profile:
#   A_k = 2*log2(3) * theta*sd^2*exp(-theta^2 sd^2/2) * |phi_c(k)|,  theta = 2*pi*||k log2 3||
import numpy as np, json, re
L23=np.log2(3); S=json.load(open("spectra.json"))
sd={}; 
for line in open("summary.txt"):
    m=re.match(r"# mode (\w+) LO (\d+) .*sd\(o - K/2 ln n\) ([\d.]+)",line); sd[(m.group(1),int(m.group(2)))]=float(m.group(3))
phi={}
for line in open("phic.txt"):
    p=line.split(); phi[(p[0],int(float(p[1])))]={int(a.split(':')[0]):float(a.split(':')[1]) for a in p[2:]}
ks=[5,12,17,24,29,41,53,65,94,106]; rows=[]
for (mode,w),ph in sorted(phi.items()):
    s=sd[(mode,w)]; meas=S[f"{mode}_{w}"]["dev"]; noise=S[f"{mode}_{w}"]["noise_dev"]
    line=f"{mode:5s} 2^{w}-2^{w+2} sd_o={s:5.1f} | "
    for k in ks:
        th=2*np.pi*abs(k*L23-round(k*L23)); pred=2*L23*th*s*s*np.exp(-th*th*s*s/2)*ph[k]
        m=meas[str(k)]; rows.append((mode,w,k,pred,m,noise)); line+=f"{k}:{pred:.2f}/{m:.2f} "
    print(line)
r=np.array([(p,m) for (mo,w,k,p,m,n) in rows if m>5*n and p>0.05])
print("n points (meas>5 noise, pred>0.05):",len(r)," log10 ratio meas/pred: mean %.3f sd %.3f; corr(log) %.3f"%(np.mean(np.log10(r[:,1]/r[:,0])),np.std(np.log10(r[:,1]/r[:,0])),np.corrcoef(np.log(r[:,0]),np.log(r[:,1]))[0,1]))
for sub in ("real","brwx"):
    rr=np.array([(p,m) for (mo,w,k,p,m,n) in rows if mo==sub and m>5*n and p>0.05])
    print(sub,len(rr),"median meas/pred %.2f, IQR %.2f-%.2f"%tuple(np.percentile(rr[:,1]/rr[:,0],[50,25,75])))
json.dump(rows,open("predict.json","w"))
