"""T01 Cycle 0: try to reproduce Wagner (arXiv:2104.14516) Conjecture 1 counterexample with plain local search
(no neural net): find connected G on n=19 vertices with lambda1(A) + matching_number(G) < sqrt(n-1) + 1."""
import numpy as np, networkx as nx, random, math, sys
n = int(sys.argv[1]) if len(sys.argv) > 1 else 19
bound = math.sqrt(n-1) + 1
def score(G):
    lam = max(np.linalg.eigvalsh(nx.to_numpy_array(G)))
    mu = len(nx.max_weight_matching(G, maxcardinality=True))
    return lam + mu, lam, mu
random.seed(0); best = None
for restart in range(40):
    G = nx.random_labeled_tree(n, seed=random.randrange(10**9)) if hasattr(nx,'random_labeled_tree') else nx.random_tree(n, seed=random.randrange(10**9))
    s = score(G)[0]
    for it in range(1500):
        H = G.copy()
        u, v = random.sample(range(n), 2)
        if H.has_edge(u, v): H.remove_edge(u, v)
        else: H.add_edge(u, v)
        if not nx.is_connected(H): continue
        t = score(H)[0]
        if t <= s: G, s = H, t
    if best is None or s < best[0]: best = (s, G)
    if s < bound - 1e-9: break
s, lam, mu = score(best[1])
print(f"n={n} bound={bound:.6f} best lambda1+mu={s:.6f} (lambda1={lam:.6f}, mu={mu}) -> {'COUNTEREXAMPLE' if s < bound-1e-9 else 'none found'}")
print("degree sequence:", sorted((d for _, d in best[1].degree()), reverse=True), "edges:", best[1].number_of_edges())
