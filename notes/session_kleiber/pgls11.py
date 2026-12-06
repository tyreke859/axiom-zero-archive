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
names=set(tr.values())
syn=pd.read_csv('phylacine_synonyms.csv')
syn=syn[syn['Binomial.1.2'].isin(names)]
mp={}
for gcol,scol in [('Genus.1.1','Species.1.1'),('Genus.1.0','Species.1.0'),('EltonTraits.1.0.Genus','EltonTraits.1.0.Species'),('IUCN.2016.3.Genus','IUCN.2016.3.Species')]:
    for B,g,sp in zip(syn['Binomial.1.2'],syn[gcol],syn[scol]):
        if isinstance(g,str) and isinstance(sp,str): mp.setdefault(f'{g}_{sp}',B)
def res(k): return k if k in names else mp.get(k)
m['tip']=m.key.map(res); print('exact',m.key.isin(names).sum(),' resolved incl. synonyms',m.tip.notna().sum(),' of',len(m))
m=m[m.tip.notna()]
dup=m.tip.duplicated(keep=False); print('tips hit by >1 BAS species (averaged):',dup.sum())
m=m.groupby('tip',as_index=False).agg(M=('M','mean'),W=('W','mean'),Tb=('Tb','mean'))
bases=dict(zip(syn['Binomial.1.2'],syn['Bases'])); m['gen']=m.tip.map(bases).fillna(0)>0
print('with sequence data (Bases>0):',m.gen.sum())
full=m.copy()
def setup(dd):
    global d,idx,x,y,n
    d=dd.reset_index(drop=True); idx={k:j for j,k in enumerate(d.tip)}; x=np.log10(d.M.values); y=np.log10(d.W.values); n=len(d)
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

o=pd.read_csv('gbif_orders.csv'); syn2=pd.read_csv('phylacine_synonyms.csv')
ordmap=dict(zip(syn2['Binomial.1.2'],syn2['Order.1.2']))
full['order']=full.tip.map(ordmap)
print(full.order.value_counts().head(12).to_dict())

def ml(lam,V,X,y):
    D=np.diag(np.diag(V)); Vl=lam*V+(1-lam)*D
    L=np.linalg.cholesky(Vl); Xi=np.linalg.solve(L,X); yi=np.linalg.solve(L,y)
    b,*_=np.linalg.lstsq(Xi,yi,rcond=None); r=yi-Xi@b; s2=r@r/n
    return -0.5*(n*np.log(2*np.pi*s2)+n+2*np.log(np.diag(L)).sum()),b

from scipy.stats import chi2
# H6.7: block-diagonal model over the 8 orders with n>=15: each order has own intercept, lambda_g, sigma2_g.
# M1: own slope per order; M0: common slope. LRT df=7. Between-order covariance ignored (absorbed by intercepts, approx.).
setup(full); o_=d.order.values; big=[g for g,c in pd.Series(o_).value_counts().items() if c>=15]
def blk_ll(Vg,yg,xg,lam,beta=None):
    ng=len(yg); D=np.diag(np.diag(Vg)); L=np.linalg.cholesky(lam*Vg+(1-lam)*D)
    X=np.column_stack([np.ones(ng),xg]) if beta is None else np.ones((ng,1)); yy=yg if beta is None else yg-beta*xg
    Xi=np.linalg.solve(L,X); yi=np.linalg.solve(L,yy); b,*_=np.linalg.lstsq(Xi,yi,rcond=None); r=yi-Xi@b; s2=r@r/ng
    return -0.5*(ng*np.log(2*np.pi*s2)+ng+2*np.log(np.diag(L)).sum()), b
def prof(Vg,yg,xg,beta=None):
    op=minimize_scalar(lambda l:-blk_ll(Vg,yg,xg,l,beta)[0],bounds=(0,0.999),method='bounded'); return -op.fun,op.x,blk_ll(Vg,yg,xg,op.x,beta)[1]

# control: same 8 orders, block-diagonal V, but SHARED lambda and sigma2 (isolates effect of order-specific variance params)
keep=np.isin(o_,big); ok=np.asarray(o_[keep],dtype=object); yk=y[keep]; xk=x[keep]-x[keep].mean(); nk=keep.sum()
Dk=pd.get_dummies(pd.Series(ok)).values.astype(float)
X0=np.column_stack([Dk,xk]); X1=np.column_stack([Dk]+[(ok==g)*xk for g in big])
def mlfull(lam,Vb,X):
    D=np.diag(np.diag(Vb)); L=np.linalg.cholesky(lam*Vb+(1-lam)*D); Xi=np.linalg.solve(L,X); yi=np.linalg.solve(L,yk)
    b,*_=np.linalg.lstsq(Xi,yi,rcond=None); r=yi-Xi@b; s2=r@r/nk; return -0.5*(nk*np.log(2*np.pi*s2)+nk+2*np.log(np.diag(L)).sum()),b

from scipy.stats import chi2
for k in range(3):
    V=vcv2(trees[k]); Vk=V[np.ix_(keep,keep)]; same=(ok[:,None]==ok[None,:]); Vb=np.where(same,Vk,0.0)
    r0=minimize_scalar(lambda l:-mlfull(l,Vb,X0)[0],bounds=(0,0.999),method='bounded'); lshared=-r0.fun
    blocks=[(g,V[np.ix_(np.where(o_==g)[0],np.where(o_==g)[0])],y[o_==g],x[o_==g]) for g in big]
    f=lambda be: -sum(prof(Vg,yg,xg,be)[0] for g,Vg,yg,xg in blocks); op=minimize_scalar(f,bounds=(0.4,1.0),method='bounded'); lspec=-op.fun
    LR=2*(lspec-lshared); df=2*len(big)-2
    print(f'tree{k}: common-slope models  shared λ,σ² logL={lshared:.1f} (p=10)  order-specific λ,σ² logL={lspec:.1f} (p=24)  LR={LR:.1f} df={df} p={chi2.sf(LR,df):.3g}  ΔAIC(spec-shared)={-2*lspec+48-(-2*lshared+20):.1f}')
