import pickle
exec(open("fetch.py").read().split("D={}")[0])
D=pickle.load(open("eurostat.pkl","rb"))
D["work"]=get("demo_r_pjanind3", indic_de="PC_Y15_64", unit="PC", time="2021")
for kw in ({"unit":"NR"},{"unit":"NR","med_spec":"TOTAL"},{}):
    try: D["phys"]=get("hlth_rs_physreg", time="2021", **kw); print("phys ok",kw); break
    except Exception as e: print("phys fail",kw,e)
pickle.dump(D, open("eurostat.pkl","wb"))
