"""Top pair costs (FH-weighted) for named blocks, PR and KD (E026/E027)."""
import sys; sys.path.insert(0,'../cycle2')
from gc_ms import *
C=pair_matrix(W_FH)
for pname,P,blocks in [('PR',PR,'DY'),('KD',KD,'RC')]:
    v=np.array([P[a] for a in AAS]); tot=ms(C,v)
    for b in blocks:
        i=AAS.index(b); cost=0.5*(C[i]+C[:,i])*(v[i]-v)**2
        print(pname,b,P[b],'| top:',[(AAS[j],P[AAS[j]],round(cost[j],4),f"{cost[j]/tot:.1%}") for j in np.argsort(-cost)[:4]])
