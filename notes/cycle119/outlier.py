import numpy as np
exec(open('snake_list.py').read().split('obs={}')[0])
S=[]
for r in rows:
    if r['Class'].strip()!='Reptilia' or r['Usage [f]'].strip()!='1': continue
    sp=r['Species'].strip(); g=sp.split()[0]
    try: m=float(r['Mb [b]']); w=to_watts(float(r['MR [d]']), r['Unit (MR) [e]']); tb=float(r['Tb [c]'])
    except: continue
    if w is None: continue
    S.append((sp,g,'S' if g in SERPENTES else ('X' if g in TESTUDINES|CROCODILIA|RHYNCHOCEPHALIA else 'L'),np.log10(m),np.log10(w),tb,r['MR [d]'],r['Unit (MR) [e]']))
sn=[s for s in S if s[2]=='S']
x=np.array([s[3] for s in sn]); y=np.array([s[4] for s in sn])
A=np.column_stack([np.ones(len(x)),x]); b=np.linalg.lstsq(A,y,rcond=None)[0]
res=y-A@b; h=np.diag([email redacted](A.T@A)@A.T); sd=np.sqrt(res@res/(len(x)-2))
stud=res/(sd*np.sqrt(1-h))
for i in np.argsort(-np.abs(stud))[:8]:
    print(sn[i][0], sn[i][6], sn[i][7], 'logM=%.2f'%sn[i][3], 'resid=%+.3f'%res[i], 'stud=%+.2f'%stud[i], 'Tb',sn[i][5])
