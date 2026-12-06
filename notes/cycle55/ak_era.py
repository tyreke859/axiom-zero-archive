
import numpy as np
M=np.load('ak_M.npy'); T=np.load('ak_T.npy')
idx=lambda t: np.searchsorted(T,t)
starts=np.arange(-6000,1500,50)
C=np.array([[M[idx(s+100),k]/M[idx(s),k]-1 for s in starts] for k in range(256)])*100
for lo,hi in [(-6000,-3000),(-3000,0),(0,1000),(1000,1500)]:
    m=(starts>=lo)&(starts<hi)
    sdM=np.mean([M[idx(s)].std()/M[idx(s)].mean() for s in starts[m]])*100
    print(f'{lo}..{hi}: frac<=-6.03 {(C[:,m]<=-6.03).mean():.3f}  member-sd of 100yr change (mean over windows) {C[:,m].std(0).mean():.2f}  ens-mean change sd across windows {C[:,m].mean(0).std():.2f}  rel sd of M {sdM:.2f}%')
# deviation-from-mean decomposition
D=C-C.mean(0)
print('overall: total var %.2f, var of ens-mean %.2f, mean within-ensemble var %.2f'%(C.var(),C.mean(0).var(),D.var()))
# autocorrelation of member deviations from ens mean in M (time scale of posterior noise)
R=M/M.mean(1,keepdims=True)-1
r=[np.mean([np.corrcoef(R[:-l,k],R[l:,k])[0,1] for k in range(0,256,8)]) for l in (5,10,20,50)]
print('lag corr of member M deviations at 50,100,200,500 yr:',np.round(r,2))
