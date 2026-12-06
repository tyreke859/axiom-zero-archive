"""T08 / H8.2: does a NON-selective 'grow the code by adding similar amino acids next to their parent' process
produce codes as error-robust as the standard genetic code (SGC)?

Design (my own; inspired by Massey 2008/2016 abstracts, whose full methods I could NOT access):
- Keep the SGC's 20 synonymous blocks + fixed stops (same space as Haig&Hurst/Freeland&Hurst null), so a grown code is
  directly comparable to the FH null distribution of random block permutations.
- Block graph: blocks i,j adjacent if some codon in i is one base change from some codon in j.
- Growth: start with a random amino acid in a random block. Each step pick a uniformly random frontier edge
  (assigned parent block P, unassigned neighbour block Q). Q receives an amino acid chosen from the still-unassigned
  amino acids with prob ∝ exp(-|z_sim(a) - z_sim(parent)| / T), where z_sim is a z-scored 'similarity property'.
  T -> 0: most-similar (Massey 2016-like greedy); T -> inf: uniform (should reproduce the random null exactly).
- Score: Haig-Hurst MS on polar requirement (PR), unweighted and FH98-weighted (gc_ms.pair_matrix).
- Crucial control for circularity: similarity property != scored property (KD, Hopp-Woods, mass) vs == (PR).
No selection on the score happens anywhere in the growth process.
Run: ../../.venv/bin/python gc_grow.py [ncodes]"""
import sys, numpy as np
sys.path.insert(0,'../cycle2')
from gc_ms import *            # codons, code, PR, KD, AAS, pair_matrix, ms, null_sample, W_FH
from ProtParamData import hw   # Hopp-Woods hydrophilicity (Biopython copy saved in cycle2)
from Bio.Data.IUPACData import protein_weights as MWt
MW={a:MWt[a] for a in AAS}
HW={a:hw[a] for a in AAS}
PROPS={'PR':PR,'KD':KD,'HW':HW,'MW':MW}
C0=pair_matrix(); CW=pair_matrix(W_FH)
ADJ=[[j for j in range(20) if j!=i and (C0[i,j]>0 or C0[j,i]>0)] for i in range(20)]
vPR=np.array([PR[a] for a in AAS])

def z(prop):
    v=np.array([prop[a] for a in AAS],float); return (v-v.mean())/v.std()

def grow(zs,T,rng):
    """return perm: perm[block] = index of amino acid (into AAS) assigned to that block"""
    perm=-np.ones(20,int); free=list(range(20))
    b0=rng.integers(20); a0=free.pop(rng.integers(20)); perm[b0]=a0
    for _ in range(19):
        edges=[(p,q) for p in range(20) if perm[p]>=0 for q in ADJ[p] if perm[q]<0]
        p,q=edges[rng.integers(len(edges))]
        d=np.abs(zs[free]-zs[perm[p]])
        if T==np.inf: w=np.ones(len(free))
        elif T==0: w=(d==d.min()).astype(float)
        else: w=np.exp(-(d-d.min())/T)
        k=rng.choice(len(free),p=w/w.sum()); perm[q]=free.pop(k)
    return perm

if __name__=='__main__':
    n=int(sys.argv[1]) if len(sys.argv)>1 else 4000
    rng=np.random.default_rng(20261101)
    print('block graph connected; degree range',min(map(len,ADJ)),max(map(len,ADJ)))
    nat_u=ms(C0,vPR); nat_w=ms(CW,vPR)
    nullu=null_sample(C0,PR,1_000_000,rng); nullw=null_sample(CW,PR,1_000_000,rng)
    nullu.sort(); nullw.sort()
    print(f'SGC PR MS unweighted={nat_u:.4f} (null mean {nullu.mean():.3f}); FH-weighted={nat_w:.4f} (null mean {nullw.mean():.3f})')
    rows=[]
    for sim in ['PR','KD','HW','MW']:
        zs=z(PROPS[sim])
        for T in [np.inf,1.0,0.3,0.1,0.0]:
            if T==np.inf and sim!='PR': continue
            P=np.array([grow(zs,T,rng) for _ in range(n)])
            su=ms(C0,vPR[P]); sw=ms(CW,vPR[P])
            # percentile of each grown code in the random null (fraction of random codes better)
            pu=np.searchsorted(nullu,su)/len(nullu); pw=np.searchsorted(nullw,sw)/len(nullw)
            r=dict(sim=sim,T=T,mean_u=su.mean(),med_pu=np.median(pu),f_beat_u=(su<=nat_u).mean(),
                   mean_w=sw.mean(),med_pw=np.median(pw),f_beat_w=(sw<=nat_w).mean(),
                   sgc_rank_u=(su<nat_u).mean(),sgc_rank_w=(sw<nat_w).mean(),
                   f_top1e3_w=(pw<=1e-3).mean())
            rows.append(r)
            print(f"sim={sim:2s} T={T:<4}: unweighted mean MS={r['mean_u']:.3f} median null-pct={r['med_pu']:.2e} frac>=SGC={r['f_beat_u']:.4f} | "
                  f"FH-weighted mean={r['mean_w']:.3f} median null-pct={r['med_pw']:.2e} frac>=SGC={r['f_beat_w']:.4f} frac in top1e-3={r['f_top1e3_w']:.3f}",flush=True)
    import json; json.dump(rows,open('gc_grow_rows.json','w'),default=float,indent=0)
