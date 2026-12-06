"""Exhaustive check over all non-isomorphic trees on n vertices of Wagner Conj.1: lambda1 + mu >= sqrt(n-1)+1.
Matching number of a tree computed exactly by greedy leaf matching (optimal for forests)."""
import numpy as np, networkx as nx, math, sys, time
n=int(sys.argv[1]); bound=math.sqrt(n-1)+1; t0=time.time()
def tree_matching(G):
    G=G.copy(); m=0
    while G.number_of_edges():
        leaf=next(v for v in G if G.degree(v)==1); u=next(iter(G[leaf]))
        G.remove_nodes_from([leaf,u]); m+=1
        G.remove_nodes_from([v for v in list(G) if G.degree(v)==0])
    return m
cnt=0; viol=[]; best=(1e9,None)
for T in nx.nonisomorphic_trees(n):
    cnt+=1
    lam=np.linalg.eigvalsh(nx.to_numpy_array(T))[-1]
    if lam+ (n//2) < best[0] or lam + 1 < bound + 3:  # cheap prefilter skip not needed; compute mu
        mu=tree_matching(T); s=lam+mu
        if s<best[0]: best=(s,T,lam,mu)
        if s<bound-1e-9: viol.append((s,T))
print(f"n={n} trees={cnt} bound={bound:.6f} min lambda1+mu={best[0]:.6f} (lam={best[2]:.4f}, mu={best[3]}) violations={len(viol)} time={time.time()-t0:.0f}s")
if viol:
    s,T=min(viol,key=lambda x:x[0]); print("min violator: value",round(s,6),"degrees",sorted((d for _,d in T.degree()),reverse=True)); print("edges",sorted(T.edges()))
