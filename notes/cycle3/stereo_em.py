"""Cycle 3 / T08: do the amino acids with reported RNA-aptamer codon/anticodon associations (Yarus 2017, PMC5492135:
R, I (codon+anticodon), H, F, W, Y (anticodon only); Q, L tested, none found) sit in better- or worse-placed SGC blocks
for error minimisation? And does fixing them at their SGC positions change the SGC's significance among the remaining codes?
Same model as E020/E026: 20 SGC blocks, stops excluded, FH98 weights or unweighted, PR or KD.
Run: ../../.venv/bin/python stereo_em.py"""
import sys, itertools, numpy as np
sys.path.insert(0,'../cycle2')
from gc_ms import *
STEREO=list('RIHFWY')
C0=pair_matrix(); CW=pair_matrix(W_FH)
idx={a:i for i,a in enumerate(AAS)}
Sidx=np.array([idx[a] for a in STEREO])
def L_of(C): return np.diag(C.sum(0)+C.sum(1))-(C+C.T)
def msq(C,X): L=L_of(C); return np.einsum('ni,ij,nj->n',X,L,X)
rng=np.random.default_rng(3)
combos=np.array(list(itertools.combinations(range(20),6)))
for pname,P in [('PR',PR),('KD',KD)]:
  v=np.array([P[a] for a in AAS],float)
  for cname,C in [('unweighted',C0),('FH-weighted',CW)]:
    S=C+C.T; ci=0.5*(S*(v[:,None]-v[None,:])**2).sum(1)
    X=v[np.argsort(rng.random((200000,20)),axis=1)]
    cn=np.array([0.5*(S[i][None,:]*(X[:,[i]]-X)**2).sum(1).mean() for i in range(20)])
    lr=np.log(ci/cn)
    m_st=lr[Sidx].mean(); allm=lr[combos].mean(1)
    frac_le=np.mean(allm<=m_st)
    nat=ms(C,v); null=msq(C,X); p_full=np.mean(null<=nat); z_full=(null.mean()-nat)/null.std()
    # conditional: fix a 6-set at SGC positions, permute the other 14 values among the other 14 blocks
    def cond(fix,N=100000):
      free=np.setdiff1d(np.arange(20),fix)
      Y=np.tile(v,(N,1)); Y[:,free]=v[free][np.argsort(rng.random((N,14)),axis=1)]
      nl=msq(C,Y); return np.mean(nl<=nat),(nl.mean()-nat)/nl.std()
    p_st,z_st=cond(Sidx,200000)
    ctrl=[cond(combos[k],50000)[1] for k in rng.choice(len(combos),200,replace=False)]
    print(f"\n== {pname} {cname}: full p={p_full:.2e} z={z_full:.2f}")
    print("  log(SGC/null) per stereo aa:", {a:round(float(lr[idx[a]]),3) for a in STEREO})
    print(f"  mean log ratio stereo={m_st:.3f} vs all-20 mean={lr.mean():.3f}; fraction of all 38760 6-sets with mean <= stereo: {frac_le:.3f}")
    print(f"  fix stereo set, permute other 14: p={p_st:.2e} z={z_st:.2f}; random-6-set controls z: median {np.median(ctrl):.2f}, range {min(ctrl):.2f}-{max(ctrl):.2f}, frac >= stereo z {np.mean(np.array(ctrl)>=z_st):.2f}")
