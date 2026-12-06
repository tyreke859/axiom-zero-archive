"""T08 / H8.1: per-block structure of the SGC's PR error robustness (same model as E020).
(1) Contribution of each block: c_i = 1/2 * sum_j (C_ij + C_ji)(x_i - x_j)^2 (so sum_i c_i = MS), SGC vs null mean.
(2) Leave-one-block-out: zero block i's rows/cols in C (its codons' changes ignored, as if they were stops), recompute
    SGC MS and the same 1,000,000 random permutations -> p (MS_null <= MS_SGC) and z = (mean_null - MS_SGC)/sd_null.
MS computed as quadratic form x^T L x, L = diag(rowsum+colsum) - (C + C^T) (identical to gc_ms.ms; checked below).
Run: ../../.venv/bin/python gc_block.py"""
import sys, numpy as np
sys.path.insert(0,'../cycle2')
from gc_ms import *
C0=pair_matrix(); CW=pair_matrix(W_FH)
PROP=KD if (len(sys.argv)>1 and sys.argv[1]=='KD') else PR
v=np.array([PROP[a] for a in AAS])
rng=np.random.default_rng(20261101); N=1_000_000
X=v[np.argsort(rng.random((N,20)),axis=1)]
def L_of(C): return np.diag(C.sum(0)+C.sum(1))-(C+C.T)
def msq(C,X): L=L_of(C); return np.einsum('ni,ij,nj->n',X,L,X)
for name,C in [('unweighted',C0),('FH-weighted',CW)]:
    assert abs(msq(C,v[None])[0]-ms(C,v))<1e-9 and np.allclose(msq(C,X[:5]),ms(C,X[:5]))
    nat=ms(C,v); null=msq(C,X)
    print(f"\n== {name}: SGC MS={nat:.4f}, null mean={null.mean():.4f} sd={null.std():.4f}, p={np.mean(null<=nat):.2e}, z={(null.mean()-nat)/null.std():.2f}")
    # (1) per-block contributions
    S=C+C.T; ci=0.5*(S*(v[:,None]-v[None,:])**2).sum(1)
    # null expectation of block-i contribution: E over random permutations of 0.5*sum_j S_ij (X_i - X_j)^2
    Xs=X[:200000]; cn=np.array([0.5*(S[i][None,:]*(Xs[:,[i]]-Xs)**2).sum(1).mean() for i in range(20)])
    print(" block  aa  SGC contrib  null mean  SGC/null   | leave-out: SGC MS  p        z")
    rows=[]
    for i in range(20):
        Ci=C.copy(); Ci[i,:]=0; Ci[:,i]=0
        nat_i=ms(Ci,v); null_i=msq(Ci,X)
        rows.append((AAS[i],ci[i],cn[i],ci[i]/cn[i],nat_i,np.mean(null_i<=nat_i),(null_i.mean()-nat_i)/null_i.std()))
    for r in sorted(rows,key=lambda r:r[3]):
        print(f"  {r[0]:>4}  {r[1]:10.4f}  {r[2]:9.4f}  {r[3]:8.3f}   |  {r[4]:8.4f}  {r[5]:.2e}  {r[6]:.2f}")
