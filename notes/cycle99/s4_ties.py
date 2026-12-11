
import numpy as np, collections
exec(open('s3_tornado.py').read().split("wins=")[0])
wins=[(1950,1972),(1973,1989),(1990,2006),(2007,2023)]
rng=np.random.default_rng(9903); NS=100
res={w:np.zeros(6) for w in wins}
for d,L in byd.items():
    if len(L)<2: continue
    y=L[0][1]; w=[w for w in wins if w[0]<=y<=w[1]][0]
    tm=np.array([x[2] for x in L],float); sla=np.array([x[3] for x in L]); slo=np.array([x[4] for x in L]); ela=np.array([x[5] for x in L]); elo=np.array([x[6] for x in L])
    D=hav(ela[:,None],elo[:,None],sla[None,:],slo[None,:]); np.fill_diagonal(D,1e9)
    def c(t):
        dt=t[None,:]-t[:,None]; near=D<3; sh=(D>=3)&(D<15)
        a=(dt>=0)&(dt<=60); np.fill_diagonal(a,False)
        return np.array([np.sum(near&a),np.sum(sh&a),np.sum(near&(dt==0))])
    o=c(tm); e=sum(c(rng.permutation(tm)) for _ in range(NS))/NS
    res[w]+=np.r_[o,e]
for w in wins:
    o=res[w]; print(w,'incl ties: core',f'{o[0]:.0f}/{o[3]:.1f}={o[0]/o[3]:.2f}','shell',f'{o[1]/o[4]:.2f}','core/shell',f'{(o[0]/o[3])/(o[1]/o[4]):.2f}','| dt=0 & <3km obs',int(o[2]),'exp',round(o[5],1))
# minute rounding share
for w in wins:
    m=[x[2]%60 for x in T if w[0]<=x[1]<=w[1]]; m=np.array(m); print(w,'share on :00',round(np.mean(m%60==0),2),'on :x0/:x5',round(np.mean(m%5==0),2))
