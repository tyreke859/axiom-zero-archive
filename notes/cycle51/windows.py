
exec(open('forced_null.py').read().split('# Monte Carlo nulls')[0])
for k in models:
    det=out[k][5]
    ss=[(yrs[st], slope(yrs[st:st+20],det[st:st+20])) for st in range(0,len(yrs)-19)]
    print(k,' '.join(f'{s}:{v:.2f}' for s,v in ss[::4]), ' last', f'{ss[-1][1]:.2f}')
rng=np.random.default_rng(7)
def ar1(n,phi,sd,N):
    e=rng.normal(0,sd*np.sqrt(1-phi**2),(N,n)); x=np.zeros((N,n)); x[:,0]=rng.normal(0,sd,N)
    for i in range(1,n): x[:,i]=phi*x[:,i-1]+e[:,i]
    return x
n=len(yrs);N=20000
for k in models:
    b,res,rss,aic,phi,det=out[k]; sd=res.std(ddof=2)
    for ph in [max(phi,0),0.4]:
        sims=det+ar1(n,ph,sd,N); late=np.zeros(N,bool)
        for st in range(0,n-19):
            if yrs[st+19]<2016: continue
            tt=yrs[st:st+20]-yrs[st:st+20].mean()
            late|=((sims[:,st:st+20]-sims[:,st:st+20].mean(1,keepdims=True))@tt/(tt**2).sum()*10)>=obs
        print(f'{k} phi {ph:.2f}: P(any window ending 2016-2026 >= obs) {late.mean():.4f}')
# block bootstrap of residuals (block 5) for time and cumCO2 nulls, final window
for k in ['time','cumCO2']:
    b,res,rss,aic,phi,det=out[k]; cnt=0; anyc=0;M=20000
    t=yrs[win]-yrs[win].mean()
    for i in range(M):
        idx=np.concatenate([np.arange(s,s+5) for s in rng.integers(0,n-4,size=10)])[:n]
        sim=det+res[idx]
        cnt+= (np.polyfit(yrs[win],sim[win],1)[0]*10)>=obs
    print(k,'block-bootstrap(5) P(final>=obs)',cnt/M)
