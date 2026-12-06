import numpy as np, sys
from load import ALL
rng=np.random.default_rng(84)
def haar(x,scales):
    out=[]
    for s in scales:
        h=s//2; n=len(x)
        d=[x[i+h:i+s].mean()-x[i:i+h].mean() for i in range(0,n-s+1)]  # overlapping
        out.append(np.sqrt(np.mean(np.square(d))))
    return np.array(out)
def scales_for(n): 
    s=sorted(set(int(round(v))//2*2 for v in np.geomspace(2,n//2,14)))
    return np.array([v for v in s if v>=2])
def main():
  res={}
  for k,f in ALL.items():
      y,x=f(); x=x.astype(float); n=len(x); S=scales_for(n); F=haar(x,S)
      i=np.argmin(F); tc=S[i]
      # exponent above tc (if >=3 points) and below tc
      def slope(a,b):
          return np.polyfit(np.log(S[a:b]),np.log(F[a:b]),1)[0] if b-a>=3 else np.nan
      Hlo=slope(0,i+1); Hhi=slope(i,len(S))
      # bootstrap-ish uncertainty for Hhi: phase-randomized surrogate can't preserve trend; use moving-block resampling of first differences
      dx=np.diff(x); B=[]
      for b in range(300):
          L=max(5,n//10); idx=np.concatenate([np.arange(j,j+L) for j in rng.integers(0,len(dx)-L,len(dx)//L+1)])[:len(dx)]
          xs=np.concatenate([[x[0]],x[0]+np.cumsum(dx[idx])]); Fs=haar(xs,S)
          B.append(np.polyfit(np.log(S[i:]),np.log(Fs[i:]),1)[0] if len(S)-i>=3 else np.nan)
      B=np.array(B)
      res[k]=(y[0],y[-1],n,tc,Hlo,Hhi,np.nanpercentile(B,[5,95]) if np.isfinite(B).any() else [np.nan,np.nan])
      print(f"{k:15s} {y[0]}-{y[-1]} L={n:3d} tau_c={tc:3d} L/tc={n/tc:5.1f} H_below={Hlo:+.2f} H_above={Hhi:+.2f} blockboot90={np.round(res[k][6],2)}")
      print('   scales',S.tolist()); print('   F',np.round(F/F[0],3).tolist())
if __name__=="__main__": main()
