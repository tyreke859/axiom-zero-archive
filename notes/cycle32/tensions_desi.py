import math,itertools
v={'Planck18 LCDM':(67.4,0.5),'DESI DR2 BAO+BBN':(68.51,0.58),'SH0ES+JWST 2025':(73.18,0.88),'H0DN 2025':(73.50,0.81),'CCHP TRGB 24 cal':(70.39,math.sqrt(1.22**2+1.33**2+0.70**2)),'CCHP JWST TRGB only':(68.81,math.hypot(1.79,1.32))}
for b in v:
  if b=='DESI DR2 BAO+BBN': continue
  x,s=v['DESI DR2 BAO+BBN'];y,t=v[b];print(f'DESI DR2+BBN vs {b:22s} d={x-y:+5.2f} {abs(x-y)/math.hypot(s,t):.1f} sigma')
