import pickle
exec(open("fetch.py").read().split("D={}")[0])
D=pickle.load(open("eurostat.pkl","rb"))
for y,n in ((2021,"beds"),(2019,"beds19")):
    D[n]=get("hlth_rs_bdsrg2", unit="NR", time=str(y))
pickle.dump(D, open("eurostat.pkl","wb"))
