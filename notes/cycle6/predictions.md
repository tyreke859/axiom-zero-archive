# T05 Benford predictions — written BEFORE any data fetch or computation
Date written: 2026-11-05 ~8:03 PM PST (box clock America/Los_Angeles)

## Pass/fail rule (stated upfront)
- Primary: Nigrini MAD (mean absolute deviation of observed vs Benford proportions)
  - MAD ≤ 0.006 → "close conformity"
  - 0.006 < MAD ≤ 0.012 → "acceptable conformity"
  - 0.012 < MAD ≤ 0.015 → "marginally acceptable"
  - MAD > 0.015 → "nonconformity"
  Pass if MAD ≤ 0.012 (acceptable or better); report marginal separately.
- Secondary: Pearson χ² on digits 1..9, α = 0.05 (df=8, critical ≈ 15.507).
  Note: for large N, χ² will reject even tiny deviations; MAD is the more informative conformity metric at large N. Report both; decision uses MAD first, χ² as supplementary.

Benford P(d) = log10(1 + 1/d):
  d=1..9 → ≈ 0.3010, 0.1761, 0.1249, 0.0969, 0.0792, 0.0669, 0.0580, 0.0512, 0.0458

## Mechanisms and what they predict

### (a) Scale invariance
If the distribution of log10(x) is uniform on fractional parts (mantissas), first digits follow Benford. Scaling x by any constant just shifts the mantissa; invariance under scale → Benford. Predicts: data spanning many orders of magnitude with no preferred unit/scale should pass; data confined to a narrow range or with a preferred scale should fail.

### (b) Multiplicative processes
Products of independent positive RVs → log-sum → by CLT the sum of logs becomes roughly normal; if the variance of the log-sum is large enough that the normal covers many decades, the fractional parts are nearly uniform → Benford. Predicts: products of iid positive randoms should pass (if enough factors / enough variance); single-factor uniforms should fail.

### (c) Mixtures (Hill 1995)
Mixtures of distributions with different scales tend toward Benford even when components individually do not. Predicts: heterogeneous compilations spanning many sources/scales (country populations, earthquake catalogs over wide magnitude range) should pass; a single tightly-scaled set may fail.

## Dataset-by-dataset predictions

### 1. USGS earthquake energies
- Data: magnitudes M → energy E ∝ 10^(1.5 M) (Gutenberg–Richter / Kanamori; state exact formula used).
- Gutenberg–Richter: N(>M) ∝ 10^(−b M) with b≈1, so magnitudes are roughly exponential; energies are then roughly power-law over many decades.
- Prediction: **PASS** under (a) and (c). Energies span many orders of magnitude; magnitude catalog is a mixture over space/time. Caveat: if we use raw magnitudes (typically 1–9, narrow), they may FAIL Benford because they don't span decades in the value itself — energies should pass; magnitudes alone are ambiguous/likely fail.
- Will test energies (primary) and optionally magnitudes as contrast.

### 2. Country populations
- Span ~10^3 to ~10^9; many orders; heterogeneous countries = mixture.
- Prediction: **PASS** under (a) and (c). Classic Benford example. N is small (~200), so χ² has low power; MAD more informative.

### 3. CODATA physical constants
- Values as published (SI units chosen by convention). Different constants have unrelated units; the set is a heterogeneous compilation but each constant's magnitude is unit-convention dependent.
- Prediction: **MARGINAL or FAIL**. Scale invariance does NOT apply within a single constant (no free rescaling that stays in the table), and unit choices are human conventions that can bias leading digits. Mixture across unrelated quantities may push toward Benford (Hill), so possibly weak pass. Literature often finds physical constants only roughly Benford. I predict **weak/marginal pass or fail** — specifically MAD around the 0.012–0.020 border. If units were chosen adversarially, fail; if "natural" SI, maybe acceptable.

### 4. Controls (generative models stated)
- **Null control A — Uniform(1, 10^6)** iid samples: values concentrated by count toward large magnitudes but first digits of uniform on a linear interval are NOT Benford (more large first digits near the upper bound structure). Classic: uniform fails. Prediction: **FAIL**.
- **Pass control B — Log-uniform**: X = 10^U with U~Uniform(0, 6) exactly implies Benford mantissas. Prediction: **PASS** (by construction; sanity check of the test).
- **Pass control C — Multiplicative**: X = ∏_{i=1}^{12} U_i with U_i ~ Uniform(0.5, 1.5) independent; product of many positive factors. Prediction: **PASS** under (b) if variance of log X is large enough (12 factors of log-uniform-ish should be borderline-to-pass). I'll use 12 factors Uniform(1,2) product, n=10000.

## Disconfirmation search plan
Search for "Benford's law fails" / "when Benford does not hold" / reviews (Nigrini; Berger–Hill; Fewster). Expect: bounded data, assigned numbers (invoices with psychological pricing), data with a built-in scale (human heights, IQ), truncated ranges.

## What would surprise me
- Country populations FAIL → would challenge mixture/scale story for this classic case.
- Earthquake energies FAIL → would challenge power-law→Benford link.
- CODATA strong PASS → would suggest mixture-across-constants is enough despite unit conventions.
- Log-uniform FAIL → would mean my test code is broken.
