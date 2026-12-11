
import numpy as np
exec(open('lsabc.py').read().split('o,e=run(E)')[0])
def eraE(a,b): return E[(yr[E]>=a)&(yr[E]<b)]
o,e=run(eraE(1874,1926)); show('RGO 1874-1925',o,e)
o,e=run(eraE(1926,1977)); show('RGO 1926-1976',o,e)
post=yr>=1977
print('NOAA integer lat frac', np.mean(np.isclose(lat[post],np.round(lat[post]))), 'lon', np.mean(np.isclose(lon[post],np.round(lon[post]))))
print('RGO integer lat frac', np.mean(np.isclose(lat[~post],np.round(lat[~post]))))
lon0,lat0,cmd0=lon.copy(),lat.copy(),cmd.copy()
lon[:]=np.round(lon0); lat[:]=np.round(lat0)
o,e=run(eraE(1874,1977)); show('RGO rounded',o,e)
lon[:]=lon0; lat[:]=lat0
# LS-D size-scaled
def run_scaled(sel_e, lo, hi, k=4):
    O=0;X=0
    for i in sel_e:
        r=recs_on(day[i]); r=r[(ep[r]!=ep[i]) & (fday[ep[r]]<day[i]) & (area[r]>=lo) & (area[r]<hi)]
        if len(r)==0: continue
        rg=57.3*np.sqrt(2e-6*area[r])
        d=gc(lon[i],lat[i],lon[r],lat[r])
        cn=rng.uniform(-60,60,NS); ln=lon[i]+(cn-cmd[i])
        dn=gc(ln[:,None],lat[i],lon[r][None,:],lat[r][None,:])
        O+=np.sum(d<k*rg); X+=np.sum(dn<k*rg[None,:])/NS
    return O,X
for era,sel in [('all',E),('RGO',eraE(1874,1977)),('NOAA',eraE(1977,2100))]:
    for lo,hi in [(50,300),(300,1e9)]:
        O,X=run_scaled(sel,lo,hi); print('LS-D',era,lo,hi,f'{O:.0f}/{X:.1f}={O/X:.2f}')
