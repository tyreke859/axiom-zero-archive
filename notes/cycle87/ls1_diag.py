exec(open('ls1.py').read().split("print('places'")[0])
miss=[(tot[k],name[k],k in parts) for k in tot if tot[k]>=1e5 and k not in place2cbsa]
print(len(miss)); print(sorted(miss,reverse=True)[:15])
nm=[msaname[c] for c in msa if c not in bym]; print(len(nm), nm[:15])
