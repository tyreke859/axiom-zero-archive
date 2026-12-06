"""Within-amino-acid (stratified) exact test for H8.9: permute 'implicated' labels only within each
amino acid, keeping how many codons per aa are implicated. Removes the between-aa confound
(e.g. Leu: 1 site, 0 implicated, 4/6 codons reassigned -- all CUN changes come from table 3, one lineage)."""
import itertools
impl={'AGG','AUA','AUU','CAC','CGA','CGG','UAC','UAU','UGG','UUC'}
ever={'AGA','AGG','AUA','CUU','CUC','CUA','CUG','UUA'}
aa={'R':['CGU','CGC','CGA','CGG','AGA','AGG'],'Q':['CAA','CAG'],'H':['CAU','CAC'],'I':['AUU','AUC','AUA'],
    'L':['UUA','UUG','CUU','CUC','CUA','CUG'],'F':['UUU','UUC'],'W':['UGG'],'Y':['UAU','UAC']}
obs=len(impl&ever)
dist=[0]
for a,cs in aa.items():
    k=len(impl&set(cs)); new=[]
    opts=[sum(c in ever for c in S) for S in itertools.combinations(cs,k)]
    # convolve
    from collections import Counter
    cnt=Counter(opts); tot=sum(cnt.values())
    dist=[(d+v,p*n/tot) for d,p in (dist if isinstance(dist[0],tuple) else [(0,1.0)]) for v,n in cnt.items()]
from collections import defaultdict
agg=defaultdict(float)
for v,p in dist: agg[v]+=p
print("null distribution of #implicated-and-reassigned:",{k:round(v,4) for k,v in sorted(agg.items())})
print("observed",obs,"P(<=)",round(sum(p for v,p in agg.items() if v<=obs),4),"P(>=)",round(sum(p for v,p in agg.items() if v>=obs),4))
print("expected under within-aa null:",round(sum(v*p for v,p in agg.items()),3))
