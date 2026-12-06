
import re, numpy as np
src=open('RG_ZONT2.F').read().split('\n')
nf=[];td=[]
mode=None
for ln in src:
    if 'NFUND(I,J)' in ln: mode='n'; continue
    if 'TIDE(I,J)' in ln: mode='t'; continue
    if mode and ln.startswith('     :'):
        body=ln[6:].replace('D0','').replace('/','')
        vals=[v for v in body.split(',') if v.strip()]
        (nf if mode=='n' else td).extend(float(v) for v in vals)
    elif mode and not ln.startswith('     :'): mode=None
nf=np.array(nf).reshape(-1,5); td=np.array(td).reshape(-1,6)
assert nf.shape[0]==62 and td.shape[0]==62, (nf.shape, td.shape)
AS=np.pi/180/3600; TURNAS=1296000
def fund(T):
    L =(485868.249036+T*(1717915923.2178+T*(31.8792+T*(0.051635+T*(-0.00024470)))))
    LP=(1287104.79305+T*(129596581.0481+T*(-0.5532+T*(0.000136+T*(-0.00001149)))))
    F =(335779.526232+T*(1739527262.8478+T*(-12.7512+T*(-0.001037+T*(0.00000417)))))
    D =(1072260.70369+T*(1602961601.2090+T*(-6.3706+T*(0.006593+T*(-0.00003169)))))
    OM=(450160.398036+T*(-6962890.5431+T*(7.4722+T*(0.007702+T*(-0.00005939)))))
    return np.stack([np.mod(x,TURNAS)*AS for x in (L,LP,F,D,OM)])
def zont(mjd, rows=None):
    T=(mjd+2400000.5-2451545.0)/36525  # UTC~TT ok for this purpose
    A=fund(T)  # 5 x N
    arg=nf@A   # 62 x N
    t=td if rows is None else td[rows]; a=arg if rows is None else arg[rows]
    dut=(t[:,0:1]*np.sin(a)+t[:,1:2]*np.cos(a)).sum(0)*1e-4
    dlod=(t[:,2:3]*np.cos(a)+t[:,3:4]*np.sin(a)).sum(0)*1e-5
    return dut,dlod
# check the IERS test case in header
import subprocess
print([l for l in src if 'Expected' in l or 'DUT =' in l or 'DLOD =' in l or 'T =' in l][:8])
d=np.loadtxt('../cycle43/eopc04.txt',comments='#')
mjd=d[:,4]; ut=d[:,7]; lod=d[:,12]*1e3  # ms
dut,dl=zont(mjd); dl*=1e3
i186=[i for i in range(62) if list(nf[i])==[0,0,0,0,1]][0]
_,dl186=zont(mjd,[i186]); dl186*=1e3
print('18.6y term coef (1e-5 s):',td[i186], ' max|dl186| ms', abs(dl186).max())
print('total tide LOD range ms', dl.min(), dl.max())
lodr=lod-dl
def m365(x): 
    c=np.convolve(x,np.ones(365)/365,'valid'); return c
mm=mjd[364:]
for name,x in [('LOD',lod),('tide',dl),('tide18.6',dl186),('LOD-tide',lodr)]:
    c=m365(x)
    def at(m): return c[np.argmin(abs(mm-m))]
    # 365d windows ending 2022-08-?? min, 2025-10-21, 2026-10-21
    from datetime import date
    def M(y,mo,dd): return (date(y,mo,dd)-date(1858,11,17)).days
    print(f"{name:9s} end2022-08-15 {at(M(2022,8,15)):+.3f}  end2025-10-21 {at(M(2025,10,21)):+.3f}  end2026-10-21 {at(M(2026,10,21)):+.3f}  delta(25->26) {at(M(2026,10,21))-at(M(2025,10,21)):+.3f}")
c=m365(lodr); k=np.argmin(c[mm>59000]); print('min LOD-tide 365d mean since 2020:', c[mm>59000][k], 'ending MJD', mm[mm>59000][k])
c2=m365(lod); k2=np.argmin(c2[mm>59000]); print('min LOD 365d:', c2[mm>59000][k2], mm[mm>59000][k2])
np.savez('tide.npz',mjd=mjd,lod=lod,dl=dl,dl186=dl186,lodr=lodr)
