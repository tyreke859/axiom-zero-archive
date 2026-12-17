import pickle
exec(open("fetch.py").read().split("D={}")[0])
D=pickle.load(open("eurostat.pkl","rb"))
D["births"]=get("demo_r_births", time="2021")
D["old"]=get("demo_r_pjanind3", indic_de="PC_Y65_MAX", unit="PC", time="2021")
pickle.dump(D, open("eurostat.pkl","wb"))
import collections
print("beds levels", collections.Counter(len(g)-2 for (g,t) in D["beds"]))
