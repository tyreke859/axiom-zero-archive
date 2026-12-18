"""Cycle 119 LS-4: word-frequency Zipf exponent within books vs pooled corpus (aggregation drift analogue of T43)."""
import re, glob, collections, numpy as np
def body(t):
    s=re.search(r"\*\*\* START OF (THE|THIS) PROJECT GUTENBERG.*?\*\*\*",t,flags=re.S)
    e=re.search(r"\*\*\* END OF (THE|THIS) PROJECT GUTENBERG",t)
    return t[s.end():e.start()] if s and e else t
def counts(t):
    return collections.Counter(re.findall(r"[a-z]+(?:'[a-z]+)?", body(t).lower()))
def zeta_rank(c,k=1000):
    f=np.array(sorted(c.values(),reverse=True),float)
    k=min(k,len(f)); r=np.arange(1,k+1)
    b=np.polyfit(np.log10(r),np.log10(f[:k]),1)[0]; return -b
def zeta_gi(c,k=1000):
    # Gabaix-Ibragimov: log(rank-1/2) on log size, slope = -zeta
    f=np.array(sorted(c.values(),reverse=True),float); k=min(k,len(f)); r=np.arange(1,k+1)
    return -np.polyfit(np.log10(f[:k]),np.log10(r-0.5),1)[0]
books={}
for fn in sorted(glob.glob('pg*.txt')):
    t=open(fn,encoding='utf-8',errors='ignore').read()
    c=counts(t); books[fn]=c
pool=collections.Counter()
for c in books.values(): pool.update(c)
rows=[]
for fn,c in books.items():
    N=sum(c.values()); rows.append((fn,N,len(c),zeta_rank(c),zeta_gi(c)))
for r in rows: print("%s tokens=%7d types=%6d zeta_rank=%0.3f zeta_GI=%0.3f"%r)
zr=np.array([r[3] for r in rows]); zg=np.array([r[4] for r in rows]); Ns=np.array([r[1] for r in rows])
print(f"\nbooks n={len(rows)}; within-book zeta_rank mean {zr.mean():.4f} sd {zr.std(ddof=1):.4f}; zeta_GI mean {zg.mean():.4f}")
print(f"pooled corpus tokens={sum(pool.values())} types={len(pool)} zeta_rank={zeta_rank(pool):.4f} zeta_GI={zeta_gi(pool):.4f}")
print(f"drift pooled - mean within = {zeta_rank(pool)-zr.mean():+.4f} (rank) ; {zeta_gi(pool)-zg.mean():+.4f} (GI)")
# token-weighted mean
print(f"token-weighted mean within zeta_rank = {np.average(zr,weights=Ns):.4f}")
print("corr(zeta_rank, log10 tokens) = %.3f"%np.corrcoef(zr,np.log10(Ns))[0,1])
for k in (100,300,3000):
    a=np.array([zeta_rank(c,k) for c in books.values()]); print(f"k={k}: mean within {a.mean():.4f}, pooled {zeta_rank(pool,k):.4f}, diff {zeta_rank(pool,k)-a.mean():+.4f}")
# equal-token comparison: pool vs each book truncated? Instead compare pooled to largest books
big=[r for r in rows if r[1]>300000]; print('books >300k tokens:',len(big),'mean within',np.mean([r[3] for r in big]).round(4))
