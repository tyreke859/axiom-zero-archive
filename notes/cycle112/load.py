# source: https://www2.census.gov/programs-surveys/cbp/datasets/2021/cbp21msa.zip, filtered to naics "------" rows (cbp21msa_totals.csv)
import csv, numpy as np, re, collections
cbp={}
for r in csv.DictReader(open('cbp21msa_totals.csv')):
    if r['naics']=='------': cbp[r['msa']]=(float(r['emp']),float(r['ap']),float(r['est']),r['emp_nf'],r['ap_nf'])
pop={}
for r in csv.DictReader(open('cbsa_pop.csv',encoding='latin-1')):
    if r['MDIV']=='' and r['STCOU']=='':
        pop[r['CBSA']]=(r['NAME'],r['LSAD'],float(r['POPESTIMATE2021']))
rows=[]
for k,(name,lsad,p) in pop.items():
    if k in cbp:
        emp,ap,est,ef,af=cbp[k]
        st=name.split(', ')[-1].split('-')[0].strip()
        rows.append((k,name,1 if lsad.startswith('Metro') else 0,st,p,emp,ap*1000,est,ef,af))
print('cbp',len(cbp),'pop',len(pop),'matched',len(rows))
import pickle; pickle.dump(rows,open('rows.pkl','wb'))
P=np.array([r[4] for r in rows]); M=np.array([r[2] for r in rows])
print('metro',M.sum(),'micro',(1-M).sum())
print('metro pop min/5%',P[M==1].min(),np.percentile(P[M==1],5),'micro max/95%',P[M==0].max(),np.percentile(P[M==0],95))
lo,hi=P[M==1].min(),P[M==0].max()
ov=(P>=lo)&(P<=hi); print('overlap range',lo,hi,'n metro',(ov&(M==1)).sum(),'n micro',(ov&(M==0)).sum())
c=collections.Counter(r[3] for r in rows); print('states',len(c),'with>=5',sum(v>=5 for v in c.values()), 'n in those',sum(v for v in c.values() if v>=5))
print('zero payroll',sum(r[6]<=0 for r in rows),'flags',collections.Counter(r[9] for r in rows).most_common(5))
