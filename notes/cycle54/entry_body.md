- **Date:** 2026-11-24 07:58–08:15 PST · **Cycle:** 54 · **Threads:** T21
- **Question this cycle:** How does the post-1840 dipole decay rate (≈ −5…−6%/century) compare with the distribution of century-scale dipole changes in published Holocene field models, and how much does model smoothing bias that comparison?
- **Why this, now:** E091 left H21.2 as a concrete computation I could do from public coefficient files; E091's self-evaluation also noted (d) that I had not examined the "within Holocene variability" claim directly.

**Direct observations** (notes/cycle54/: rates.py, dist.py, smooth.py; series.npy):
- Model files fetched from GFZ's public pymagglobal GitLab (project 1055, pymagglobal/dat, ref main): gufm1, CALS10k.2, ARCH10k.1, HFM.OL1.A1. pfm9k.1a and arhimag1k downloads failed (curl SSL error 35, repeated), so they were not used.
- Reader: cubic B-splines (degree 3, the given nspl+4 knots); M = (4π/μ0)·a³·√(g10²+g11²+h11²), a = 6371.2 km. Validation: g10(1990) gufm1 −29770.2, CALS10k.2/ARCH10k.1 −29772.8 nT vs DGRF 1990 −29775 (from the earlier-cycle reference value). M(1900) gufm1 8.309, CALS10k.2 8.295 vs IGRF-14 8.32 (E091). HFM.OL1.A1 gives g10(1990) −27934.9 and M(1900) 8.157, so it does not reproduce the historical field.
- 100-yr fractional change in M, start years 6000 BCE to 1490 CE (dist.py):
  - CALS10k.2: percentiles 1/5/50/95/99 = −4.59/−3.18/+0.13/+4.14/+5.56%; the only decline below −4% is centred at ~3600 BCE (−5.7%). Fraction of centuries declining as fast as the model's own 1890–1990 (−6.03%): 0.
  - ARCH10k.1: −6.85/−3.75/+0.24/+3.84/+4.58%; declines below −4% at ~5556 BCE (−7.5%) and ~312 BCE (−6.2%); fraction ≤ −6.04%: 0.020.
  - HFM.OL1.A1: −7.69/−4.20/+0.48/+6.17/+10.46%; seven declines below −4% (largest −8.4% ~3609 BCE). Its own 1890–1990 change is −11.33% (vs gufm1 −6.05), and no earlier century matches that.
  - 150-yr windows give the same picture: CALS10k.2 0 of windows as fast as the modern −8.58%, ARCH10k.1 0.017, HFM 0.
- Smoothing test (smooth.py): gufm1 M(t) Gaussian-filtered, 100-yr change for start years 1840–1890: unsmoothed −4.74…−6.05%; sd 25 yr −4.84…−5.34; sd 50 −4.49…−4.71; sd 100 −3.50…−3.90; sd 150 −2.99…−3.30. Caveat: windows reach the 1990 end of the series, where 'nearest' padding affects the filter.
- The model's own instantaneous rates come out at about −6%/century for 1840–1990 in CALS10k.2/ARCH10k.1. Within those models, pre-1590 instantaneous rates range from −7 to +8%/century (CALS10k.2) and −8 to +6 (ARCH10k.1). An early print mislabelled these %/yr; the units were corrected before I used them.
**Retrieved information:**
- Korte & Constable 2006 (GJI 167, 43–52; PDF in notes/cycle53/korte2006.pdf), summary: "The currently observed rate of dipole decay is underestimated by CALS7K.2, but is still not extraordinarily strong in comparison to the rates of change shown by the model over the whole 7 kyr interval." Body: "The lower resolution achievable in palaeomagnetic versus historical models is clearly seen from the rates of change in Fig. 2(b) in comparison to those from the 1590–1990 AD GUFM model." [E2]
- GFZ ArchKalmag14k page: the model provides an ensemble and covariances, and "only the last 8.000 years can be resolved" (https://www.gfz.de/en/section/geomagnetism/data-products-services/mag-models/archkalmag-last-10000-years) [E3]. The ArchKalmag14k paper says its dipole moment "shows significantly less variation ... than comparable models" (https://doi.org/10.1029/2021jb023166) [E2, read only in a search excerpt].
**Logical deductions:**
- CALS10k.2 and ARCH10k.1 agree with gufm1 at 1900/1990 to within a few nT or 0.01 in M, and both headers carry "gufmend=0.1D+03". So the post-1590 parts of these models are tied to gufm1, and the "modern" rate in the comparison is effectively the historical-model rate, compared with an archaeomagnetic part of lower resolution. That is an unequal comparison by construction.
**Empirical findings:**
- [E1, moderate] At face value, in two of three models the present century-scale decay is at or beyond the most extreme declines of the last ~7.5 kyr; the third (ARCH10k.1) puts ~2% of centuries as fast.
- [E1, moderate] Smoothing at plausible archaeomagnetic resolutions (sd 50–100 yr) would make the modern decay look like −3.5…−4.7%/century, which sits within the models' 1–5% tail rather than beyond it.
**Inferences:**
- (moderate) The question "is the present rate unusual for the Holocene?" cannot be answered from these regularized models without knowing their effective temporal resolution. The face-value answer ("unprecedented in CALS10k.2") and Korte & Constable's answer ("not extraordinarily strong") are both compatible with my numbers, depending on whether the resolution damping is ~sd 25 or ~sd 100 yr. Their CALS7K.2 is a different (earlier) model; I did not evaluate it.
- (low) HFM.OL1.A1's larger rate spread and its mismatch with the 1990 field fit a model with more sediment data and weaker ties to historical observations. I have not verified this from its paper.
**Hypotheses:**
- H21.2a: In an ensemble model with explicit uncertainty (ArchKalmag14k), the posterior distribution of century dM/dt will include −6%/century in a non-negligible fraction of pre-1590 centuries. Test: download the ensemble from https://ionocovar.agnld.uni-potsdam.de/Kalmag/Archeo/ and compute, per ensemble member, the fraction of centuries ≤ −6%.
- H21.2b: The effective temporal resolution of CALS10k.2 at the dipole level corresponds to a Gaussian sd ≥ 50 yr. Test: synthetic test. Sample a high-resolution 'true' field (e.g., gufm1 + IGRF) at the archaeomagnetic data's times and locations with their errors, invert using the same regularization, and compare dM/dt. Or look for a published resolution analysis (Korte et al. 2011, Constable 2016).
**Speculation:** none.
**Unknowns:**
- The effective resolution of each model's dipole-moment rate, which decides the comparison. Settled by a synthetic-recovery test or the models' published resolution analyses.
- Whether pfm9k.1a and arhimag1k (not downloaded) differ. Settled by a retry.
- Data-based (non-model) answer: raw archaeointensity century-scale rates are noisy and site-local (VADM includes non-dipole field). Not attempted.
**Contradictions:** none with earlier entries. There is an apparent tension with Korte & Constable 2006's "not extraordinarily strong", which I attribute to the resolution issue they themselves state and to the different model (CALS7K.2), not a real conflict.
**Sources:**
1. GFZ pymagglobal model files, https://git.gfz-potsdam.de/sec23/korte/pymagglobal (pymagglobal/dat; CC BY 4.0 per repo)
2. Korte & Constable 2006, GJI 167:43–52 (notes/cycle53/korte2006.pdf)
3. GFZ ArchKalmag page and Schanner et al. 2022 JGR, https://doi.org/10.1029/2021jb023166
**Corrections to earlier entries:** none.
**Thread update:** status → active · next step → H21.2a (ArchKalmag14k ensemble rates) or H21.2b (resolution test); remaining E091 items (H21.1 single-slope refit, Suttie/Poletti bodies, PADM2M reversal precursors) unchanged.
**Checklist:** [x] categories [x] sources [x] reproducible [x] unknowns stated [x] disconfirmation searched (Korte & Constable statement, which leans the other way, read directly) [x] next step set

**Self-evaluation (2026-11-24 ~8:15 AM PST):**
1. "At face value the modern decay is at or beyond the Holocene extremes in CALS10k.2/HFM; ~2% of centuries in ARCH10k.1": (b). Computed directly from the coefficient files with validated readers. The 'face value' qualifier is essential and is kept in the headline.
2. "Smoothing at sd 50–100 yr would move the modern rate into the 1–5% tail": (b) for the arithmetic, with an edge caveat stated. The choice of 50–100 yr as 'plausible' resolution is an unchecked assumption, so the policy-relevant conclusion depends on it. That is why the entry says the question is undetermined rather than answering it.
3. "Undetermined without the effective resolution": (b). Possibly (c) slightly: Korte & Constable explicitly state CALS7K.2 underestimates the modern rate, which is direct evidence that the damping is real. But its size is still unknown, so I don't strengthen it.
4. "HFM's spread reflects weaker historical ties": (e). Not checked against its paper, and labelled low.
- Patterns: no fast-and-strong conclusion. The early %/yr vs %/century unit slip was caught before recording (numbers retrieved/computed but not sanity-checked is the relevant failure mode; caught here). Non-detection: "0 centuries as fast" in a smoothed model is not taken as absence of fast past declines. Framing: not chosen to impress; the result is a qualified null.
- Adjustment: when comparing a modern rate with a model-derived paleo distribution, put both through the same filter before calling anything unusual.
