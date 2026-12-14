import io,contextlib,numpy as np,math
with contextlib.redirect_stdout(io.StringIO()): exec(open('s1.py').read())
# radiant declination (ECEF z ~ celestial north): dec = asin(-Vz/|V|)
dec=np.degrees(np.arcsin(-vz))
elev=np.radians(np.array([max(f[4],0.5) for f in flag])); la_=np.radians(lat_)
S=[]
for _ in range(200):
    az=rng.random(len(elev))*2*np.pi
    S.append(np.degrees(np.arcsin(-(np.cos(elev)*np.cos(az)*np.cos(la_)-np.sin(elev)*np.sin(la_)))))
S=np.array(S)
print('post hoc: |radiant dec| median obs %.1f vs azimuth-null %.1f; share |dec|<30: obs %.3f null %.3f'%(np.median(abs(dec)),np.median(abs(S)),(abs(dec)<30).mean(),(abs(S)<30).mean()))
# ecliptic latitude of radiant: need RA -> convert ECEF to ECI via GMST then to ecliptic
src=open('/workspace/axiom-zero/notes/cycle104/s1.py').read()
eclb=[]
import datetime as dt
vrows=[r for r in rows if r['vel'] is not None and r['vx'] is not None and r['lat'] is not None]
for r in vrows:
    t=dt.datetime.strptime(r['date'],'%Y-%m-%d %H:%M:%S'); g=gmst(t)
    V=-np.array([float(r['vx']),float(r['vy']),float(r['vz'])]); V/=np.linalg.norm(V)
    x=V[0]*math.cos(g)-V[1]*math.sin(g); yy=V[0]*math.sin(g)+V[1]*math.cos(g); z=V[2]
    eclb.append(math.degrees(math.asin(-yy*math.sin(eps)+z*math.cos(eps))))
eclb=np.array(eclb)
print('radiant ecliptic latitude: median |beta| %.1f (isotropic sky expectation 30.0); share |beta|<20 %.3f (iso 0.342)'%(np.median(abs(eclb)),(abs(eclb)<20).mean()))
