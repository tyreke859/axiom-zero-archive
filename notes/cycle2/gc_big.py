from gc_ms import *
rng=np.random.default_rng(7); N=10_000_000
for label,Wt in [('unweighted',None),('FH98-weighted',W_FH)]:
    C=pair_matrix(Wt); v=np.array([PR[a] for a in AAS]); nat=ms(C,v)
    s=null_sample(C,PR,N,rng); k=int((s<nat).sum())
    print(f'{label} PR sq N={N}: better={k} p={k/N:.2e}; natural={nat:.4f}',flush=True)
