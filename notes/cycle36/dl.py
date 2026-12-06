import urllib.request, time, os
for y in range(1995, 2026):
    fn=f"cat_{y}.csv"
    if os.path.exists(fn) and os.path.getsize(fn)>1000: continue
    for half in [(f"{y}-01-01",f"{y}-07-01"),(f"{y}-07-01",f"{y+1}-01-01")]:
        url=f"https://earthquake.usgs.gov/fdsnws/event/1/query?format=csv&starttime={half[0]}&endtime={half[1]}&minmagnitude=4.5&orderby=time-asc&limit=20000"
        d=urllib.request.urlopen(url,timeout=120).read().decode()
        mode='a' if half[0].endswith('07-01') else 'w'
        lines=d.splitlines(True)
        with open(fn,mode) as f: f.writelines(lines if mode=='w' else lines[1:])
        print(y,half[0],len(lines)-1,flush=True)
