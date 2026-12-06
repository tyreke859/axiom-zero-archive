
from fractions import Fraction
import numpy as np
def expected_prop(n,k,p):
    # exact E[ hits after k-hit streak / #eligible | #eligible>0 ] via DP over (run length capped at k, eligible count, hits among eligible)
    from collections import defaultdict
    st=defaultdict(float); st[(0,0,0)]=1.0
    for t in range(n):
        ns=defaultdict(float)
        for (r,e,h),pr in st.items():
            elig = r>=k
            for out,po in ((1,p),(0,1-p)):
                r2=min(r+1,k) if out else 0
                ns[(r2,e+elig,h+(elig and out))]+=pr*po
        st=ns
    num=0;den=0
    for (r,e,h),pr in st.items():
        if e>0: num+=pr*h/e; den+=pr
    return num/den, den
for n in (10,20,50,100,200):
    print(n,[round(expected_prop(n,k,0.5)[0],4) for k in (1,2,3)])
