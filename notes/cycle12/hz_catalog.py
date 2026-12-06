#!/usr/bin/env python3
"""Count NASA Exoplanet Archive confirmed planets near Earth size and the HZ.

Catalog counts are detection-biased and are NOT occurrence rates (η⊕).
Kopparapu 2014 (AJ 787, L29 / arXiv:1404.5292) 1 M⊕ coefficients.
Insolation: prefer pl_insol; else 10**st_lum / a^2; else (R*)^2*(Teff/5772)^4 / a^2.
"""
import csv, json, math
from collections import Counter
from pathlib import Path

# Kopparapu et al. 2014 Table 1, 1 Earth-mass planet
# S_eff = S0 + a T* + b T*^2 + c T*^3 + d T*^4, T* = Teff - 5780
HZ = {
    "recent_venus":      dict(S0=1.776, a=2.136e-4, b=2.533e-8, c=-1.332e-11, d=-3.097e-15),
    "runaway_greenhouse": dict(S0=1.107, a=1.332e-4, b=1.580e-8, c=-8.308e-12, d=-1.931e-15),
    "max_greenhouse":    dict(S0=0.356, a=6.171e-5, b=1.698e-9, c=-3.198e-12, d=-5.575e-16),
    "early_mars":        dict(S0=0.320, a=5.547e-5, b=1.526e-9, c=-2.874e-12, d=-5.011e-16),
}

def seff(name, teff):
    p = HZ[name]
    T = teff - 5780.0
    return p["S0"] + p["a"]*T + p["B".lower()]*T**2 + p["c"]*T**3 + p["d"]*T**4

def seff_ok(name, teff):
    p = HZ[name]
    T = teff - 5780.0
    return p["S0"] + p["a"]*T + p["b"]*T**2 + p["c"]*T**3 + p["d"]*T**4

def fnum(x):
    if x is None or x == "":
        return None
    try:
        return float(x)
    except ValueError:
        return None

def insolation(row):
    ins = fnum(row.get("pl_insol"))
    if ins is not None and ins > 0:
        return ins, "pl_insol"
    lum = fnum(row.get("st_lum"))
    a = fnum(row.get("pl_orbsmax"))
    if lum is not None and a is not None and a > 0:
        return (10.0 ** lum) / (a * a), "L/a^2"
    teff = fnum(row.get("st_teff"))
    rstar = fnum(row.get("st_rad"))
    if teff is not None and rstar is not None and a is not None and a > 0:
        return (rstar ** 2) * ((teff / 5772.0) ** 4) / (a * a), "R2T4/a2"
    return None, None

path = Path(__file__).resolve().parent / "catalog_rade.csv"
rows = list(csv.DictReader(path.open()))

enriched = []
for r in rows:
    rade = fnum(r["pl_rade"])
    teff = fnum(r["st_teff"])
    ins, src = insolation(r)
    rec = dict(r)
    rec["_rade"] = rade
    rec["_teff"] = teff
    rec["_ins"] = ins
    rec["_ins_src"] = src
    rec["_cons"] = False
    rec["_opt"] = False
    if ins is not None and teff is not None and 2600 <= teff <= 7200:
        s_in_c = seff_ok("runaway_greenhouse", teff)
        s_out_c = seff_ok("max_greenhouse", teff)
        s_in_o = seff_ok("recent_venus", teff)
        s_out_o = seff_ok("early_mars", teff)
        rec["_s_in_c"] = s_in_c
        rec["_s_out_c"] = s_out_c
        rec["_s_in_o"] = s_in_o
        rec["_s_out_o"] = s_out_o
        rec["_cons"] = (s_out_c <= ins <= s_in_c)
        rec["_opt"] = (s_out_o <= ins <= s_in_o)
    enriched.append(rec)

# Solar-Teff spot check of coefficients
spot = {k: seff_ok(k, 5780.0) for k in HZ}
assert abs(spot["runaway_greenhouse"] - 1.107) < 1e-9
assert abs(spot["recent_venus"] - 1.776) < 1e-9
assert abs(spot["max_greenhouse"] - 0.356) < 1e-9
assert abs(spot["early_mars"] - 0.320) < 1e-9

def count(pred):
    return sum(1 for r in enriched if pred(r))

def listing(pred):
    out = []
    for r in enriched:
        if pred(r):
            out.append({
                "name": r["pl_name"],
                "host": r["hostname"],
                "method": r["discoverymethod"],
                "year": r["disc_year"],
                "facility": r["disc_facility"],
                "rade": r["_rade"],
                "insol": r["_ins"],
                "ins_src": r["_ins_src"],
                "teff": r["_teff"],
                "dist": fnum(r["sy_dist"]),
                "sptype": r.get("st_spectype") or "",
                "period": fnum(r["pl_orbper"]),
                "cons": r["_cons"],
                "opt": r["_opt"],
            })
    out.sort(key=lambda x: (x["rade"] is None, x["rade"] or 99, x["name"]))
    return out

bins = {
    "n_input_0p3_2p5": len(enriched),
    "n_with_rade": count(lambda r: r["_rade"] is not None),
    "n_with_insol_any": count(lambda r: r["_ins"] is not None),
    "n_insol_from_pl_insol": count(lambda r: r["_ins_src"] == "pl_insol"),
    "n_insol_from_La2": count(lambda r: r["_ins_src"] == "L/a^2"),
    "n_insol_from_R2T4": count(lambda r: r["_ins_src"] == "R2T4/a2"),
    "n_0p5_1p5": count(lambda r: r["_rade"] is not None and 0.5 <= r["_rade"] <= 1.5),
    "n_0p8_1p5": count(lambda r: r["_rade"] is not None and 0.8 <= r["_rade"] <= 1.5),
    "n_0p5_2p0": count(lambda r: r["_rade"] is not None and 0.5 <= r["_rade"] <= 2.0),
}

# HZ membership by radius cuts
for rmin, rmax, tag in [(0.5, 1.5, "0p5_1p5"), (0.8, 1.5, "0p8_1p5"),
                        (0.5, 2.0, "0p5_2p0"), (0.5, 2.5, "0p5_2p5")]:
    bins[f"cons_{tag}"] = count(lambda r, a=rmin, b=rmax: r["_cons"] and r["_rade"] is not None and a <= r["_rade"] <= b)
    bins[f"opt_{tag}"] = count(lambda r, a=rmin, b=rmax: r["_opt"] and r["_rade"] is not None and a <= r["_rade"] <= b)
    # FGK 4800-6300 as Bryson 2021
    bins[f"cons_{tag}_brysonT"] = count(
        lambda r, a=rmin, b=rmax: r["_cons"] and r["_rade"] is not None and a <= r["_rade"] <= b
        and r["_teff"] is not None and 4800 <= r["_teff"] <= 6300)
    bins[f"opt_{tag}_brysonT"] = count(
        lambda r, a=rmin, b=rmax: r["_opt"] and r["_rade"] is not None and a <= r["_rade"] <= b
        and r["_teff"] is not None and 4800 <= r["_teff"] <= 6300)
    # M dwarfs Teff < 4000
    bins[f"cons_{tag}_M"] = count(
        lambda r, a=rmin, b=rmax: r["_cons"] and r["_rade"] is not None and a <= r["_rade"] <= b
        and r["_teff"] is not None and r["_teff"] < 4000)
    bins[f"opt_{tag}_M"] = count(
        lambda r, a=rmin, b=rmax: r["_opt"] and r["_rade"] is not None and a <= r["_rade"] <= b
        and r["_teff"] is not None and r["_teff"] < 4000)

# Simple solar-HZ insolation cuts (no Teff dependence) for comparison
for lo, hi, name in [(0.356, 1.107, "solar_cons"), (0.320, 1.776, "solar_opt"), (0.25, 4.0, "petigura")]:
    bins[f"{name}_0p5_1p5"] = count(
        lambda r, lo=lo, hi=hi: r["_ins"] is not None and lo <= r["_ins"] <= hi
        and r["_rade"] is not None and 0.5 <= r["_rade"] <= 1.5)

lists = {
    "cons_0p5_1p5": listing(lambda r: r["_cons"] and r["_rade"] is not None and 0.5 <= r["_rade"] <= 1.5),
    "opt_0p5_1p5": listing(lambda r: r["_opt"] and r["_rade"] is not None and 0.5 <= r["_rade"] <= 1.5),
    "cons_0p5_1p5_brysonT": listing(
        lambda r: r["_cons"] and r["_rade"] is not None and 0.5 <= r["_rade"] <= 1.5
        and r["_teff"] is not None and 4800 <= r["_teff"] <= 6300),
    "opt_0p5_2p0": listing(lambda r: r["_opt"] and r["_rade"] is not None and 0.5 <= r["_rade"] <= 2.0),
}

# method / facility breakdown for conservative 0.5-1.5
methods = Counter(x["method"] for x in lists["cons_0p5_1p5"])
facilities = Counter(x["facility"] for x in lists["cons_0p5_1p5"])
teff_bins = Counter()
for x in lists["cons_0p5_1p5"]:
    t = x["teff"]
    if t is None:
        teff_bins["unknown"] += 1
    elif t < 4000:
        teff_bins["M_<4000K"] += 1
    elif t < 4800:
        teff_bins["earlyK_4000_4800"] += 1
    elif t <= 6300:
        teff_bins["GK_4800_6300"] += 1
    else:
        teff_bins["hotter_>6300"] += 1

# Solar HZ widths at a few Teff for documentation
teff_demo = {}
for T in (3000, 3500, 4000, 4800, 5300, 5780, 6300):
    teff_demo[str(T)] = {k: seff_ok(k, T) for k in HZ}

out = {
    "n_total_pscomppars": 6464,
    "n_with_any_rade_archive": 6414,
    "kopparapu_solar_check": spot,
    "teff_demo_seff": teff_demo,
    "bins": bins,
    "methods_cons_0p5_1p5": methods,
    "facilities_cons_0p5_1p5": facilities,
    "teff_bins_cons_0p5_1p5": teff_bins,
    "lists": lists,
}
# convert Counters
out["methods_cons_0p5_1p5"] = dict(methods)
out["facilities_cons_0p5_1p5"] = dict(facilities)
out["teff_bins_cons_0p5_1p5"] = dict(teff_bins)

Path("hz_counts.json").write_text(json.dumps(out, indent=2))

print("=== BINS ===")
for k, v in sorted(bins.items()):
    print(f"{k:32s} {v}")
print("\n=== methods cons 0.5-1.5 ===", dict(methods))
print("=== teff bins cons 0.5-1.5 ===", dict(teff_bins))
print("\n=== conservative 0.5-1.5 Rearth planets ===")
for x in lists["cons_0p5_1p5"]:
    print(f"  {x['name']:22s} R={x['rade']:.2f} S={x['insol']:.3f} Teff={x['teff']:.0f} "
          f"d={x['dist']} {x['method']} {x['facility']} {x['year']}")
print(f"\nopt 0.5-1.5 count: {len(lists['opt_0p5_1p5'])}")
print(f"cons 0.5-1.5 Bryson T: {len(lists['cons_0p5_1p5_brysonT'])}")
print("Bryson-T names:", [x['name'] for x in lists['cons_0p5_1p5_brysonT']])
print("solar-Teff Seff check:", spot)
