import csv,collections
exec(open('../cycle118/fu2_reptilia.py').read().split('rep = []')[0])
obs={}
for x in csv.DictReader(open('../session_kleiber/observations.csv')):
    if x['class']=='Reptilia':
        try: obs.setdefault(x['species'].strip(),[]).append(x)
        except: pass
for r in rows:
    if r['Class'].strip()!='Reptilia' or r['Usage [f]'].strip()!='1': continue
    sp=r['Species'].strip(); g=sp.split()[0]
    if g not in SERPENTES: continue
    m=float(r['Mb [b]']); w=to_watts(float(r['MR [d]']), r['Unit (MR) [e]'])
    o=obs.get(sp,[])
    info='; '.join(f"{y['inTextReference']}|{y['family']}|{y['original temperature']}|{y['metabolic rate - method']}" for y in o)
    print(sp, r['Ref [a]'], f"{m:.3f}", f"{w:.5f}", r['Tb [c]'], '||', info)
