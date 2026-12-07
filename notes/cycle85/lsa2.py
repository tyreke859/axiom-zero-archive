import numpy as np, gzip
z=np.loadtxt(gzip.open('/workspace/axiom-zero/notes/cycle72/zeros6.gz'))
th=lambda t: t/2*np.log(t/(2*np.pi))-t/2-np.pi/8+1/(48*t)+7/(5760*t**3)
dl=th(z)/np.pi+1-np.arange(1,len(z)+1)
S=np.arange(2,61,2)
def haarF(x,S):
    c=np.concatenate([[0],np.cumsum(x)]); out=[]
    for s in S:
        h=s//2; i=np.arange(0,len(x)-s+1); out.append(np.sqrt(np.mean(((c[i+s]-c[i+h])-(c[i+h]-c[i]))**2))/h)
    return np.array(out)
W=90000
print('fine grid s=2..60 step 2; s* = interpolated scale where local log-slope first < -0.25; min location of F')
rows=[]
for i0 in np.linspace(10000,len(z)-W-1,12).astype(int):
    x=dl[i0:i0+W]; F=haarF(x,S); tm=np.median(z[i0:i0+W]); rho=np.log(tm/(2*np.pi))/(2*np.pi)
    ls=np.diff(np.log(F))/np.diff(np.log(S)); mid=np.sqrt(S[1:]*S[:-1]); k=np.where(ls<-0.25)[0][0]
    # linear interp in log s between mid[k-1], mid[k]
    s_star=np.exp(np.interp(-0.25,[ls[k],ls[k-1]],[np.log(mid[k]),np.log(mid[k-1])]))
    jmin=np.argmin(F[:20]); rows.append((tm,rho,s_star,S[jmin]))
    print(f"t~{tm:9.0f} density {rho:.3f}/unit-t  s*={s_star:5.2f} spacings = {s_star/rho:5.2f} t-units; first local min of F at s={S[jmin]} ({S[jmin]/rho:5.2f} t-units); 2*2pi/ln2={2*2*np.pi/np.log(2):.2f}")
r=np.array(rows)
print('s* ratio last/first',(r[-1,2]/r[0,2]).round(3),' density ratio',(r[-1,1]/r[0,1]).round(3))
print('s* in t-units: mean',(r[:,2]/r[:,1]).mean().round(3),'sd',(r[:,2]/r[:,1]).std().round(3), ' corr(s*_t, t)',np.corrcoef(r[:,2]/r[:,1],np.log(r[:,0]))[0,1].round(2))
# control: replace zeros by delta from GUE-like? use shuffled spacings (destroys correlations)
rng=np.random.default_rng(3); x=dl[10000:100000]; s=np.diff(x+np.arange(len(x))); sh=rng.permutation(s); xs=np.concatenate([[0],np.cumsum(sh)]); xs=xs-np.arange(len(xs))
F=haarF(xs-xs.mean(),S); print('shuffled-spacings control local slopes', np.round(np.diff(np.log(F))/np.diff(np.log(S)),2)[:10].tolist())
