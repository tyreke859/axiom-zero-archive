import sys; sys.path.insert(0,'/workspace/axiom-zero/notes/cycle7')
import numpy as np
from h51_mad_alpha import digit_probs_theory, P_BENFORD
def mad(s,D,al):
    p=digit_probs_theory(10**s,10**(s+D),al); return float(np.mean(np.abs(p-P_BENFORD)))
print("alpha=5/3, D=6, MAD vs start phase s (log10 a):")
for s in [11.0,11.2,11.4,11.55,11.7,11.9,12.0]: print(s,round(mad(s,6.0,5/3),6))
ph=np.linspace(0,1,201)[:-1]
for al in [1.5,5/3,2]:
    for D in [3,6,12.0]:
        v=[mad(11+x,D,al) for x in ph]; print("alpha",round(al,3),"D",D,"min %.4f max %.4f mean %.4f"%(min(v),max(v),np.mean(v)))
print("alpha=5/3 aligned vs D+0.5 span:")
for D in [1.5,3.5,6.5,12.5]: print(D,round(mad(11.0,D,5/3),6))
