import re
from minor import M
J=open('/workspace/axiom-zero/journal.md').read()
parts=re.split(r'(?m)^(?=#+ *E(\d{3})\b)',J)
# build entry text map
ent={}
idx=[(m.start(),m.group(1)) for m in re.finditer(r'(?m)^#+ *E(\d{3})\b',J)]
for i,(s,k) in enumerate(idx):
    e=idx[i+1][0] if i+1<len(idx) else len(J)
    ent['E'+k]=ent.get('E'+k,'')+J[s:e]
print(len(ent))
for kind,t,es in M:
    txt=' '.join(ent.get(x,'') for x in es.split(','))
    toks=set(re.findall(r'\d+\.\d+|\d{2,}',t))
    miss=[x for x in toks if x not in txt and x.lstrip('0') not in txt]
    if miss: print(es,'|',t[:70],'| MISSING',miss)
