
exec(open('/workspace/axiom-zero/notes/cycle115/lsi.py').read().split('for nm,fn in')[0].replace("print(","(lambda *a,**k:None)("))
from scipy import stats
import csv as _c
u=collections.defaultdict(list)
for r in _c.DictReader(open(D+'cycle115/UNRATE.csv')):
    k0=[k for k in r if k!='observation_date' and k!='DATE'][0]; dt=r.get('observation_date') or r.get('DATE'); u[int(dt[:4])].append(float(r[k0])) if r[k0] else None
ua={y:np.mean(v) for y,v in u.items() if len(v)==12}
B=np.array([(int(y),parts(y,nf)[0]) for y in yrs if int(y) in ua])
np.save(D+'cycle115/beta_cbsa_nf.npy',B)
dB=np.diff(B[:,1]); dU=np.diff([ua[int(y)] for y in B[:,0]])
r,p=stats.pearsonr(dB,dU)
print('LS-K n %d r %.3f P %.2g ->'%(len(dB),r,p),'PASS' if r<-0.4 and p<0.01 else 'FAIL')
r2,p2=stats.pearsonr(dB[1:],dU[:-1]); print('  lag (dU leads by 1y) r %.3f P %.2g'%(r2,p2))
print('  beta series', ' '.join('%d:%.3f'%(a,b) for a,b in B[::3]))
bigs=sorted(zip(dB,B[1:,0]))[:3]+sorted(zip(dB,B[1:,0]))[-3:]; print('  extreme changes',[(int(y),round(d,4)) for d,y in bigs])
