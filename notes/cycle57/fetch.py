
import urllib.request, os, csv, io
os.makedirs('/workspace/axiom-zero/notes/cycle57', exist_ok=True)
os.chdir('/workspace/axiom-zero/notes/cycle57')
rows=[]
for y0 in range(1973, 2026, 4):
    y1=min(y0+4,2026)
    url=f'https://earthquake.usgs.gov/fdsnws/event/1/query?format=csv&minmagnitude=5.5&starttime={y0}-01-01&endtime={y1}-01-01&orderby=time-asc'
    t=urllib.request.urlopen(url, timeout=120).read().decode()
    r=list(csv.reader(io.StringIO(t)))
    hdr=r[0]; rows+=r[1:]
    print(y0,len(r)-1)
open('usgs_m55_1973_2025.csv','w').write(','.join(hdr)+'\n'+'\n'.join(','.join('"'+x+'"' for x in row) for row in rows))
print(len(rows), hdr[:6])
