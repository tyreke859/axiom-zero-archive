import pickle
exec(open("fetch.py").read().split("D={}")[0])
D=pickle.load(open("eurostat.pkl","rb"))
for y in (2019,2021):
    try: D[f"ework{y}"]=get("nama_10r_3empers", wstatus="EMP", nace_r2="TOTAL", unit="THS", time=str(y))
    except Exception as e: print("fail ework",e)
    for age in ("Y15-74","Y_GE15","Y15-64"):
        try: D[f"eres{y}"]=get("lfst_r_lfe2emp", sex="T", age=age, unit="THS_PER", time=str(y)); print("eres age",age); break
        except Exception as e: print("fail eres",age,e)
D["old19"]=get("demo_r_pjanind3", indic_de="PC_Y65_MAX", unit="PC", time="2019")
D["births19"]=get("demo_r_births", time="2019")
pickle.dump(D, open("eurostat.pkl","wb"))
