
import numpy as np
from scipy import stats
exec(open('trend.py').read().split('for mode')[0])  # santer, mpws, A
L=open('hurdat2.txt').read().splitlines(); hu={};i=0
while i<len(L):
    h=[x.strip() for x in L[i].split(',')]; n=int(h[2]); yr=int(h[0][-4:])
    recs=[[x.strip() for x in r.split(',')] for r in L[i+1:i+1+n]]
    if any(r[3]=='HU' and int(r[6])>=64 for r in recs): hu[yr]=hu.get(yr,0)+1
    i+=1+n
vk={}
for line in open('vk11.txt'):
    p=line.split()
    if len(p)==3 and p[0].isdigit(): vk[int(p[0])]=(float(p[1]),int(p[2]))
print('VK11 years',min(vk),max(vk))
diff=[(y,hu.get(y,0)-vk[y][1]) for y in sorted(vk)]
nz=[d for d in diff if d[1]!=0]
print('years where HURDAT2 raw != VK11 raw:',len(nz),'sum',sum(d for _,d in nz),'by decade:',{dec:sum(d for y,d in nz if y//10*10==dec) for dec in sorted({y//10*10 for y,_ in nz})})
adj={y:vk[y][0]-vk[y][1] for y in vk}
print('adjustment mean 1878-1899 %.2f 1900-1942 %.2f 1943-1965 %.2f 1966+ %.2f'%tuple(np.mean([adj[y] for y in vk if a<=y<=b]) for a,b in((1878,1899),(1900,1942),(1943,1965),(1966,2100))))
for lo,hi in ((1878,2008),(1900,2008),(1878,2025),(1900,2025),(1903,2025),(1878,2019)):
    yrs=np.arange(lo,hi+1)
    raw=np.array([hu.get(y,0) for y in yrs],float)
    ad=raw+np.array([adj.get(y,0) if y<=1965 else 0 for y in yrs])
    r=santer(raw,yrs); a=santer(ad,yrs); m=mpws(ad,yrs)
    print(lo,hi,'raw OLS %+.2f/cent (p %.3f) | adj OLS %+.2f (p %.3f) MPWS %+.2f (p %.3f) mean adj %.2f'%(r[0],r[1],a[0],a[1],m[0],m[1],ad.mean()))
