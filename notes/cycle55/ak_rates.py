
import numpy as np, glob
fs=glob.glob('ak/Ensembles/ARCHEO_CORE_ENS_*.txt')
T=[];G=[]
for f in fs:
    a=open(f).read().split('\n')
    t=float(a[0]); rows=[np.array(r.split(),float) for r in a[1:4]]
    T.append(t); G.append(np.vstack(rows))
o=np.argsort(T); T=np.array(T)[o]; G=np.array(G)[o]  # (nt,3,256)
mu0=4e-7*np.pi; a=6371.2e3
M=(4*np.pi/mu0)*a**3*np.sqrt((G**2).sum(1))*1e-9/1e22   # (nt,256) in 1e22 A m2
np.save('ak_M.npy',M); np.save('ak_T.npy',T)
print('nt',len(T),T[0],T[-1],'members',M.shape[1])
i1900=np.where(T==1900)[0][0]; i1950=np.where(T==1950)[0][0]
print('g10 1900 mean/sd',G[i1900,0].mean(),G[i1900,0].std(),' M1900 mean/sd',M[i1900].mean(),M[i1900].std())
print('M1950 mean/sd',M[i1950].mean(),M[i1950].std())
def ch(Mm,t0,L=100):
    i=np.searchsorted(T,t0); j=np.searchsorted(T,t0+L); return Mm[j]/Mm[i]-1
starts=np.arange(-6000,1500,50)   # windows end by 1590
for L in (100,150):
  C=np.array([[ch(M[:,k],s,L) for s in starts] for k in range(M.shape[1])])*100  # (256,ns)
  mod=np.array([ch(M[:,k],1950-L,L) for k in range(M.shape[1])])*100
  mod1850=np.array([ch(M[:,k],1840,L) for k in range(M.shape[1])])*100 if L==100 else None
  ref={100:-6.03,150:-8.58}[L]
  frac=(C<=ref).mean(1)
  print(f'L={L}: ensemble-mean-series pctiles 1/5/50/95/99', np.round(np.percentile(np.array([ch(M.mean(1),s,L) for s in starts])*100,[1,5,50,95,99]),2))
  print('  pooled member pctiles 1/5/50/95/99',np.round(np.percentile(C,[1,5,50,95,99]),2),' member min (median over members)',np.round(np.median(C.min(1)),2))
  print(f'  frac of pre-1590 windows <= {ref}%: mean {frac.mean():.4f}, median {np.median(frac):.4f}, members with any: {(frac>0).mean():.3f}')
  print('  model own last-window change (1950-L..1950): mean %.2f sd %.2f'%(mod.mean(),mod.std()))
  if L==100: print('  model own 1840-1940: mean %.2f sd %.2f'%(mod1850.mean(),mod1850.std()))
  # how many members show a pre-1590 window as fast as their own 1850-1950 change
  own=(C<=mod[:,None]).mean(1); print('  frac pre-1590 windows <= member own last-window: mean %.4f; members with any %.3f'%(own.mean(),(own>0).mean()))
