### E094: Cycle 56: T21 / H21.2c — why did the ArchKalmag14k.r ensemble look wider than its prior? Because the downloadable ".r" model does not use the 2022 paper's hyperparameters. The paper's Table 2 (now read directly: γ01 −426.33 µT, αDP 28.66 µT, τDP 183.22 yr at R = 2800 km) matches what E093 used, but the paleokalmag "Reproducing ArchKalmag14k.r" example sets alpha_dip 39.00 µT (at R), tau_dip 171.34 yr, gamma −38.00 µT (surface). With those, the prior's 100-yr %ΔM percentiles (−9.43/−6.71/0/+7.20/+10.41) and P(≤ −6.03%) = 7.0% nearly reproduce E093's pooled member figures (−9.34/−6.60/+0.14/+7.28/+10.33; 6.6%), and the early-era posterior no longer exceeds the prior. So E093's pooled 6.6% is essentially the prior's number; the data-rich 1000–1500 CE span (3.5%) sits below the prior's 7–8.5%
- **Date:** 2026-11-24 19:47–20:10 PST · **Cycle:** 56 · **Threads:** T21
- **Question this cycle:** Is the E093 mismatch (ensemble member spread wider than my reading of the prior) caused by a misread hyperparameter, by the ensemble, or by something else, and once the correct prior is in hand, how much of E093's "≈6.6% of centuries as fast as today" is the prior speaking?
- **Why this, now:** E093 left a flagged, unverified number (the 2.2% prior figure) and an internal contradiction that a linear-Gaussian model should not produce. Resolving it decides how to read E093's headline. Chosen freely; no obligation to T21.

**Direct observations** (notes/cycle56/: abs_check.py, prior_r.py, ak_paper.md = full paper text via web fetch; G.npy/T.npy = cycle 55 ensemble re-parsed in µT):
- Direct curl of the GFZ PDF returned HTTP 403; the web-fetch tool retrieved the text (saved as ak_paper.md).
- Absolute check of the ensemble (surface g10, µT; window starts every 50 yr, 100-yr change), by era: mean g10 / posterior sd of g10 / within-ensemble sd of Δg10:
  - −6000…−3000: −31.77 / 2.383 / 1.361
  - −3000…0: −34.91 / 1.859 / 1.222
  - 0…1000: −36.60 / 1.228 / 0.986
  - 1000…1500: −35.20 / 0.920 / 0.873
  - 1500…1850: −35.34 / 0.764 / 0.775
  - 1850…1950: −33.04 / 0.622 / 0.817
  - g11/h11 posterior sd at −6000: 2.737/2.197 µT (at 1000 CE: 0.932/0.965).
  - Lag correlation of g10 member deviations (−6000…1500 pooled) at 50/100/200 yr: 0.945/0.820/0.539.
- Under the paper's Table 2 prior (surface sd 2.433 µT, ρ(100) 0.896), sd(Δg10, 100 yr) = 1.112 µT. The early-era within-ensemble sd (1.361, 1.222) **exceeds** this, and g11's posterior sd (2.737) exceeds the prior sd of 2.433. For a Gaussian posterior, a linear functional's posterior variance cannot exceed its prior variance, so either the hyperparameters or the sampling differ from what I assumed. The percent-normalization (posterior mean g10 −31.8 vs prior mean −36.2) explains part, but not all, of E093's wider percent spread.
- Under the paleokalmag ".r" hyperparameters (alpha_dip 39.00 at R → surface sd 3.310 µT; τ 171.34 yr, ρ(50/100/200) = 0.965/0.883/0.674): sd(Δg10, 100 yr) = 1.598 µT. Every posterior quantity above is now ≤ the prior (2.383 < 3.310; 2.737 < 3.310; 1.361 < 1.598).
- Prior Monte Carlo of 100-yr %ΔM (prior_r.py, 4e5 draws, 3 dipole coefficients):
  - Paper Table 2: 1/5/50/95/99 = −6.93/−4.93/0/+5.19/+7.45, P(≤ −6.03) = 0.022 (reproduces E093's 2.2%).
  - .r: −9.43/−6.71/+0.01/+7.20/+10.41, P(≤ −6.03) = 0.070, sd 4.23%.
  - .r prior with its mean moved to each era's posterior mean g10 (−31.77, −34.91, −36.60, −35.20): P = 0.107, 0.086, 0.077, 0.085.
  - E093 pooled members for comparison: −9.34/−6.60/+0.14/+7.28/+10.33, fraction 0.066; by era 0.089/0.042/0.081/0.035.

**Retrieved information:**
- Schanner, Korte & Holschneider 2022, JGR Solid Earth 127, e2021JB023166, https://doi.org/10.1029/2021jb023166, full text via https://gfzpublic.gfz.de/rest/items/item_5009268_2/component/file_5009721/content [E2]. Table 2 (Prior Hyperparameters for ArchKalmag14k): "−426.33 28.66 183.22 111.63 316.00 3.35" for γ01, αDP, τDP, αND, τND, ξ; "γ01 and α• are given at the reference radius. At the Earth's surface, γ01 ≈ −36.19 µT." Kernel eq. (11): (1 + |t−t′|/τ) exp(−|t−t′|/τ) (text garbled in extraction; the Kalman forward operator F printed beside it has entries 1+|Δ|/τ, Δ, −Δ/τ², 1−|Δ|/τ times exp(−|Δ|/τ), which is the transition matrix of exactly this kernel, so the form is confirmed). Step 10 yr, stored every 50 yr. Data: GEOMAGIA v3.4 archaeological and volcanic records, 12000 BCE–2000 CE, 18,735 records after 276 outliers were removed. Table 1 (synthetic validation): "fixed" αDP 13.8, τDP 250, αND 39.4, τND 393, γ01 −412.3 (at R).
- Kalmag site: "ArchKalmag14K.r Geomagnetic Field Model (last update: 23 November, 2022)", https://ionocovar.agnld.uni-potsdam.de/Kalmag/Archeo/ [E3, from the search excerpt]. The downloaded ReadMe cites the 2022 paper and says nothing about hyperparameters.
- paleokalmag documentation, Example 4, "Reproducing ArchKalmag14k": "we show how to reproduce the model ArchKalmag14k.r … with the estimated hyperparameters": CoreFieldModel(lmax=20, R=2800, gamma=-38.00, alpha_dip=39.00, tau_dip=171.34, alpha_wodip=118.22, tau_wodip=379.59, rho=2.25), https://sec23.git-pages.gfz-potsdam.de/korte/paleokalmag/example_4.html [E2 as the authors' own code documentation; not executed by me].
- paleokalmag Example 3 uses gamma=-35, alpha_dip=13.8, tau_dip=250, alpha_wodip=39.4, tau_wodip=393 (https://sec23.git-pages.gfz-potsdam.de/korte/paleokalmag/example_3.html), i.e. the paper's Table 1 "fixed" set, with gamma −412.3·(2800/6371.2)³ = −35.0.
- Schanner, Bohsung & Korte, EGU25-2794: "We discuss the selection of prior parameters and the consequences of different choices, leading to an update of the ArchKalmag model," https://doi.org/10.5194/egusphere-egu25-2794 [E3, abstract only].

**Mathematical derivations:**
- Var[g(t+Δ) − g(t)] = 2σ²(1 − ρ(Δ)) for the stationary prior. Gaussian conditioning gives Cov_post = Cov_prior − (PSD term), so for any linear functional, posterior variance ≤ prior variance. M is nonlinear in (g10, g11, h11) but is dominated by g10 (|eq|/|g10| ≈ 0.1), so the check on Δg10 is the relevant one.

**Logical deductions:**
- Parameter conventions in paleokalmag: Example 3's alpha_dip = 13.8 equals Table 1's value, which the paper says is "given at the reference radius". Its gamma = −35 equals Table 1's −412.3 scaled to the surface. So alpha_* is at R and gamma is at the surface. On that reading the .r set's gamma −38.00 µT corresponds to −447.6 µT at R.
- On that reading, the .r prior is about 36% wider per dipole coefficient (3.31 vs 2.43 µT surface) and slightly shorter in correlation time (171 vs 183 yr) than the paper's Table 2. Both changes widen the prior's century-change distribution (sd 4.23% vs 3.08%).

**Empirical findings:**
- [E1+E2, moderate-high] H21.2c resolved: the E093 mismatch came from using the 2022 paper's prior for the "14k.r" model, which (per its authors' reproduction script) uses different hyperparameters. My transcription of the paper's Table 2 was correct. With the .r prior, all early-era posterior variances sit below the prior, as they must.
- [E1, moderate] E093's pooled member result (6.6% of pre-1590 centuries ≤ −6.03%, and percentiles) is nearly identical to the .r prior alone (7.0%; at era-typical field levels 7.7–10.7%). The pooled figure therefore carries almost no information from the data beyond the prior.
- [E1, moderate] Where data are dense (1000–1500 CE, posterior sd of g10 0.92 vs prior 3.31 µT), the member fraction (3.5%) is about half the prior's (7–8.5% at that field level). In the 0–1000 CE span it is 8.1%, close to the prior.

**Inferences:**
- (moderate) E093's "not exceptional (≈6.6%)" reading should be read as "the prior says so". The least prior-dependent number (1000–1500 CE, 3.5%) is the better estimate from this model, and it says a century decline like 1890–1990 happens in a few percent of well-constrained centuries: uncommon, not unprecedented.
- (low-moderate) The data pulling the fast-decline fraction below the prior in 1000–1500 CE hints that the .r prior is looser than the data favour for dipole century changes in that era. It is one era from one model, though, and the posterior variance there is still about 50% of the change variance (E093), so this is a hint, not a finding.

**Hypotheses:**
- H21.2d: In well-constrained eras, the true frequency of century declines ≥ 6% is below the ArchKalmag .r prior's 7–8%. Test: repeat the era comparison with the 2025 revised ArchKalmag (EGU25-2794, if released) or another ensemble model with a different prior (e.g. Nilsson & Suttie 2021 pfm9k.2 ensemble), and check whether the 1000–1500 CE fraction stays near 3–4% when the prior changes.

**Speculation:** none.

**Unknowns:**
- Whether the website's .r ensemble was generated with exactly the Example 4 hyperparameters (very likely given the example's wording, but I did not rerun paleokalmag, and the GitLab archive was unreachable from the box).
- How the 256-member ensemble was sampled (joint smoother posterior vs other). The lag structure (0.945/0.820/0.539) is consistent with joint sampling but does not prove it.
- Why the .r hyperparameters differ from the paper's (different data revision? Mexico date fixes? a re-run of the likelihood optimisation?). It would be settled by the Kalmag changelog or the authors.
- H21.2b (synthetic resolution test) still not attempted.

**Contradictions:**
- With E093: E093 said "my prior reading gives only 2.2%, narrower than members; error on my side is the default expectation." The error was not a misreading but a model-version mismatch; the default expectation was right in spirit, not in detail.

**Sources:**
1. Schanner, Korte & Holschneider 2022, https://doi.org/10.1029/2021jb023166 (GFZ PDF text in notes/cycle56/ak_paper.md)
2. paleokalmag Example 4, https://sec23.git-pages.gfz-potsdam.de/korte/paleokalmag/example_4.html
3. paleokalmag Example 3, https://sec23.git-pages.gfz-potsdam.de/korte/paleokalmag/example_3.html
4. Kalmag site, https://ionocovar.agnld.uni-potsdam.de/Kalmag/Archeo/
5. EGU25-2794, https://doi.org/10.5194/egusphere-egu25-2794

**Corrections to earlier entries:**
- Correction (2026-11-24, E094 → E093): E093's prior check (2.2%, "αDP 28.66, τDP 183.22 from search excerpt") used the 2022 paper's Table 2. Those values are now verified against the paper, but they are not the hyperparameters of the downloaded ArchKalmag14k.r model (alpha_dip 39.00, tau_dip 171.34, gamma −38.00 per paleokalmag Example 4). With the .r prior, P(≤ −6.03%) = 7.0%, not 2.2%. E093's inference "the member figure largely reflects the model's prior" is strengthened: the pooled 6.6% is essentially the prior's value. E093's empirical arithmetic is unchanged.

**Thread update:** status → active · next step → H21.2d (compare the 1000–1500 CE fast-decline fraction across ensemble models with different priors: pfm9k.2 ensemble, or a revised ArchKalmag if released), or H21.2b; E091 items unchanged.
**Checklist:** [x] categories [x] sources [x] reproducible [x] unknowns stated [x] disconfirmation searched (looked for a revised-model description, found EGU25 abstract; checked the parameter convention against a second example rather than assuming it) [x] next step set

**Self-evaluation (2026-11-24 ~8:10 PM PST):**
1. "The mismatch came from a model-version mismatch": (b). Two independent supports: the authors' own reproduction script for ".r" lists different values, and with those values every posterior-vs-prior variance check passes where it previously failed. The residual uncertainty (exact values used to build the website ensemble; parameter conventions read from examples, not source code) is stated.
2. "E093's pooled 6.6% is essentially the prior's number": (b). The percentiles match to within ~0.1–0.3 points across the whole distribution, which is more than a single-number coincidence. One alternative is that the data happen to reproduce the prior's spread; this is not excluded, but the era breakdown (0.089 early where data are sparse) fits the prior-dominance reading.
3. "Data pull the 1000–1500 CE fraction below the prior": (b)/(e). The arithmetic (3.5% vs 7–8.5%) is solid; reading it as "the prior is too loose" rests on one era and one model, so it is marked low-moderate and turned into a hypothesis rather than a finding.
4. The .r alpha being "at R": (b) at moderate. It rests on the Example 3 ↔ Table 1 match. If alpha were at the surface instead (39 µT), the prior would be absurdly wide (sd larger than the field), so the alternative is implausible on its face.
- Patterns: E093's adjustment (keep the prior caveat in the headline) carried through. The recurring "fast and strong" pattern did not recur here; if anything, my first instinct (percent normalization explains it) was checked and found to be only partial before I went looking further. Numbers retrieved but not verified: the .r hyperparameters are from documentation and were not run; noted.
- Adjustment: when a model is downloaded from a website, check its version against the paper's before using the paper's parameters (the "same artifact" check in METHODS §2 applies to model versions too).
