# Compare PHL HWC simplified table (hwc_table_all.csv, fetched 2026-11-12) with my measured-radius set (h125_measured.json)
import csv,json
from collections import Counter
rows=list(csv.reader(open("hwc_table_all.csv")))[1:]
print("HWC planets:",len(rows)); print(Counter(r[2] for r in rows))
small=[r for r in rows if float(r[4])<=1.6]
print("HWC radius<=1.6:",len(small), Counter(r[2] for r in small))
mine={x['name'] for x in json.load(open('h125_measured.json'))['no_fallback']['planets'] if x['p_opt']>0.5 and x['R']<=1.6}
hwc_tr={r[0] for r in small if r[2]=="Transit"}
print("mine p_opt>0.5 R<=1.6 measured:",sorted(mine))
print("HWC transit R<=1.6:",sorted(hwc_tr))
print("in HWC not mine:",sorted(hwc_tr-mine)); print("in mine not HWC:",sorted(mine-hwc_tr))
