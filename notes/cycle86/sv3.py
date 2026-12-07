import numpy as np
from sv import primepowers, z, dl, I0, W
for wi in (0,11):
    i0=I0[wi]; zz=z[i0:i0+W]; x=dl[i0:i0+W]+0.5
    out=f"w{wi+1} t~{np.median(zz):.0f} var(delta) {x.var():.4f}"
    for X in (10,100,1e4):
        pp=primepowers(X); M=np.zeros(W)
        for j in range(0,len(pp),200):
            b=pp[j:j+200]; M+=(np.sin(np.outer(zz,b[:,0]))*b[:,1]).sum(1)
        M/=np.pi; r=np.corrcoef(x,M)[0,1]
        diag=np.sum((pp[:,1]/np.pi)**2)/2
        out+=f" | X={X:g}: corr^2 {r**2:.3f}, var(M)/var(d) {M.var()/x.var():.3f}, diagonal sum a^2/2 / var(d) {diag/x.var():.3f}, regression slope {np.polyfit(M,x,1)[0]:.3f}"
    print(out)
