
import numpy as np, statsmodels.api as sm, json, sys
L=open('hurdat2.txt').read().splitlines()
storms=[];i=0
while i<len(L):
    h=[x.strip() for x in L[i].split(',')]; n=int(h[2]); recs=[]
    for r in L[i+1:i+1+n]:
        f=[x.strip() for x in r.split(',')]
        recs.append((f[0],f[1],f[3],int(f[6])))
    storms.append((h[0],h[1],recs)); i+=1+n
out=[]
for sid,name,recs in storms:
    syn=[r for r in recs if r[1] in('0000','0600','1200','1800')]
    ts=[r for r in syn if r[2] in('TS','HU','SS') and r[3]>=34]
    if not ts: continue
    yr=int(sid[-4:])
    # count of 6-h fixes, and first-to-last span
    import datetime as dt
    t=[dt.datetime.strptime(r[0]+r[1],'%Y%m%d%H%M') for r in ts]
    span=(t[-1]-t[0]).total_seconds()/86400
    out.append((yr,len(ts)*0.25,span,max(r[3] for r in recs)))
A=np.array(out)
json.dump(out,open('storms.json','w'))
print('storms TS+',len(A))
for mode,col in (('fix-count',1),('span',2)):
  for lo in (1878,1900,1944,1966):
    yrs=np.arange(lo,2026)
    sel=A[A[:,0]>=lo]
    short=np.array([np.sum((sel[:,0]==y)&(sel[:,col]<=2)) for y in yrs])
    long_=np.array([np.sum((sel[:,0]==y)&(sel[:,col]>2)) for y in yrs])
    res=[]
    for c in (short,long_):
        X=sm.add_constant((yrs-yrs.mean())/100)
        m=sm.GLM(c,X,family=sm.families.Poisson()).fit(scale='X2')
        b,se=m.params[1],m.bse[1]
        res.append(f"{np.exp(b)-1:+.0%}/century (z {b/se:.1f}, disp {m.scale:.2f})")
    print(mode,lo,'short mean %.2f long mean %.2f'%(short.mean(),long_.mean()),'| short',res[0],'| long',res[1])
# era means
for mode,col in (('fix',1),('span',2)):
  for a,b in ((1878,1899),(1900,1943),(1944,1965),(1966,1989),(1990,2004),(2005,2025)):
    sel=A[(A[:,0]>=a)&(A[:,0]<=b)]; ny=b-a+1
    print(mode,a,b,'short/yr %.2f long/yr %.2f'%(np.sum(sel[:,col]<=2)/ny,np.sum(sel[:,col]>2)/ny))
