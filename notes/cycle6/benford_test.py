#!/usr/bin/env python3
"""T05 Benford's law tests — USGS energies, country pops, CODATA, controls.
Predictions written first in predictions.md (not edited after seeing results).
Pass/fail: Nigrini MAD primary (PASS iff MAD≤0.012); χ² α=0.05 secondary.
"""
from __future__ import annotations
import json, math, re, csv
from pathlib import Path
import numpy as np
from scipy import stats

OUT = Path(__file__).resolve().parent
RNG = np.random.default_rng(20261105)

DIGITS = np.arange(1, 10)
P_BENFORD = np.log10(1 + 1 / DIGITS)

def mad_verdict(mad: float) -> str:
    if mad <= 0.006: return "close conformity"
    if mad <= 0.012: return "acceptable conformity"
    if mad <= 0.015: return "marginally acceptable"
    return "nonconformity"

def pass_fail(mad: float) -> str:
    return "PASS" if mad <= 0.012 else ("MARGINAL" if mad <= 0.015 else "FAIL")

def first_digit(x: float) -> int | None:
    if not np.isfinite(x) or x == 0:
        return None
    ax = abs(float(x))
    exp = math.floor(math.log10(ax))
    mant = ax / (10 ** exp)
    d = int(mant)
    if d < 1 or d > 9:
        if mant >= 10:
            mant = ax / (10 ** (exp + 1))
        elif mant < 1:
            mant = ax / (10 ** (exp - 1))
        d = int(mant)
    return d if 1 <= d <= 9 else None

def first_digits(arr) -> np.ndarray:
    return np.asarray([d for v in arr if (d := first_digit(v)) is not None], dtype=int)

def summarize(name: str, values, notes: str = "") -> dict:
    digits = first_digits(values)
    n = len(digits)
    counts = np.bincount(digits, minlength=10)[1:10].astype(float)
    obs = counts / n if n else counts
    expected = n * P_BENFORD
    chi2 = float(np.sum((counts - expected) ** 2 / expected)) if n else float("nan")
    p = float(1 - stats.chi2.cdf(chi2, 8)) if n else float("nan")
    mad = float(np.mean(np.abs(obs - P_BENFORD))) if n else float("nan")
    return {
        "name": name, "N": n,
        "counts": counts.astype(int).tolist(),
        "obs_props": [round(float(x), 6) for x in obs],
        "benford": [round(float(x), 6) for x in P_BENFORD],
        "chi2": chi2, "df": 8, "p_chi2": p,
        "chi2_reject_005": bool(p < 0.05) if n else None,
        "MAD": mad, "mad_verdict": mad_verdict(mad) if n else None,
        "decision_MAD_le_0.012": pass_fail(mad) if n else None,
        "notes": notes,
    }

def print_result(r: dict):
    print("=" * 72)
    print(r["name"])
    print(f"  N={r['N']}  MAD={r['MAD']:.6f} ({r['mad_verdict']})  decision={r['decision_MAD_le_0.012']}")
    print(f"  χ²={r['chi2']:.4f}  df=8  p={r['p_chi2']:.6g}  reject@0.05={r['chi2_reject_005']}")
    print(f"  counts 1..9: {r['counts']}")
    print(f"  obs props:   {r['obs_props']}")
    if r["notes"]:
        print(f"  notes: {r['notes']}")

# ---- 1. USGS ----
mags = []
mag_raw_str = []  # keep reported strings to see decimal places
for year in range(2020, 2025):
    with (OUT / f"eq_{year}.csv").open() as f:
        for row in csv.DictReader(f):
            if row.get("type") and row["type"] != "earthquake":
                continue
            s = row.get("mag") or ""
            try:
                m = float(s)
            except ValueError:
                continue
            if np.isfinite(m):
                mags.append(m)
                mag_raw_str.append(s.strip())
mags = np.asarray(mags, dtype=float)
energies = 10 ** (4.8 + 1.5 * mags)

# Decimal-place structure of reported magnitudes
from collections import Counter
def decimals(s):
    if "." in s: return len(s.split(".")[1])
    return 0
dec_counts = Counter(decimals(s) for s in mag_raw_str)
# Unique M mod 0.1 structure
unique_m = np.unique(np.round(mags, 3))

r_energy = summarize(
    "USGS earthquake energies (M≥4.5, 2020–2024, E=10^(4.8+1.5M) J)",
    energies,
    notes=(f"n_events={len(mags)}; mag[{mags.min():.2f},{mags.max():.2f}]; "
           f"log10E[{np.log10(energies).min():.2f},{np.log10(energies).max():.2f}]; "
           f"reported-mag decimal-place counts={dict(sorted(dec_counts.items()))}; "
           f"n_unique_M_rounded_3dp={len(unique_m)}"),
)
r_mag = summarize(
    "USGS magnitudes themselves (contrast; narrow range)",
    mags,
    notes="values live in ~[4.5,9]; first digit almost always 4–8",
)

# Continuous GR contrast: sample M from truncated exponential matching GR b≈1
# N(>M)∝10^(-bM) ⇒ pdf ∝ 10^(-bM) on [4.5, 8.5]; b=1
# Inverse CDF: M = M0 - log10(1 - U*(1-10^(-b*Δ))) / b   with Δ=M1-M0
b_gr, M0, M1 = 1.0, 4.5, 8.5
U = RNG.random(len(mags))
M_cont = M0 - np.log10(1 - U * (1 - 10 ** (-b_gr * (M1 - M0)))) / b_gr
E_cont = 10 ** (4.8 + 1.5 * M_cont)
r_energy_cont = summarize(
    "Synthetic continuous GR energies (b=1, M∈[4.5,8.5], same n; contrast)",
    E_cont,
    notes="same energy map; continuous M removes catalog 0.1-mag quantization",
)

# Lattice diagnostic: fractional parts of log10(E) for real catalog
fracs = np.log10(energies) % 1
# How many distinct frac bins at 1e-6 resolution
n_distinct_frac = len(np.unique(np.round(fracs, 6)))

# ---- 2. Populations ----
countries_meta = json.load(open(OUT / "wb_countries.json"))[1]
country_ids = {r["id"] for r in countries_meta if r.get("region", {}).get("value") != "Aggregates"}
pop_raw = json.load(open(OUT / "pop_wb.json"))[1]
pops, pop_names = [], []
for row in pop_raw:
    iso3 = row.get("countryiso3code") or ""
    val = row.get("value")
    if iso3 in country_ids and val is not None:
        pops.append(float(val)); pop_names.append(row["country"]["value"])
pops = np.asarray(pops, dtype=float)
meta0 = json.load(open(OUT / "pop_wb.json"))[0]
r_pop = summarize(
    "World Bank country populations 2023 (non-aggregate countries)",
    pops,
    notes=(f"n={len(pops)}; range[{pops.min():.0f},{pops.max():.0f}]; "
           f"API lastupdated={meta0.get('lastupdated')}; "
           f"MAD sits at Nigrini marginal/nonconformity border"),
)

# ---- 3. CODATA (fixed: value starts at column 60) ----
codata_vals, codata_labels = [], []
text = (OUT / "allascii.txt").read_text().splitlines()
started = False
for line in text:
    if set(line.strip()) == {"-"} and len(line.strip()) > 20:
        started = True
        continue
    if not started or len(line) < 65:
        continue
    qty = line[:60].rstrip()
    rest = line[60:]
    # value token up to uncertainty: number with internal spaces, optional ..., optional e±N
    vm = re.match(
        r"([0-9][0-9 ]*(?:\.[0-9 ]*)?(?:\.\.\.)?(?:\s*e[+-]?\s*[0-9]+)?)",
        rest,
    )
    if not vm:
        continue
    raw = vm.group(1).strip()
    if "..." in raw:
        raw = raw.split("...")[0] + ("" if "e" not in raw.lower() else "e" + raw.lower().split("e", 1)[1])
        # for '1.054 571 817... e-34' → take '1.054571817' * 10^-34
        parts = vm.group(1)
        # reparse: digits before ..., then optional e-part after
        before = parts.split("...")[0]
        em = re.search(r"e[+-]?\s*[0-9]+", parts, flags=re.I)
        cleaned = re.sub(r"\s+", "", before)
        if em:
            cleaned += re.sub(r"\s+", "", em.group(0))
    else:
        cleaned = re.sub(r"\s+", "", raw)
    cleaned = cleaned.replace("E", "e")
    try:
        val = float(cleaned)
    except ValueError:
        continue
    if not np.isfinite(val) or val == 0:
        continue
    codata_vals.append(val)
    codata_labels.append(qty)

codata_vals = np.asarray(codata_vals, dtype=float)
# sanity checks against known constants
assert abs(codata_vals[0] - 7294.29954171) < 1e-6, codata_vals[0]
assert any(abs(v - 6.02214076e23) / 6.02214076e23 < 1e-9 for v in codata_vals), "NA missing"
r_codata = summarize(
    "CODATA 2022 fundamental constants (allascii.txt published values)",
    codata_vals,
    notes=(f"n_parsed={len(codata_vals)} / 355 lines; "
           f"log10|v|[{np.log10(np.abs(codata_vals)).min():.2f},{np.log10(np.abs(codata_vals)).max():.2f}]; "
           f"first value check alpha/e mass ratio={codata_vals[0]}"),
)

# ---- 4. Controls ----
n_ctrl = 20000
uniform = RNG.uniform(1.0, 1e6, size=n_ctrl)
r_uniform = summarize(
    "Control A: Uniform(1, 1e6) iid (null; should FAIL)",
    uniform,
    notes="generative: X~Unif(1,1e6)",
)

logunif = 10 ** RNG.uniform(0.0, 6.0, size=n_ctrl)
r_logunif = summarize(
    "Control B: Log-uniform 10^U, U~Unif(0,6) (should PASS by construction)",
    logunif,
    notes="generative: exact Benford mantissas in continuum limit",
)

# Original multiplicative (under-dispersed) — keep as recorded failure of my prediction
factors12 = RNG.uniform(1.0, 2.0, size=(n_ctrl, 12))
prod12 = factors12.prod(axis=1)
r_mult12 = summarize(
    "Control C: Product of 12 iid Unif(1,2) (predicted PASS; span check)",
    prod12,
    notes=(f"log10(X) span={np.ptp(np.log10(prod12)):.2f} decades "
           f"[{np.log10(prod12).min():.2f},{np.log10(prod12).max():.2f}]"),
)

# Wider multiplicative: 40 factors of Unif(0.5, 2.0) → much larger log-variance
factors40 = RNG.uniform(0.5, 2.0, size=(n_ctrl, 40))
prod40 = factors40.prod(axis=1)
r_mult40 = summarize(
    "Control C2: Product of 40 iid Unif(0.5,2) (multiplicative, wide span)",
    prod40,
    notes=(f"log10(X) span={np.ptp(np.log10(prod40)):.2f} decades "
           f"[{np.log10(prod40).min():.2f},{np.log10(prod40).max():.2f}]"),
)

narrow = RNG.uniform(150.0, 200.0, size=n_ctrl)
r_narrow = summarize(
    "Control D: Uniform(150,200) narrow (should FAIL; preferred scale)",
    narrow,
    notes="analogue of bounded anthropometric data",
)

results = [r_energy, r_energy_cont, r_mag, r_pop, r_codata,
           r_uniform, r_logunif, r_mult12, r_mult40, r_narrow]

print("BENFORD P(d) =", [round(float(x), 6) for x in P_BENFORD])
print("Decision rule: PASS iff MAD ≤ 0.012 (Nigrini acceptable); MARGINAL if ≤0.015; else FAIL.")
print("χ² secondary at α=0.05, df=8 (crit≈15.507).\n")
for r in results:
    print_result(r)

print("\n" + "=" * 72)
print("LATTICE DIAGNOSTIC (USGS energies)")
print(f"  distinct log10(E) fractional parts (1e-6 bins): {n_distinct_frac}")
print(f"  reported magnitude decimal-place counts: {dict(sorted(dec_counts.items()))}")
print(f"  n unique M at 3 d.p.: {len(unique_m)}")

print("\n" + "=" * 72)
print("PREDICTION vs OUTCOME")
pred = {
    r_energy["name"]: "PASS (scale/mixture)",
    r_energy_cont["name"]: "(not predicted; post-hoc continuous contrast)",
    r_mag["name"]: "FAIL",
    r_pop["name"]: "PASS",
    r_codata["name"]: "MARGINAL/FAIL",
    r_uniform["name"]: "FAIL",
    r_logunif["name"]: "PASS",
    r_mult12["name"]: "PASS",
    r_mult40["name"]: "(follow-up; enough span → expect PASS)",
    r_narrow["name"]: "FAIL",
}
for r in results:
    print(f"  {r['decision_MAD_le_0.012']:8s} MAD={r['MAD']:.4f} | pred: {pred[r['name']]}")
    print(f"           {r['name']}")

summary = {
    "decision_rule": "PASS iff MAD<=0.012; MARGINAL if MAD<=0.015; else FAIL. χ² α=0.05 df=8 secondary.",
    "energy_formula": "E_joules = 10**(4.8 + 1.5*M)  [USGS/Gutenberg–Richter conventional]",
    "n_quakes": int(len(mags)),
    "n_countries": int(len(pops)),
    "n_codata": int(len(codata_vals)),
    "mag_decimal_place_counts": {str(k): v for k, v in sorted(dec_counts.items())},
    "n_distinct_log10E_frac_1e-6": int(n_distinct_frac),
    "results": results,
    "codata_sanity_first_value": float(codata_vals[0]),
    "codata_labels_sample": codata_labels[:5],
}
with (OUT / "benford_results.json").open("w") as f:
    json.dump(summary, f, indent=2)
with (OUT / "benford_results.csv").open("w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["dataset","N","MAD","mad_verdict","decision","chi2","p_chi2",
                "c1","c2","c3","c4","c5","c6","c7","c8","c9"])
    for r in results:
        w.writerow([r["name"], r["N"], f"{r['MAD']:.6f}", r["mad_verdict"],
                    r["decision_MAD_le_0.012"], f"{r['chi2']:.4f}", f"{r['p_chi2']:.6g}",
                    *r["counts"]])
print(f"\nWrote benford_results.json / .csv")
print("CODATA first 3:", list(zip(codata_labels[:3], codata_vals[:3])))
print("Pop first 3:", list(zip(pop_names[:3], pops[:3])))
