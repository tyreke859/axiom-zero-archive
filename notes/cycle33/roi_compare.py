import re
v4=open('prereg_92tbg.txt').read()
seg=v4[v4.find('Anatomical ROIs (Destrieux atlas)'):v4.find('Table 4. Unless otherwise')]
rows=re.findall(r'^\s*\d+\s+(\S+)\s.*?\s{2,}((?:GNW|IIT)[^\n]*)$',seg,re.M)
lab={}
for n,r in rows: lab[n]=r.strip()
# multi-line rows: label line may be separate; catch lines with index+name and relevance on same line only
print(len(lab),'rows parsed')
cats={}
for n,r in lab.items():
    for c in [x.strip() for x in r.split(',')]: cats.setdefault(c,[]).append(n)
for c,v in cats.items(): print(c,len(v),v)
si=open('esm1.txt').read()
s=si[si.find('Anatomical ROIs (Destrieux atlas)'):si.find('Supplementary Table 26.')]
post=s[s.find('Posterior ROI'):s.find('PFC ROI')]; pfc=s[s.find('PFC ROI'):]
P=set(re.findall(r'^\s+((?:G|S|Pole|Lat)_\S+)',post,re.M)); F=set(re.findall(r'^\s+((?:G|S|Pole|Lat)_\S+)',pfc,re.M))
iit=set(cats.get('IIT',[])); gnw=set(cats.get('GNW',[]))
print('SI posterior',len(P),'v4 IIT',len(iit),'diff SI-v4',P-iit,'v4-SI',iit-P)
print('SI PFC',len(F),'v4 GNW',len(gnw),'diff',F-gnw,gnw-F)
print('precuneus/post cingulate in v4?', [x for x in ['G_precuneus','G_cingul-Post-dorsal','G_cingul-Post-ventral'] if x in v4])
