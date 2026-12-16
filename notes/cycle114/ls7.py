
exec(open('/workspace/axiom-zero/notes/cycle114/ls56.py').read().split('# LS-6')[0].replace("print('LS-5","(lambda *a:None)('LS-5"))
import csv
rpp={}; desc={}
f=csv.reader(open(D+'cycle114/MARPP_MSA_2008_2025.csv',encoding='latin-1')); h=next(f); i21=h.index('2021')
for r in f:
    if len(r)<=i21: continue
    g_=r[0].strip().strip('"').strip(); lc=r[4].strip(); desc[lc]=r[6].strip() if len(r)>6 else ''
    if lc=='1':
        try: rpp[g_]=float(r[i21])
        except: pass
print('line1 =',desc.get('1'),'| n MSAs',len(rpp))
K=np.array(k)[mt]; R=np.array([rpp.get(x,np.nan) for x in K]); s=np.isfinite(R)
print('metros with RPP %d of %d'%(s.sum(),len(K)))
for nm,Y in [('nominal NR',NR[mt]),('real NR',NR[mt]/(R/100)),('nominal NW',NW[mt]),('real NW',NW[mt]/(R/100))]:
    y=np.log10(Y[s]); x=lp[s]; bp=ols(y,[x])[0][1]; bw=within(y,x.copy(),ss[s])
    print('LS-7 %s pooled %.4f within %.4f ratio %.3f'%(nm,bp,bw,(bw-1)/(bp-1)))
y=np.log10(R[s]); print('  post hoc beta(RPP) pooled %.4f within %.4f'%(ols(y,[lp[s]])[0][1], within(y,lp[s].copy(),ss[s])))
