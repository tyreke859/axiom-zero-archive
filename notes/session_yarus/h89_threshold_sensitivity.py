"""Sensitivity of E039's H8.9 count to the significance rule used to define the implicated set.
Uses table1.tsv (this session) and the reassignment flags from notes/cycle4/h89_variant_codes.out
(codons ever reassigned among the 24 tested-aa codons: AGA, AGG, AUA, CUU, CUC, CUA, CUG, UUA)."""
import csv, math
from scipy.stats import hypergeom
rows=list(csv.DictReader(open('table1.tsv'),delimiter='\t'))
f=lambda s: None if s=='-' else float(s)
rc=lambda s: s[::-1].translate(str.maketrans('ACGU','UGCA'))
ever={'AGA','AGG','AUA','CUU','CUC','CUA','CUG','UUA'}
pool=[r['codon'] for r in rows]; assert len(pool)==24
ntested=sum(1 for r in rows for k in ('Pc','Pa') if f(r[k]) is not None)
rules={
 'paper: per-aa CorrP<=0.01': lambda r,side: f(r['CorrP'+side]) is not None and f(r['CorrP'+side])<=0.01,
 f'study-wide Sidak over {ntested} triplets, alpha 0.01': lambda r,side: f(r['P'+side]) is not None and 1-(1-f(r['P'+side]))**ntested<=0.01,
 'uncorrected P<=0.01': lambda r,side: f(r['P'+side]) is not None and f(r['P'+side])<=0.01,
 'per-aa CorrP<=0.05': lambda r,side: f(r['CorrP'+side]) is not None and f(r['CorrP'+side])<=0.05,
 'codon column only (CorrP<=0.01)': lambda r,side: side=='c' and f(r['CorrPc']) is not None and f(r['CorrPc'])<=0.01,
 'anticodon column only (CorrP<=0.01)': lambda r,side: side=='a' and f(r['CorrPa']) is not None and f(r['CorrPa'])<=0.01,
}
print("tested triplets (non-dash):",ntested)
for name,rule in rules.items():
    S=set()
    for r in rows:
        if rule(r,'c'): S.add(r['codon'])
        if rule(r,'a'): S.add(r['codon'])   # anticodon hit -> its cognate codon (same row)
    k=len(S&ever); n=len(S)
    ple=hypergeom.cdf(k,24,len(ever),n); pge=hypergeom.sf(k-1,24,len(ever),n)
    print(f"{name}: n={n} set={sorted(S)} ever-reassigned {k}/{n} vs {len(ever)-k}/{24-n}; P(<=)={ple:.3f} P(>=)={pge:.3f}")
