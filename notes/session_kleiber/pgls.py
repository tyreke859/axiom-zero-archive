# H6.2: PGLS (Pagel's lambda, REML) of log10 BMR on log10 mass (+ quadratic) on the BAS mammal set,
# using PHYLACINE 1.2 (Faurby et al. 2018) posterior trees ("Small_phylogeny.nex", 1000 trees; first K used).
import re, sys, numpy as np, pandas as pd
from scipy.optimize import minimize_scalar
K=int(sys.argv[1]) if len(sys.argv)>1 else 5
lines=open('phylacine_small.nex').read().split('\n')
i0=next(i for i,l in enumerate(lines) if l.strip()=='TRANSLATE')
tr={}; i=i0+1
while True:
    l=lines[i].strip().rstrip(',;'); 
    if not l: i+=1; continue
    if l.upper().startswith('TREE'): break
    k,v=l.split(None,1); tr[k]=v.strip("'"); i+=1
    if lines[i-1].strip().endswith(';'): break
trees=[l.split('=',1)[1].replace('[&R]','').strip() for l in lines if l.strip().upper().startswith('TREE')]
m=pd.read_csv('bas_mammals_used.csv'); m['species']=m.species.str.strip()
m=m.groupby('species',as_index=False).agg(M=('M','mean'),W=('W','mean'),Tb=('Tb','mean'))  # 636 unique species
m['key']=m.species.str.replace(' ','_')
names=set(tr.values()); m['in']=m.key.isin(names)
print(f'species {len(m)}, exact name match in PHYLACINE {m["in"].sum()}')
d=m[m['in']].reset_index(drop=True); idx={k:j for j,k in enumerate(d.key)}
x=np.log10(d.M.values); y=np.log10(d.W.values); n=len(d)
def vcv(nwk):
    # iterative newick parse -> for each node: depth, list of target tips beneath
    stack=[[]]; depth_stack=[]; nodes=[]  # nodes: (depth_from_root placeholder via lengths later)
    # first pass: build parent pointers and branch lengths
    par=[-1]; bl=[0.0]; tipname={}; cur=0; tok=re.findall(r'\(|\)|,|:[0-9.eE+-]+|[^(),:;]+|;',nwk)
    j=0
    while j<len(tok):
        t=tok[j]
        if t=='(':
            par.append(cur); bl.append(0.0); cur=len(par)-1
        elif t==',':
            cur=par[cur]; par.append(cur); bl.append(0.0); cur=len(par)-1
        elif t==')':
            cur=par[cur]
        elif t.startswith(':'):
            bl[cur]=float(t[1:])
        elif t==';': break
        else:
            tipname[cur]=tr.get(t.strip(),t.strip())
        j+=1
    # tokens: '(' opens a child; we created child on '(' -- fix: treat '(' as creating first child of new internal node
    return par,bl,tipname
def vcv2(nwk):
    # clean parser: node 0 = root
    tok=re.findall(r'\(|\)|,|:[0-9.eE+-]+|[^(),:;\s]+|;',nwk)
    par=[-1]; bl=[0.0]; name={}; cur=0
    for t in tok:
        if t=='(' or t==',':
            if t==',': cur=par[cur]
            par.append(cur); bl.append(0.0); cur=len(par)-1
        elif t==')': cur=par[cur]
        elif t[0]==':': bl[cur]=float(t[1:])
        elif t==';': break
        else: name[cur]=tr.get(t,t)
    N=len(par); par=np.array(par); bl=np.array(bl)
    dep=np.zeros(N)
    for v in range(1,N): dep[v]=dep[par[v]]+bl[v]   # parents always created before children
    # target tips beneath each node
    below=[[] for _ in range(N)]
    for v,nm in name.items():
        if nm in idx:
            u=v
            while u!=-1: below[u].append(idx[nm]); u=par[u]
    V=np.zeros((n,n))
    for v in range(N):   # preorder (index order) -> deeper nodes overwrite
        S=below[v]
        if len(S)>=1: V[np.ix_(S,S)]=dep[v]
    return V
def reml(lam,V,X,y):
    D=np.diag(np.diag(V)); Vl=lam*V+(1-lam)*D
    L=np.linalg.cholesky(Vl); Xi=np.linalg.solve(L,X); yi=np.linalg.solve(L,y)
    b,*_=np.linalg.lstsq(Xi,yi,rcond=None); r=yi-Xi@b; p=X.shape[1]
    s2=r@r/(n-p); XtX=Xi.T@Xi
    ll=-0.5*((n-p)*np.log(s2)+2*np.log(np.diag(L)).sum()+np.linalg.slogdet(XtX)[1])
    se=np.sqrt(np.diag(s2*np.linalg.inv(XtX)))
    return ll,b,se
X1=np.column_stack([np.ones(n),x]); X2=np.column_stack([np.ones(n),x,x**2])
rows=[]
for k in range(K):
    V=vcv2(trees[k])
    assert np.allclose(np.diag(V),np.diag(V).max(),rtol=1e-3), 'tree not ultrametric?'
    for lab,X in [('linear',X1),('quadratic',X2)]:
        o=minimize_scalar(lambda l:-reml(l,V,X,y)[0],bounds=(0,1),method='bounded')
        ll,b,se=reml(o.x,V,X,y); ll0,b0,se0=reml(0.0,V,X,y)
        rows.append(dict(tree=k,model=lab,lam=round(o.x,3),b1=b[1],se1=se[1],b2=b[2] if len(b)>2 else np.nan,se2=se[2] if len(b)>2 else np.nan))
        print(rows[-1], flush=True)
t=pd.DataFrame(rows); print(t.groupby('model')[['lam','b1','se1','b2','se2']].agg(['mean','min','max']).round(4).to_string())
print('OLS check (lambda=0) quadratic b:',np.round(b0,4))
