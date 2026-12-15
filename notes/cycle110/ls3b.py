exec(open('ls234.py').read().split("print('== LS2")[0])
near=np.load('/workspace/axiom-zero/notes/cycle107/near.npy')
fx=np.isin(np.round(DEP,2),[10.0,33.0,35.0])
A=(NET=='us')&(MAG>=4.5)&(MAG<5.0-1e-9)&MAIN
pl=lrtest(A&near,fx[A&near].astype(float),'fixed depth M4.5-5.0 decl near land')
po=lrtest(A&~near,fx[A&~near].astype(float),'fixed depth M4.5-5.0 decl open ocean')
for lab,m0 in [('land',A&near),('ocean',A&~near)]:
    day=(LT>=9)&(LT<18)
    print(lab,'day',round(fx[m0&day].mean(),4),'night',round(fx[m0&~day].mean(),4),'n',m0.sum())
    print('  ',[round(fx[m0&((LT//3).astype(int)==k)].mean(),3) for k in range(8)])

