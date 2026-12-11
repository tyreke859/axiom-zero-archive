
import numpy as np, glob, datetime, collections
rows=[]; bad=0
for fn in sorted(glob.glob('g*.txt')):
    for ln in open(fn):
        ln=ln.rstrip('\r\n')
        if len(ln)<60: bad+=1; continue
        try:
            yr=int(ln[0:4]); mo=int(ln[4:6]); d=float(ln[6:12]); gid=ln[12:20].strip()
            t=ln[20:].split()[-9:]
            area=float(t[3]); lon=float(t[6]); lat=float(t[7]); cmd=float(t[8])
        except Exception as e: bad+=1; continue
        if gid.strip('0')=='': continue
        rows.append((yr,mo,d,gid,area,lon,lat,cmd))
print('rows',len(rows),'bad',bad)
def jd(yr,mo,d): return (datetime.date(yr,mo,1)-datetime.date(1874,1,1)).days + d - 1
R=np.array([(jd(r[0],r[1],r[2]),r[4],r[5],r[6],r[7]) for r in rows])
G=np.array([r[3] for r in rows])
o=np.lexsort((R[:,0],G)); R=R[o]; G=G[o]
ep=np.zeros(len(R),int); k=0
for i in range(len(R)):
    if i>0 and (G[i]!=G[i-1] or R[i,0]-R[i-1,0]>30): k+=1
    ep[i]=k
np.savez('groups.npz',R=R,ep=ep,G=G)
print('episodes',k+1)
# suffix check (pre-1977 ids)
yrs=np.array([1874+int(x//365.25) for x in R[:,0]])
pre=yrs<1977
suf=collections.Counter(g[-2:] for g in G[pre]); print('pre-1977 suffix top',suf.most_common(8))
post=collections.Counter(g[-2:] for g in G[~pre]); print('post suffix top',post.most_common(5))
# same base, same day co-occurrence
day=np.floor(R[:,0]).astype(int)
co=collections.defaultdict(set)
for g,dd,p in zip(G,day,pre):
    if p: co[(g[:-2],dd)].add(g)
print('pre base-day with >1 suffix', sum(len(v)>1 for v in co.values()), 'of', len(co))
