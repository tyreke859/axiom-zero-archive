import pandas as pd, numpy as np, datetime
NM0=datetime.datetime(2000,1,6,18,14,tzinfo=datetime.timezone.utc).timestamp(); SYN=29.530588853*86400
d=pd.read_csv('../cycle141/data/gvp_holocene_eruptions.csv')
m=d[(d.StartDateYear>=1900)&(d.StartDateMonth>0)&(d.StartDateDay>0)&(d.StartDateDayModifier.isna())].copy()
m['t']=[datetime.datetime(int(a),int(b),int(c),12,tzinfo=datetime.timezone.utc).timestamp() for a,b,c in zip(m.StartDateYear,m.StartDateMonth,m.StartDateDay)]
m['ph']=((m.t-NM0)/SYN)%1.0
m['dow']=[datetime.date(int(a),int(b),int(c)).weekday() for a,b,c in zip(m.StartDateYear,m.StartDateMonth,m.StartDateDay)]
print('n',len(m), m.StartEvidenceMethod.value_counts().head(6).to_dict())
def ray(ph,k=1):
    z=np.exp(2j*np.pi*k*np.asarray(ph)); R=abs(z.sum()); n=len(z); return R, R**2/n, np.exp(-R**2/n), (np.angle(z.sum())/(2*np.pi*k))%1
for lab,s in [('all',m),('reported',m[m.StartEvidenceMethod=='Observations: Reported']),('1950+',m[m.StartDateYear>=1950]),('1900-1949',m[m.StartDateYear<1950]),('non-reported',m[m.StartEvidenceMethod!='Observations: Reported'])]:
    R,Z,p,ang=ray(s.ph.values); R2,Z2,p2,ang2=ray(s.ph.values,2)
    h=np.histogram(s.ph,bins=8,range=(0,1))[0]
    print(lab,len(s),'synodic Z %.2f p %.3f peakphase %.2f | semimonthly Z %.2f p %.3f'%(Z,p,ang,Z2,p2),' octants(new..)',h.tolist())
print('weekday',np.bincount(m.dow).tolist())
# day of month heaping
print('day of month', np.bincount(m.StartDateDay.astype(int),minlength=32)[1:].tolist())
m.to_csv('gvp_1900_dated.csv',index=False)
