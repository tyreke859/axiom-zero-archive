from gc_ms import *
rng=np.random.default_rng(11)
def hill(C,v,perm):
    cur=ms(C,v[perm]); improved=True
    while improved:
        improved=False
        for i in range(20):
            for j in range(i+1,20):
                p=perm.copy(); p[i],p[j]=p[j],p[i]; m=ms(C,v[p])
                if m<cur-1e-12: perm,cur,improved=p,m,True
    return perm,cur
for label,Wt in [('unweighted',None),('FH98-weighted',W_FH)]:
  C=pair_matrix(Wt)
  for name,prop in [('PR',PR),('KD',KD)]:
    v=np.array([prop[a] for a in AAS]); nat=ms(C,v)
    s=null_sample(C,prop,200000,rng); best=None; bests=[]
    for r in range(60):
        p,m=hill(C,v,rng.permutation(20)); bests.append(m)
        if best is None or m<best[1]: best=(p,m)
    # also hill-climb starting from the natural code
    pn,mn=hill(C,v,np.arange(20))
    opt=min(best[1],mn)
    frac=(s.mean()-nat)/(s.mean()-opt)
    print(f'{label} {name}: random mean={s.mean():.4f} natural={nat:.4f} best found={opt:.4f} (distinct local optima among 60 starts: {len(set(np.round(bests,6)))}); natural-start local opt={mn:.4f}; fraction of way random->best = {frac:.3f}',flush=True)
    if label=='unweighted' and name=='PR':
        bp=best[0] if best[1]<=mn else pn
        print('  best code block->aa:',{AAS[i]:AAS[bp[i]] for i in range(20)})
        print('  swaps from natural to natural-start local optimum:',{AAS[i]:AAS[pn[i]] for i in range(20) if pn[i]!=i})
