
import csv, numpy as np, math
rows=[r for r in csv.DictReader(open('cbsa.csv',encoding='latin-1')) if r['STCOU']=='' and r['MDIV']=='']
from collections import Counter; print(Counter(r['LSAD'] for r in rows))
for lsad in ['Metropolitan Statistical Area', None]:
    sel=[r for r in rows if (lsad is None or r['LSAD']==lsad)]
    xs=np.sort(np.array([int(r['ESTIMATESBASE2020']) for r in sel]))[::-1]
    print('==',lsad or 'all CBSA (metro+micro)', 'N',len(xs),'largest',xs[:3])
    for n in [50,100,135,200,300,len(xs)]:
        r=np.arange(1,n+1)-0.5; z=-np.polyfit(np.log(xs[:n]),np.log(r),1)[0]
        h=(n-1)/np.sum(np.log(xs[:n]/xs[n-1]))
        print(f' top {n:4d} xmin {xs[n-1]:8d} GI {z:.3f}±{z*math.sqrt(2/n):.3f} Hill {h:.3f}±{h/math.sqrt(n):.3f}')
    np.save('cbsa_%s.npy'%('metro' if lsad else 'all'),xs)
