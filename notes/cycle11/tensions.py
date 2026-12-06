# Pairwise naive Gaussian tensions (ignoring correlations, which exist between ladder results sharing SNe/anchors).
import itertools, math
v={'Planck18 LCDM':(67.4,0.5),'SH0ES+JWST 2025 (2509.01667)':(73.18,0.88),'H0DN 2025':(73.50,0.81),
   'CCHP TRGB 24 cal (2408.06153)':(70.39,math.sqrt(1.22**2+1.33**2+0.70**2)),'CCHP JWST TRGB only':(68.81,math.hypot(1.79,1.32))}
for (a,(x,s)),(b,(y,t)) in itertools.combinations(v.items(),2):
    print(f'{a:32s} vs {b:32s} d={x-y:+6.2f}  {abs(x-y)/math.hypot(s,t):4.1f} sigma')
