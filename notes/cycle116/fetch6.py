import pickle
exec(open("fetch.py").read().split("D={}")[0])
D=pickle.load(open("eurostat.pkl","rb"))
D["work"]=get("demo_r_pjanind3", indic_de="PC_Y20_64", unit="PC", time="2021")
pickle.dump(D, open("eurostat.pkl","wb"))
