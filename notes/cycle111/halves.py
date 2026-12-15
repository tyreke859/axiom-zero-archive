exec(open('/workspace/axiom-zero/notes/cycle111/ls.py').read().split("print('== LS1')")[0])
off=((lon30-LON+180)%360)-180
ci=((LAT+90)//10).astype(int); cj=((LON+180)//10).astype(int)%36
F=np.full((18,36),np.nan)
for a in range(18):
    for b in range(36):
        m=S&(ci==a)&(cj==b)
        if m.sum(): F[a,b]=np.angle(np.exp(1j*np.radians(off[m])).mean(),deg=True)
for lab,half in [('even years',S&(YR%2==0)),('odd years',S&(YR%2==1))]:
    s=half; y=fx[s]; B=base2(s)
    dE,_=logit(np.column_stack([B,H(UT[s]),H(LT[s])]),y)
    def gain(proxy):
        LTp=(UT[s]+proxy[s]/15)%24
        dEP,_=logit(np.column_stack([B,H(UT[s]),H(LT[s]),H(LTp)]),y); return dE-dEP
    obs=gain(lon30); G=[]
    for sh in range(1,36):
        for flip in (False,True):
            Fr=np.roll(F[::-1] if flip else F,sh,axis=1); o=Fr[ci,cj]; o=np.where(np.isnan(o),0,o)
            G.append(gain((LON+o+180)%360-180))
    G=np.array(G); q=np.quantile(G,0.95)
    print(f'{lab}: n {s.sum()} obs gain {obs:.2f} placebo mean {G.mean():.2f} 95% {q:.2f} p {(1+np.sum(G>=obs))/(1+len(G)):.3f} pass {obs>q}')
