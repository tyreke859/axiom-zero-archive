"""Post hoc: overlap between BAS snake rows and Dupoue 2017 rows; genus-level comparison."""
import csv, numpy as np, collections
exec(open('outlier.py').read().split("sn=[s")[0])
import fu_dupoue as F, fu_dupoue2 as F2
dup=collections.defaultdict(list)
for d in F.D: dup[d['sp'].lower()].append(d)
syn={'boa dumerili':'acrantophis dumerili','pantheropsis gutattus':'pantherophis guttatus','python reticulatus':'broghammerus reticulatus','acrochordus aradurae':'acrochordus arafurae'}
sn=[s for s in S if s[2]=='S']
hit=0
for s in sn:
    nm=s[0].lower(); nm=syn.get(nm,nm)
    L=dup.get(nm,[])
    if L:
        hit+=1
        m=10**s[3]; basml=10**s[4]*1000*3.6/20.1
        close=[(d['m'],d['T'],d['state'],d['vo2']) for d in L if abs(d['m']-m)/m<0.05]
        print(f"{s[0]:26s} BAS m={m:8.1f} Tb={s[5]:4.1f} MR={basml:7.2f} ml/h | Dupoue same-mass rows: {sorted(set(close))[:6]}")
    else:
        print(f"{s[0]:26s} BAS m={10**s[3]:8.1f} -- not in Dupoue by name")
print('BAS snake rows with same species name in Dupoue:',hit,'/',len(sn))
