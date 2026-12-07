import pandas as pd, numpy as np, json
S=pd.read_csv('pairs_summary.csv'); S['known']=S.known.fillna(''); SH=pd.read_csv('shiftcheck.csv')
pd.set_option('display.width',260); pd.set_option('display.max_rows',400); pd.set_option('display.max_colwidth',60)
fams={'pw':'q_primary_pw','detr':'q_detr','hp':'q_hp','mi':'q_mi'}
print('counts: pairs',len(S),S.res.value_counts().to_dict())
for f,q in fams.items():
    k=S[q]<0.05; ho=('holm_primary_pw' if f=='pw' else 'holm_'+f)
    print(f,'q<0.05:',k.sum(),'(known',(k&(S.known!='')).sum(),') holm<0.05:',(S[ho]<0.05).sum())
CON=json.load(open('meta.json'))['controls']
def row(r):
    return pd.Series(dict(res=r.res,pair=f"{r.a}~{r.b}",n=r.n,pw=f"r={r.pw_best_r:+.2f}@{r.pw_best_lag} q={r.q_primary_pw:.3f}",
        detr=f"r={r.detr_best_r:+.2f}@{r.detr_best_lag} q={r.q_detr:.3f}",
        hp=(f"r={r.hp_best_r:+.2f}@{int(r.hp_best_lag)} q={r.q_hp:.3f}" if pd.notna(r.get('hp_best_r')) else '-'),
        mi=f"@{r.mi_best_lag} q={r.q_mi:.3f}",known=r.known))
print('\nCONTROLS'); 
for a,b in CON:
    k=((S.a==a)&(S.b==b))|((S.a==b)&(S.b==a)); print(S[k].apply(row,axis=1).to_string(index=False,header=False))
S['anyq']=S[list(fams.values())].min(axis=1)
print('\nUNKNOWN q<0.05 any family'); print(S[(S.known=='')&(S.anyq<0.05)].apply(row,axis=1).to_string(index=False))
print('\nUNKNOWN near-miss 0.05<=min q<0.15'); print(S[(S.known=='')&(S.anyq>=0.05)&(S.anyq<0.15)].apply(row,axis=1).to_string(index=False))
print('\nshift-check unknown'); print(SH[SH.known.isna()|(SH.known=='')].to_string(index=False))
print('\nshift-check failures (p_shift>0.05)'); print(SH[SH.p_shift>0.05].to_string(index=False))
