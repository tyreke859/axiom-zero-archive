"""T02 Cycle 0: pairwise tensions among alpha^-1 determinations (values as published; see E002 sources)."""
import itertools, math
vals = {  # alpha^-1 - 137.035999 (in units of 1e-9), sigma (1e-9)   <- original comment, kept. CORRECTION 2026-10-31 (E016): the numbers are in units of 1e-6, not 1e-9
 "Cs recoil, Parker+ 2018 (Science)": (0.046, 0.027),
 "Rb recoil, Morel+ 2020 (Nature)": (0.206, 0.011),
 "e g-2 + QED, Fan+ 2023 (PRL)": (0.166, 0.015),
 "CODATA 2022 (NIST allascii)": (0.177, 0.021),
}
for (a,(x,sx)),(b,(y,sy)) in itertools.combinations(vals.items(),2):
    if "CODATA" in a+b: continue  # CODATA is a fit including the others; not independent
    print(f"{a:38s} vs {b:32s}: Δ={(y-x)*1e3:+6.0f}e-12  -> {abs(y-x)/math.hypot(sx,sy):.1f} σ")
