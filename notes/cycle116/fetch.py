import json, urllib.request, sys, pickle
B="https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"
def get(ds, **kw):
    q="&".join(f"{k}={v}" for k,v in kw.items())
    url=f"{B}{ds}?format=JSON&lang=EN&{q}"
    with urllib.request.urlopen(url, timeout=120) as r: d=json.load(r)
    dims=d["id"]; size=d["size"]
    geo=d["dimension"]["geo"]["category"]["index"]; time=d["dimension"]["time"]["category"]["index"]
    inv_geo={v:k for k,v in geo.items()}; inv_t={v:k for k,v in time.items()}
    out={}
    gi=dims.index("geo"); ti=dims.index("time")
    for k,v in d["value"].items():
        k=int(k); idx=[]
        for s in reversed(size): idx.append(k%s); k//=s
        idx=idx[::-1]
        out[(inv_geo[idx[gi]], inv_t[idx[ti]])]=v
    print(ds, len(out), "other dims", {x:d["dimension"][x]["category"]["index"] for x in dims if x not in("geo","time") and len(d["dimension"][x]["category"]["index"])<6})
    return out
D={}
yrs="&".join(f"time={y}" for y in (2019,2021))
def g(name, ds, **kw):
    try: D[name]=get(ds, **kw)
    except Exception as e: print("FAIL", name, ds, e)
g("pop","nama_10r_3popgdp", unit="THS", time="2021")
g("pop19","nama_10r_3popgdp", unit="THS", time="2019")
g("gdp","nama_10r_3gdp", unit="MIO_EUR", time="2021")
g("gdp19","nama_10r_3gdp", unit="MIO_EUR", time="2019")
g("hhi","nama_10r_2hhinc", unit="MIO_EUR", na_item="B6N", direct="BAL", time="2021")
g("hhi19","nama_10r_2hhinc", unit="MIO_EUR", na_item="B6N", direct="BAL", time="2019")
g("beds","hlth_rs_bdsrg2", unit="NR", facility="HBEDT", time="2021")
g("beds19","hlth_rs_bdsrg2", unit="NR", facility="HBEDT", time="2019")
g("deaths","demo_r_deaths", time="2021")
g("deaths19","demo_r_deaths", time="2019")
pickle.dump(D, open("eurostat.pkl","wb"))
