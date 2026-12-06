exec(open('forced_null.py').read().split('def fit')[0])
A={}
for row in csv.reader(open('N_09_v4.0.csv')):
    try: A[int(row[0])]=float(row[5])
    except: pass
Ar=np.array([A[y] for y in yrs])
for lo,hi in [(1979,2015),(1979,2026),(1979,2006)]:
    m=(yrs>=lo)&(yrs<=hi)
    for nm,Y in [('extent',E),('area',Ar)]:
        print(lo,hi,nm,'sens m2/t',round(-np.polyfit(C[m],Y[m],1)[0]*1e12/1e9,2))
