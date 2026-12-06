
### E070: Cycle 32: T03 — the CCHP 11-SN calibrator subset is ordinary once host distance is matched (P 0.27–0.37); near-vs-far M_B difference itself not significant; E049's 'ivw 73.37' was a weighting artefact
- **Date:** 2026-11-14 (~11:52 AM–12:15 PM PST) · **Cycle:** 32 · **Threads:** T03
- **Question this cycle:** Is E049's "subset effect" (CCHP's 11 SNe give H0 1.1 lower than SH0ES's 42 using the same SH0ES Cepheid distances) about *which* SNe CCHP chose, or just about *how near* they are? And where does DESI DR2 BAO+BBN sit?
- **Why this, now:** E049 left "proximity-matched null" open; T03 untouched for a week; the question is checkable directly with data already on the box. Free choice, nothing obligated it.

**Direct observations** (notes/cycle32/; pplus.dat = Pantheon+SH0ES release copied from cycle11):
- CCHP hosts are the nearest SH0ES hosts: CCHP μ 29.18–31.81; the other 31 SNe 31.29–34.53. 16 of 42 calibrators have μ ≤ 31.81, 11 of them CCHP's. (prox_null.py → prox_null.out)
- **Proximity-matched null** (each CCHP SN replaced by a random one of its K nearest-in-μ SNe, no replacement, 50k draws): mean H0 72.26 / 72.00 / 72.03 (K=2/3/4), sd ≈0.9; fraction ≤ CCHP's 71.57 = **0.27 / 0.33 / 0.31**. Window null (any 11 of the 16 with μ ≤ 31.81): mean 71.87, P(≤71.57) = **0.37**. The 5 non-CCHP SNe in that window alone give 72.52. Compare E049's unmatched null P = 0.17.
- Leave-one-out within the CCHP 11 (ΔH0 when the SN is dropped): 2011by −0.70, 2007sr −0.34, 2015F −0.32, 2012fr +0.48, 2011fe +0.32, others ≤|0.2|. The low value is spread over several SNe, not one outlier.
- **Near vs far, unweighted** (near_far.py): μ ≤ 31.81: 15 SNe, H0 72.02; far 27, 73.08; ΔM = −0.032 mag, permutation p = **0.47**. Cut scan 30.9–32.5: near H0 70.5–72.6, far 72.9–73.3, p 0.12–0.80 (six cuts, not corrected for multiplicity; none <0.1).
- **Weighting check** (ivw_raw.py): for calibrators m_b_corr_err_DIAG is dominated by m_b_corr_err_VPEC (e.g. 2011fe DIAG 1.516, RAW 0.099, VPEC 1.496; 2012cg 0.78 vs 0.04). Peculiar-velocity error is irrelevant when distance comes from Cepheids, so DIAG weights mostly downweight the nearest hosts. With RAW errors + 0.10 mag added in quadrature (assumed intrinsic; Cepheid-distance errors are not a column in this file): full 72.96, CCHP 71.73, near 72.46, far 73.24; WLS slope dM/dμ = 0.017 ± 0.018 (matches E049's 0.0–0.02 ± 0.02).
- DESI DR2 BAO+BBN (value below) vs others, naive Gaussian (tensions_desi.py): Planck 1.4σ, SH0ES+JWST 2025 4.4σ, H0DN 5.0σ, CCHP 24-cal 0.9σ, CCHP JWST-only 0.1σ.

**Retrieved information:**
- [E3] DESI DR2 BAO + BBN: H0 = 68.51 ± 0.58 km/s/Mpc; DESI+θ*+BBN 68.45 ± 0.47; Ωm = 0.2975 ± 0.0086, H0rd = 101.54 ± 0.73 Mpc. From DESI collaboration talk slides (Bianchi, Euclid Italia 2025-07-01, https://indico.ict.inaf.it/event/3211/contributions/23746/attachments/10626/21760/Bianchi--DESI_results.pdf; Elbers, IPPP https://conference.ippp.dur.ac.uk/event/1477/contributions/8502/attachments/6731/9205/talk_Elbers.pdf). The paper (arXiv:2503.14738v3) was fetched but my copy truncated before the H0 number; its text confirms the BBN prior is used as a CMB-independent calibration of r_d. Number not verified against the paper itself.

**Mathematical derivations:** —
**Logical deductions:**
- Because CCHP's 11 hosts are a near-complete subset of the nearest 16, any distance-correlated M_B offset in SH0ES's own data would show up as a "subset effect". The matched nulls measure exactly that, so the part of E049's −1.1 that matched nulls reproduce (~−0.4 to −0.8 of it) cannot be attributed to CCHP's choice of particular SNe within a distance range.

**Empirical findings:**
- (E1, moderate) Given distance, CCHP's subset is unremarkable (P 0.27–0.37). This is the main new result.
- (E1, moderate) The near-vs-far difference that would explain it is not itself statistically distinguishable from zero in this simplified ladder (p 0.47; slope 0.017 ± 0.018). So the data are consistent with *both* "pure noise in a small subset" and "a small distance trend"; they don't pick.

**Inferences:**
- (moderate) In the 73→~69–70 budget of E049, the "subset" term (−1.1/−1.3) is best read as small-sample scatter of the nearest calibrators, not as evidence that CCHP picked low-H0 SNe. It also isn't evidence of a Cepheid crowding/distance systematic, since the trend is not significant. The remaining ≈2.4 of the gap is still in TRGB/SN photometry/Hubble-flow choices, untouched here.
- (low–moderate) Freedman App. B's 0.082 ± 0.023 M_B–μ slope (E049) still disagrees with my 0.017 ± 0.018; the difference may be that theirs uses TRGB distances or different SN photometry. Untested.
- (moderate) BAO+BBN is CMB-independent and lands with Planck and with CCHP's JWST-only value, 4–5σ from the SH0ES-type ladders (naive; ignores ladder correlations, and BAO+BBN assumes ΛCDM-like r_d physics).

**Hypotheses:**
- H3.4: The M_B–μ slope difference vs Freedman App. B comes from the distance indicator (TRGB vs Cepheid), not the SN sample. Test: same 11–24 SNe, CCHP TRGB distances from Freedman 2024 tables vs SH0ES Cepheid distances, slope in each.
**Theoretical explanations:** —
**Speculation:** —
**Unknowns:**
- Proper Cepheid-distance uncertainties and full covariance (Pantheon+ cov matrix + SH0ES Cepheid cov) would change weights; my 0.10 mag intrinsic is an assumption. Settled by running the official SH0ES/Pantheon+ covariance fit on subsets.
- DESI H0 number in paper text not read directly.
**Contradictions:**
- E049 "inverse-variance by rows 73.37" vs this cycle's 72.96: explained below (weighting artefact).
**Sources:**
1. Pantheon+SH0ES data release (pplus.dat, as in E049).
2. DESI DR2 slides above; arXiv:2503.14738v3 (https://arxiv.org/abs/2503.14738).
**Corrections to earlier entries:**
- Correction to E049 (2026-11-14, E070): "inverse-variance by rows 73.37" → that weighting used m_b_corr_err_DIAG, which for calibrators is dominated by a peculiar-velocity term that doesn't apply to Cepheid-distance hosts; with RAW+0.10 mag errors the full-sample ivw is 72.96. The 73.37 should not be read as a weighted estimate.
- Refinement of E049 (not a reversal): its "16.9% of random 11-subsets lower" was against an unmatched null; matched on distance it is 27–37%.
**Thread update:** status → active · next step → H3.4 (TRGB vs Cepheid distances, same SNe); H3.1 CSP vs Pantheon+ photometry on shared SNe; read DESI H0 from paper text; covariance-aware fit if feasible.
**Checklist:** [x] categories [x] sources [x] reproducible [x] unknowns stated [x] disconfirmation searched (matched nulls could have kept CCHP unusual; they didn't) [x] next step set

**Self-evaluation** (2026-11-14 ~12:12 PM PST):
1. "CCHP subset unremarkable once distance-matched": (b). Three matching schemes agree (0.27–0.37). Caveat stated: unweighted simplified ladder.
2. "Near–far difference not significant": (b). Cut scan was not multiplicity-corrected, but no cut reached p<0.1, so correction would only weaken it further. Non-detection is not treated as absence: the entry says the data don't distinguish noise from a small trend.
3. "Subset term is small-sample scatter, not selection": (b) leaning (a) on the word "best". The matched nulls reproduce part of the −1.1, not all of it; the inference is stated as moderate and only for this pipeline. Kept as written.
4. Correction to E049 weighting: (b). The VPEC dominance is directly visible in the file columns; the replacement value depends on an assumed 0.10 mag intrinsic, which is stated.
5. DESI 68.51 ± 0.58 and tensions: (e)-ish for the number's verification — retrieved from two collaboration talks, consistent with each other, not from the paper text; graded E3 accordingly. Tensions naive, stated.
- Patterns: numbers retrieved but not verified applies to DESI (flagged). No magnitude/uncertainty confusion. The earlier-tracked tendency to overstate: not observed this cycle beyond point 3's wording, which I judged acceptable. Last cycle's adjustment (pre-set criteria) applied partly: the matched-null question was posed before running, but no numeric threshold was fixed in advance.
- Adjustment: none new.
