#!/usr/bin/env python3
"""Cycle 9 / T09: Landauer bound kT ln2 and experimental margins.
Reproducible numbers for journal E047.
"""
from __future__ import annotations
import json, math
from pathlib import Path

OUT = Path(__file__).resolve().parent

# CODATA 2018/2022: Boltzmann constant is exact by SI definition
K_B = 1.380649e-23  # J/K
T = 300.0  # K (room-temperature convention used by the papers)
LN2 = math.log(2)

def landauer_J(T: float = T) -> float:
    return K_B * T * LN2

def gen_bound_kT(p: float) -> float:
    """Generalized Landauer for success probability p (Berut eq. 1).
    <Q>/(kT) >= ln2 + p ln p + (1-p) ln(1-p)
    """
    if p == 1.0:
        return LN2
    if p == 0.0 or p == 0.5:
        return 0.0 if p == 0.5 else float("nan")
    return LN2 + p * math.log(p) + (1 - p) * math.log(1 - p)

def main() -> None:
    bound_J = landauer_J()
    bound_zJ = bound_J * 1e21
    print(f"k_B (CODATA exact) = {K_B} J/K")
    print(f"T = {T} K")
    print(f"kT ln2 = {bound_J:.12e} J")
    print(f"       = {bound_zJ:.6f} zJ  (papers often round to 2.8 zJ)")
    print(f"       = {LN2:.9f} kT")

    # Hong et al. arXiv:1411.6730 / Sci Adv 2016 quoted numbers
    hong = {
        "five_trials_zJ": (6.09, 1.43),
        "temp_set_zJ": (4.2, 0.9),
        "paper_bound_zJ": 2.8,
    }
    print("\nHong nanomagnet dissipation vs my bound:")
    for name, (m, s) in [
        ("five_trials", hong["five_trials_zJ"]),
        ("temp_set", hong["temp_set_zJ"]),
    ]:
        mult = m / bound_zJ
        in_kT = m / bound_zJ * LN2
        sigma = (m - bound_zJ) / s
        print(
            f"  {name}: {m}±{s} zJ = {mult:.3f}±{s/bound_zJ:.3f} × bound "
            f"= {in_kT:.3f}±{s/bound_zJ*LN2:.3f} kT; "
            f"{sigma:.2f}σ above bound"
        )

    # Jun, Gavrilov, Bechhoefer PRL 2014 Table 1
    jun_full = (0.71, 0.03)  # asymptotic work / kT
    jun_none = (0.05, 0.03)
    print("\nJun/Gavrilov/Bechhoefer PRL 2014 asymptotic <W>/kT:")
    print(
        f"  full erasure: {jun_full[0]}±{jun_full[1]} vs ln2={LN2:.4f}; "
        f"Δ={(jun_full[0]-LN2):.4f} = {(jun_full[0]-LN2)/jun_full[1]:.2f}σ"
    )
    print(
        f"  no erasure:   {jun_none[0]}±{jun_none[1]} vs 0; "
        f"{jun_none[0]/jun_none[1]:.2f}σ from 0"
    )

    print("\nGeneralized Landauer bound (kT units) vs success p:")
    rows = []
    for p in (1.0, 0.99, 0.95, 0.90, 0.80, 0.50):
        b = gen_bound_kT(p)
        rows.append({"p": p, "bound_kT": b, "frac_of_full": b / LN2 if LN2 else None})
        print(f"  p={p:.2f}: {b:.6f} kT ({100*b/LN2:.1f}% of full)")

    result = {
        "k_B": K_B,
        "T_K": T,
        "kT_ln2_J": bound_J,
        "kT_ln2_zJ": bound_zJ,
        "kT_ln2_in_kT": LN2,
        "hong_arXiv_1411.6730": hong,
        "hong_margins": {
            "five_trials": {
                "zJ": hong["five_trials_zJ"],
                "mult_of_bound": hong["five_trials_zJ"][0] / bound_zJ,
                "sigma_above_bound": (hong["five_trials_zJ"][0] - bound_zJ)
                / hong["five_trials_zJ"][1],
            },
            "temp_set": {
                "zJ": hong["temp_set_zJ"],
                "mult_of_bound": hong["temp_set_zJ"][0] / bound_zJ,
                "sigma_above_bound": (hong["temp_set_zJ"][0] - bound_zJ)
                / hong["temp_set_zJ"][1],
            },
        },
        "jun_PRL_2014": {
            "full_erasure_asym_kT": jun_full,
            "no_erasure_asym_kT": jun_none,
            "ln2": LN2,
        },
        "generalized_bound_rows": rows,
    }
    path = OUT / "landauer_numbers.json"
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(f"\nWrote {path}")

if __name__ == "__main__":
    main()
