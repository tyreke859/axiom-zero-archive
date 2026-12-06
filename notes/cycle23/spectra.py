import numpy as np, json
l2=np.log(2); L23=np.log2(3)
ks=[1,2,3,5,7,12,13,17,24,29,41,53,65,94,106]
out={}
def amp(m,s):
    N=len(m); F=np.fft.rfft(m-m.mean())/N*2
    noise=np.sqrt(2*np.mean(s**2)/N)
    return np.abs(F),noise
for f in ["real_%d"%w for w in (10,15,20,30,40,50,60)]+["brwx_%d"%w for w in (10,20,40,60)]+["brw_%d"%w for w in (10,20,40,60)]:
    d=np.loadtxt(f+".txt"); dev,sdev,o,so,c,sc=d[:,1],d[:,2],d[:,3],d[:,4],d[:,5],d[:,6]
    Ad,nd=amp(dev,sdev); Ao,no=amp(o*L23,so*L23); Ac,nc=amp(c/l2,sc/l2)
    top=list(np.argsort(Ad[1:120])[::-1][:6]+1)
    out[f]=dict(noise_dev=round(nd,4),top=[(int(k),round(float(Ad[k]),3)) for k in top],
       dev={k:round(float(Ad[k]),3) for k in ks}, o_part={k:round(float(Ao[k]),3) for k in ks}, c_part={k:round(float(Ac[k]),4) for k in ks},
       ptp_dev=round(float(dev.max()-dev.min()),3), ptp_c=round(float((c.max()-c.min())/l2),4))
    print(f, "noise",out[f]["noise_dev"],"top",out[f]["top"],"ptp dev",out[f]["ptp_dev"],"ptp c/ln2",out[f]["ptp_c"])
    print("   dev :",out[f]["dev"]); print("   o   :",out[f]["o_part"]); print("   c   :",out[f]["c_part"])
json.dump(out,open("spectra.json","w"),indent=1,default=str)
# distance of k*log2(3) to nearest integer
for k in ks: print(k, round(abs(k*L23-round(k*L23)),4))
