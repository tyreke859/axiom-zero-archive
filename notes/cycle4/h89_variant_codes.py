"""H8.9: are aptamer-implicated codons (Yarus, Widmann & Knight 2009, Table 1) reassigned in
NCBI variant genetic codes more or less often than the other codons of the same 8 tested amino acids?
Input: gc.prt from https://ftp.ncbi.nih.gov/entrez/misc/data/gc.prt (fetched 2026-11-01 PT)."""
import re, itertools, random, math
from collections import defaultdict
txt=open('gc.prt').read()
blocks=re.findall(r'\{(.*?)\n\s*\}',txt,re.S)
b1="TTTTTTTTTTTTTTTTCCCCCCCCCCCCCCCCAAAAAAAAAAAAAAAAGGGGGGGGGGGGGGGG"
b2="TTTTCCCCAAAAGGGGTTTTCCCCAAAAGGGGTTTTCCCCAAAAGGGGTTTTCCCCAAAAGGGG"
b3="TCAGTCAGTCAGTCAGTCAGTCAGTCAGTCAGTCAGTCAGTCAGTCAGTCAGTCAGTCAGTCAG"
codons=[a+b+c for a,b,c in zip(b1,b2,b3)]
tables={}
for b in blocks:
    m=re.search(r'id (\d+)',b); aa=re.search(r'ncbieaa\s+"([^"]+)"',b); nm=re.search(r'name "([^"]+)"',b)
    if m and aa: tables[int(m.group(1))]=(nm.group(1),aa.group(1))
std=tables[1][1]
print("tables:",sorted(tables))
tested={'R','Q','H','I','L','F','W','Y'}
# implicated codons in DNA alphabet; anticodons converted to cognate codon (reverse complement)
def rc(s): return s.translate(str.maketrans('ACGU','UGCA'))[::-1]
codon_hits=['CGG','AGG','AUU']; anti_hits=['UCG','GUG','UAU','GAA','CCA','AUA','GUA']
impl={c.replace('U','T') for c in codon_hits+[rc(a) for a in anti_hits]}
print("implicated codons:",sorted(impl), len(impl))
pool=[c for c,a in zip(codons,std) if a in tested]
print("tested-aa codons:",len(pool))
assert impl<=set(pool)
re_by_codon=defaultdict(list)
for tid,(nm,aa) in sorted(tables.items()):
    if tid==1: continue
    for c,s,v in zip(codons,std,aa):
        if s!=v: re_by_codon[c].append((tid,s,v))
print("\nreassigned codons (all 64), with table ids:")
for c in codons:
    if re_by_codon[c]: print(c,std[codons.index(c)],'->',[(t,v) for t,_,v in re_by_codon[c]], 'IMPL' if c in impl else '')
def stat(S):
    return sum(1 for c in S if re_by_codon[c]), sum(len(re_by_codon[c]) for c in S)
ni=stat(impl); no=stat(set(pool)-impl)
print(f"\nimplicated (n={len(impl)}): codons ever reassigned={ni[0]}, codon-table reassignment events={ni[1]}")
print(f"other tested (n={len(pool)-len(impl)}): codons ever reassigned={no[0]}, events={no[1]}")
# exact permutation over all C(24,10) subsets
from math import comb
cnt_ge=cnt_le=tot=0; ev_ge=ev_le=0
ever={c:1 if re_by_codon[c] else 0 for c in pool}; evn={c:len(re_by_codon[c]) for c in pool}
for S in itertools.combinations(pool,len(impl)):
    a=sum(ever[c] for c in S); e=sum(evn[c] for c in S); tot+=1
    cnt_ge+= a>=ni[0]; cnt_le+= a<=ni[0]; ev_ge+= e>=ni[1]; ev_le+= e<=ni[1]
print(f"exact over {tot} subsets: P(ever>=obs)={cnt_ge/tot:.3f} P(ever<=obs)={cnt_le/tot:.3f}; P(events>=obs)={ev_ge/tot:.3f} P(events<=obs)={ev_le/tot:.3f}")
# collapse lineage non-independence crudely: count distinct (codon,new aa) pairs instead of tables
def distinct(S): return sum(len({v for _,_,v in re_by_codon[c]}) for c in S)
print("distinct (codon,new meaning) pairs: impl",distinct(impl),"other",distinct(set(pool)-impl))
# within-amino-acid comparison (Arg, Ile, Tyr, His, Phe have both kinds)
for a in 'RIHFYW':
    cs=[c for c,s in zip(codons,std) if s==a]
    print(a,[(c,'*' if c in impl else ' ',len(re_by_codon[c])) for c in cs])
