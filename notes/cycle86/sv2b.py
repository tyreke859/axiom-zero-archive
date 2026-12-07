import numpy as np
from sv import haarF, primepowers, z, dl, I0, W, th
TG=np.geomspace(10,200,60)
def pmin(F,st):
    for j in range(1,len(F)-1):
        if st[j]>=8 and F[j]<F[j-1] and F[j]<=F[j+1]:
            y0,y1,y2=np.log(F[j-1:j+2]); x0,x1,x2=st[j-1:j+2]
            A=np.polyfit([x0,x1,x2],[y0,y1,y2],2); return -A[1]/(2*A[0])
SL=np.arange(2,402,2)
rng=np.random.default_rng(86)
for wi in (0,11):
    i0=I0[wi]; zz=z[i0:i0+W]; x=dl[i0:i0+W]+0.5; rho=np.log(np.median(zz)/(2*np.pi))/(2*np.pi); st=SL/rho
    Fz=haarF(x-x.mean(),SL); lz=np.interp(np.log(TG),np.log(st),np.log(Fz*st))
    out=f"w{wi+1}: zeros interp-min {pmin(Fz,st):.2f}"
    for X in (10,100,1e4):
        pp=primepowers(X); M=np.zeros(W)
        for j in range(0,len(pp),200):
            b=pp[j:j+200]; M+=(np.sin(np.outer(zz,b[:,0]))*b[:,1]).sum(1)
        M/=np.pi; Fm=haarF(M-M.mean(),SL); lm=np.interp(np.log(TG),np.log(st),np.log(Fm*st))
        r=np.exp(lm-lz)
        out+=f" | X={X:g}: min {pmin(Fm,st):.2f}, detrended corr {np.corrcoef(lz,lm)[0,1]:.3f}, Fm/Fz on 10-200t median {np.median(r):.3f} range {r.min():.3f}-{r.max():.3f}"
    # null: random phases for the same prime-power frequencies/amplitudes (X=100): does ANY such sum match?
    pp=primepowers(100); ph=rng.uniform(0,2*np.pi,len(pp)); M=(np.sin(np.outer(zz,pp[:,0])+ph)*pp[:,1]).sum(1)/np.pi
    Fr=haarF(M-M.mean(),SL); lr=np.interp(np.log(TG),np.log(st),np.log(Fr*st))
    out+=f" | random-phase X=100: detrended corr {np.corrcoef(lz,lr)[0,1]:.3f}, ratio range {np.exp(lr-lz).min():.3f}-{np.exp(lr-lz).max():.3f}"
    # null 2: GUE-like - shift frequencies by 3% (wrong primes)
    M=(np.sin(np.outer(zz,pp[:,0]*1.03))*pp[:,1]).sum(1)/np.pi; Fw=haarF(M-M.mean(),SL); lw=np.interp(np.log(TG),np.log(st),np.log(Fw*st))
    out+=f" | freq x1.03 X=100: min {pmin(Fw,st):.2f}, detrended corr {np.corrcoef(lz,lw)[0,1]:.3f}"
    print(out)
