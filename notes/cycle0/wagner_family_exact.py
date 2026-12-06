"""Exact analysis of the Wagner Conj 2.1 violators: two stars K_{1,a}, K_{1,b} whose centres are joined through one middle vertex.
n = a+b+3, matching number mu = 2. lambda1^2 = x is the largest root of 1 = 1/(x-a) + 1/(x-b)."""
import sympy as sp, numpy as np, networkx as nx
x=sp.symbols('x',positive=True)
def lam(a,b):
    r=sp.solve(sp.Eq((x-a)+(x-b),(x-a)*(x-b)),x); return sp.sqrt(max(r,key=lambda t:float(t)))
def numeric(a,b):
    G=nx.Graph(); G.add_edges_from([('m','c1'),('m','c2')]+[('c1',f'u{i}') for i in range(a)]+[('c2',f'v{i}') for i in range(b)])
    return max(np.linalg.eigvalsh(nx.to_numpy_array(G))), len(nx.max_weight_matching(G,maxcardinality=True)), G.number_of_nodes()
for a,b in [(7,7),(8,7),(8,8),(9,8)]:
    L=sp.nsimplify(lam(a,b)); ln,mu,n=numeric(a,b); bound=sp.sqrt(n-1)+1
    print(f"a={a} b={b} n={n} mu={mu} lambda1={sp.simplify(L)} ~{float(L):.6f} (numeric {ln:.6f})  lambda1+mu={float(L)+mu:.6f}  bound={float(bound):.6f}  violates={float(L)+mu<float(bound)-1e-12}")
a=sp.symbols('a',positive=True)
print("symmetric a=b: lambda1^2 = a+2; violation iff sqrt(a+2)+2 < sqrt(2a+2)+1 <=> (a-7)(a+1)>0 <=> a>7:", sp.factor(sp.expand((a-1)**2-4*(a+2))))
