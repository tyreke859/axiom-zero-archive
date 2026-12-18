import numpy as np, csv
exec(open('outlier.py').read().split("sn=[s")[0])
L=open('gillooly_si.txt').read().split('\n')
W=[]
for i,l in enumerate(L[:1122]):
    p=l.split()
    if len(p)>=6 and p[0]=='reptiles':
        W.append([p[1],p[2],float(p[3]),float(p[4]),float(p[5])])
print('White rows',len(W),'BAS rows',len(S))
# match by mass within 1%
used=set()
pairs=[]
for s in S:
    m=10**s[3]; best=None
    for j,w in enumerate(W):
        if j in used: continue
        if abs(w[2]-m)/m<0.01:
            best=j;break
    if best is not None:
        used.add(best); pairs.append((s,W[best]))
print('matched by mass',len(pairs))
diffs=[]
for s,w in pairs:
    mw=w[4]*20.1/3600*1000  # mlO2/h -> mW at 20.1 J/ml
    basw=10**s[4]*1000
    diffs.append((s[0],w[0]+' '+w[1],s[2],m:=10**s[3],basw,mw,basw/mw,s[5],w[3]))
import statistics
rat=np.array([d[6] for d in diffs]); print('ratio median',np.median(rat),'IQR',np.percentile(rat,[25,75]))
for d in diffs:
    if abs(np.log10(d[6]))>0.05 or d[0].split()[0]!=d[1].split()[0] or abs(d[7]-d[8])>0.01:
        print('%s | %s | %s | m=%.1f | BAS %.3f mW Tb %.1f | White %.3f mW T %.1f | ratio %.3f'%d)
un=[s for s in S if not any(s is p[0] for p in pairs)]
print('BAS unmatched:',[(s[0],round(10**s[3],1)) for s in un])
print('White unmatched:',[(W[j][0],W[j][1],W[j][2]) for j in range(len(W)) if j not in used])
