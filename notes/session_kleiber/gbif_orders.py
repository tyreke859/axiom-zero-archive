# Map species names in BAS mammal/bird rows to order/family via GBIF species/match API.
import pandas as pd, requests, time, json
d=pd.read_csv('bas_metabolic_rates.csv',comment='#',encoding='latin1')
sp=sorted(set(d[d.Class.isin(['Mammalia','Aves'])].Species.str.strip()))
out=[]
for s in sp:
    try:
        r=requests.get('https://api.gbif.org/v1/species/match',params={'name':s,'kingdom':'Animalia'},timeout=20).json()
    except Exception as e:
        r={'error':str(e)}
    out.append({'Species':s,'order':r.get('order'),'family':r.get('family'),'class':r.get('class'),'matchType':r.get('matchType'),'confidence':r.get('confidence')})
    time.sleep(0.05)
pd.DataFrame(out).to_csv('gbif_orders.csv',index=False)
print(len(out))
