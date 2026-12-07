import csv, numpy as np, math
NE={'09','23','25','33','44','50','34','36','42'}; MW={'17','18','26','39','55','19','20','27','29','31','38','46'}
S={'10','11','12','13','24','37','45','51','54','01','21','28','47','05','22','40','48'}
W={'04','08','16','30','32','35','49','56','02','06','15','41','53'}
ab={'CT':'09','ME':'23','MA':'25','NH':'33','RI':'44','VT':'50','NJ':'34','NY':'36','PA':'42','IL':'17','IN':'18','MI':'26','OH':'39','WI':'55','IA':'19','KS':'20','MN':'27','MO':'29','NE':'31','ND':'38','SD':'46','DE':'10','DC':'11','FL':'12','GA':'13','MD':'24','NC':'37','SC':'45','VA':'51','WV':'54','AL':'01','KY':'21','MS':'28','TN':'47','AR':'05','LA':'22','OK':'40','TX':'48','AZ':'04','CO':'08','ID':'16','MT':'30','NV':'32','NM':'35','UT':'49','WY':'56','AK':'02','CA':'06','HI':'15','OR':'41','WA':'53'}
def hill(x,xmin):
    x=x[x>=xmin]; n=len(x); z=(n-1)/np.sum(np.log(x/xmin)) if n>1 else np.nan; return z, z/math.sqrt(n), n
def boot(x,xmin,B=2000,rng=np.random.default_rng(86)):
    x=x[x>=xmin]; return np.array([hill(rng.choice(x,len(x)),xmin)[0] for _ in range(B)])
rows=[r for r in csv.DictReader(open('../cycle74/sub-est2023.csv',encoding='latin-1')) if r['SUMLEV']=='162']
pl={'NE+MW':[], 'S+W':[]}
for r in rows:
    v=int(r['ESTIMATESBASE2020'])
    if v<=0: continue
    pl['NE+MW' if r['STATE'] in NE|MW else 'S+W'].append(v)
ua={'NE+MW':[], 'S+W':[]}
for r in csv.DictReader(open('../cycle75/ua2020.csv')):
    st=r['NAME'].split(', ')[-1].split('--')[0]
    if st not in ab: continue
    ua['NE+MW' if ab[st] in NE|MW else 'S+W'].append(int(r['POP']))
rng=np.random.default_rng(86)
for lab,D in (('places',pl),('urban areas',ua)):
    for xmin in (50000,100000,200000):
        a=np.array(D['NE+MW'],float); b=np.array(D['S+W'],float)
        ha=hill(a,xmin); hb=hill(b,xmin); ba=boot(a,xmin); bb=boot(b,xmin); d=ba-bb
        print(f"{lab:11s} xmin {xmin:6d}: NE+MW zeta {ha[0]:.3f}±{ha[1]:.3f} (n {ha[2]}) | S+W {hb[0]:.3f}±{hb[1]:.3f} (n {hb[2]}) | diff {ha[0]-hb[0]:+.3f}, boot 90% [{np.percentile(d,5):+.3f},{np.percentile(d,95):+.3f}]")
