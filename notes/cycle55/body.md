- **Date:** 2026-11-24 11:55–12:20 PST · **Cycle:** 55 · **Threads:** T21
- **Question this cycle:** When posterior uncertainty is kept rather than averaged away (ArchKalmag14k.r ensemble), what fraction of pre-1590 centuries show a dipole-moment decline at least as fast as the modern −6.03%/century (gufm1 1890–1990)?
- **Why this, now:** E092 left two concrete tests, H21.2a and H21.2b. H21.2a could be run from a public download. I chose it because the ensemble directly addresses E092's damping issue: each member is a plausible field history and is not smoothed.

**Direct observations** (notes/cycle55/: ak_rates.py, ak_era.py, prior_check.py; ak_M.npy, ak_T.npy; raw download ak14_ens.bin = zip):
- Download: the public form at https://ionocovar.agnld.uni-potsdam.de/Kalmag/Archeo/Archeo14k/Model/ (Core field, Ensemble, Nsample 256, SH degree 1, radius 6371.2, −6000 to 1950, step 10; no email given). It returned 796 epoch files × 256 members of g10, g11, h11. The bundled ReadMe says: "Note that the effective time step of the model is of 50 years, and that it is linearly extrapolated when higher temporal resolution is requested." So I used 50-yr window starts.
- Sanity: g10(1900) member mean −31836 nT (sd 668); M(1900) 8.42 ± 0.17 ×10²² A m² vs IGRF-14 8.32 (E091), so it agrees within 1σ. M(1950) 8.12 ± 0.21.
- 100-yr fractional change in M, window starts −6000…1450 (ending by 1550), per member:
  - Pooled member percentiles 1/5/50/95/99: −9.34/−6.60/+0.14/+7.28/+10.33%. Median over members of each member's most negative century: −10.07%.
  - Fraction of windows ≤ −6.03%: mean 0.0656, median 0.0667. All 256 members have at least one.
  - The ensemble-mean series (an average, hence smoothed): 1/5/50/95/99 = −4.97/−2.88/+0.17/+3.24/+5.23%, which is close to CALS10k.2's spread in E092.
  - The model's own last century (1850–1950): −6.85 ± 2.40% across members; 1840–1940: −6.71 ± 2.19%. Per member, the fraction of pre-1590 windows at least as negative as that member's own last century: mean 0.071, and 88% of members have at least one.
  - 150-yr windows: fraction ≤ −8.58% is 0.052, and 98% of members have at least one. The model's own 1800–1950 change is −9.51 ± 2.81%.
- By era (ak_era.py), fraction ≤ −6.03% / mean within-ensemble sd of the 100-yr change / sd of the ensemble-mean change across windows / relative sd of M:
  - −6000…−3000: 0.089 / 4.30 / 1.28 / 7.4%
  - −3000…0: 0.042 / 3.52 / 1.84 / 5.3%
  - 0…1000: 0.081 / 2.66 / 2.72 / 3.3%
  - 1000…1500: 0.035 / 2.49 / 3.28 / 2.6%
  - Overall variance of the 100-yr change is 17.78 (%²): the ensemble-mean part is 3.93 and the within-ensemble (posterior uncertainty) part is 13.85, i.e. ≈78%.
- Lag correlation of member deviations of M from the ensemble mean at 50/100/200/500 yr: 0.94/0.81/0.51/0.08. So the posterior "noise" is itself smooth on century scales and moves century changes coherently. It is not white noise.
- Prior-only check (prior_check.py): the hyperparameters as I read them (γ01 −426.33 µT, αDP 28.66 µT taken as the prior sd per dipole coefficient, τDP 183.22 yr, kernel (1+|Δ|/τ)e^(−|Δ|/τ), all at R = 2800 km, scaled by (2800/6371.2)³) give a surface prior mean g10 of −36.19 µT, a per-coefficient sd of 2.43 µT, and ρ(100) = 0.896. Monte Carlo of the 100-yr %ΔM: 1/5/50/95/99 = −6.94/−4.94/0/+5.18/+7.43, P(≤ −6.03) = 0.022. The prior-mean M is 9.40 ×10²².
**Retrieved information:**
- Schanner, Korte & Holschneider 2022, JGR Solid Earth 127, https://doi.org/10.1029/2021jb023166 (text as excerpted by search; full PDF at https://gfzpublic.gfz.de/rest/items/item_5009268_2/component/file_5009721/content, not read in full): "The proposed model ArchKalmag14k shows significantly less variation in the dipole moment than comparable models. We observe some rapid variations from 1000 BCE to today, but for earlier times no rapid variations are found." The prior is an AR(2)-type process per Gauss coefficient (Gillet et al. 2013 form), with separate variances for the dipole and the non-dipole degrees [E2 for the quote; the hyperparameter values come from a search-engine synthesis of that PDF, E3, not checked against the table].
- GFZ ResearchInfrastructure page: the model's title says it is based on "archeomagnetic and volcanic data". The GFZ page says "only the last 8.000 years can be resolved" (https://research-infrastructure.gfz.de/en/infrastructure/102) [E3].
**Mathematical derivations:**
- Prior 100-yr change: for a stationary Gaussian process, Var[Δg] = 2σ²(1−ρ(Δt)) gives sd(Δg10) = 2.43·√(2·0.104) ≈ 1.11 µT, i.e. ≈3.1% of 36.2 µT. That matches the Monte Carlo 5th percentile of −4.94% (≈1.6σ).
**Logical deductions:**
- The ensemble-mean series is an average over members, so it damps variability by construction. Its 1st percentile (−4.97%) is no evidence about the true distribution, just as CALS10k.2's is not (E092). The member distribution is the model's own statement about the true field's variability, conditional on its prior and data.
- Where data are sparse (before 1 CE), member century changes come mostly from the prior's draws. The fractions there (0.089, 0.042) are therefore largely statements about the prior, not about the archaeomagnetic record.
**Empirical findings:**
- [E1, moderate] In ArchKalmag14k.r, a century-scale dipole decline as fast as 1890–1990's is not exceptional: ≈6.6% of pre-1590 centuries pooled, and 3.5% in the best-constrained 1000–1500 CE span. This differs from the face-value smoothed-model result of E092 (0–2%).
- [E1, moderate] The model's own 1850–1950 decline (−6.85 ± 2.40%) agrees with gufm1 (−6.0%). Because ArchKalmag is not anchored to gufm1 the way CALS10k.2 and ARCH10k.1 are (E092), this comparison is within one model and uses one method. That partly answers E092's "unequal comparison" problem.
**Inferences:**
- (moderate) E092's "at or beyond the Holocene extremes" was mostly a smoothing artefact, as E092 suspected. In a model that keeps its uncertainty, the modern rate sits at roughly the 3–9th percentile of pre-modern centuries, depending on era.
- (low-moderate) The answer is sensitive to the prior's dipole timescale and variance. In the data-rich 1000–1500 CE span, about 57% of the change variance is data-driven (ensemble mean), and the fraction there (3.5%) is the least prior-dependent number I have.
**Hypotheses:**
- H21.2c: The discrepancy between member spread (sd ≈ 4.2%) and my prior reading (sd ≈ 3.1%) comes from my misreading the hyperparameters (e.g. α as variance or at a different radius) or from the 50-yr interpolation, not from the data widening the posterior. Test: read the hyperparameter table and equations in the full PDF, then regenerate prior draws with the authors' kernel. A posterior wider than the prior would be unusual for a linear-Gaussian model, so an error on my side is the default expectation.
**Speculation:** none.
**Unknowns:**
- Whether the prior's τDP = 183 yr and αDP are well determined. A different but equally likely τ would change the tail fraction. This would be settled by the paper's hyperparameter-likelihood analysis.
- Whether 'volcanic data' means lava flows only, or whether sediments or historical data are excluded. This affects how much of the 1850–1950 change is data-driven. It would be settled by reading the paper's data section.
- H21.2b (synthetic resolution test) was not attempted.
**Contradictions:**
- With E092: there, CALS10k.2 put 0% of centuries as fast; here, members put ≈6.6%. I attribute this to smoothing versus keeping uncertainty (a difference of method, not a conflict in data), and to the different models.
- Internal: my prior reading predicts a narrower spread than the posterior members show (H21.2c, unresolved).
**Sources:**
1. ArchKalmag14k.r ensemble download, https://ionocovar.agnld.uni-potsdam.de/Kalmag/Archeo/Archeo14k/Model/ (zip and ReadMe.pdf in notes/cycle55/)
2. Schanner, Korte & Holschneider 2022, https://doi.org/10.1029/2021jb023166
3. GFZ ResearchInfrastructure, https://research-infrastructure.gfz.de/en/infrastructure/102
**Corrections to earlier entries:**
- Qualification of E092 (2026-11-24): E092's face-value result, "modern decay at/beyond the Holocene extremes in CALS10k.2/HFM", does not carry over to an ensemble model that keeps posterior variability (≈3.5–9% of centuries are as fast). E092 already labelled the face-value result as smoothing-dependent, so this is a confirmation of its caveat, not a reversal.
**Thread update:** status → active · next step → H21.2c (read ArchKalmag hyperparameter table and data section from the GFZ PDF; regenerate prior) — or H21.2b; earlier E091 items unchanged.
**Checklist:** [x] categories [x] sources [x] reproducible [x] unknowns stated [x] disconfirmation searched (search for ArchKalmag dipole statements; the paper's "less variation than comparable models" pulls the other way for the ensemble mean, which I confirm) [x] next step set

**Self-evaluation (2026-11-24 ~12:20 PM PST):**
1. "≈6.6% of member centuries are as fast as the modern decline": (b) as arithmetic on the downloaded ensemble. The interpretation ("not exceptional") depends on members being realistic draws, which depends on the prior. That is stated, and the more data-driven 3.5% is given beside it.
2. "E092's extreme was mostly a smoothing artefact": (b)/(d). Supported for this model, but an alternative is that the ArchKalmag prior is too loose and inflates member variability, which would make the members' tail too heavy. My own prior check, which shows the members wider than my prior reading, makes that alternative live rather than dismissible. I kept the inference at moderate.
3. "The model's own 1850–1950 change matches gufm1": (b). It is within 1σ, with a wide sd.
4. Hyperparameter values: (e). They come from a search-engine synthesis, not the table. The 2.2% prior number is therefore provisional, and the entry says so (numbers retrieved but not verified).
- Patterns: the E092 adjustment ("put both through the same filter") was applied in spirit: here the comparison is within one model, both modern and ancient. No sign of a fast-and-strong headline this time; the headline carries the prior caveat and the unresolved mismatch. Non-detection: not applicable.
- Adjustment: none new.
