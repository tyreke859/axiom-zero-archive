
import numpy as np, gzip
from scipy.stats import spearmanr, rankdata
z=np.loadtxt(gzip.open("../cycle72/zeros6.gz"))
th=lambda t: t/2*np.log(t/(2*np.pi))-t/2-np.pi/8+1/(48*t)+7/(5760*t**3)
u=th(z)/np.pi+1
def movvar(v,B):
    c=np.concatenate([[0],np.cumsum(v)]); m=(c[B:]-c[:-B])/B
    return np.var(m)/(np.var(v)/B)
W=90000; starts=list(range(10000,2001000-W,W))
S=[np.diff(u[i0:i0+W+1]) for i0 in starts]
L=np.array([np.log(np.median(z[i0:i0+W])/(2*np.pi))/(2*np.pi*np.log(2)) for i0 in starts])
ref=np.sort(np.concatenate(S))   # pooled reference marginal
def qmap(s):
    q=(rankdata(s)-0.5)/len(s)
    return q, np.quantile(ref,q)
funcs={
 "s^2 raw":lambda s,q,m:s**2,
 "s^2 matched":lambda s,q,m:m**2,
 "1[s<0.5] raw":lambda s,q,m:(s<0.5)*1.,
 "1[q<p0] matched":lambda s,q,m:(q<P0)*1.,
 "1[s>1.5] raw":lambda s,q,m:(s>1.5)*1.,
 "1[q>p1] matched":lambda s,q,m:(q>P1)*1.,
 "s raw":lambda s,q,m:s,
 "s matched":lambda s,q,m:m,
 "q (rank)":lambda s,q,m:q,
}
P0=np.mean(ref<0.5); P1=np.mean(ref>1.5)
print("pooled P(s<0.5)",round(P0,4),"P(s>1.5)",round(P1,4))
# marginal drift itself
v=np.array([np.var(s) for s in S]); p05=np.array([np.mean(s<0.5) for s in S])
print("marginal drift: var s low->high",v[0].round(4),v[-1].round(4),"spearman",np.round(spearmanr(L,v)[0],2),"| P(s<0.5)",p05[0].round(4),p05[-1].round(4))
out={}
for B in (100,1000):
  for k,f in funcs.items():
    col=[]
    for s in S:
        q,m=qmap(s); col.append(movvar(f(s,q,m),B))
    col=np.array(col); rho,p=spearmanr(L,col); rt,pt=spearmanr(L[4:],col[4:])
    print(f"B={B:5d} {k:18s} first {col[0]:.4f} last {col[-1]:.4f} hi-mean {col[L>2.6].mean():.4f}±{col[L>2.6].std(ddof=1):.4f} rho {rho:+.2f} (p {p:.3f}) trimmed {rt:+.2f} (p {pt:.3f})")
    out[(k,B)]=col
np.save("h284_cols.npy",np.array([out[k] for k in out]))
# shuffle-within-window control on matched s^2: block-shuffle by 1000-blocks keeps within-block correlation; full shuffle ->1
rng=np.random.default_rng(73)
s=S[0]; q,m=qmap(s); print("control full shuffle matched s^2 B=1000:",round(movvar(rng.permutation(m**2),1000),3))

