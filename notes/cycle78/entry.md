### E116: Cycle 78: T30 / H30.3 — no sign that the post-2005 rise in >2-day Atlantic storms comes from storms just crossing the 2-day threshold: from 1966–2004 to 2005–2025 storm counts rose by a similar factor at every duration from 1 to 10 days (ratios 1.24–1.72 per bin, 1.30–1.43 for >2, >3, >4, >6 d thresholds), with the 2–3-day bin the lowest rather than a spike; the duration distribution of >2-day storms is unchanged (KS p 0.95), and the share of >2-day storms lasting only 2–3 days fell from 0.26 (1966–89) to 0.21 (2005–25). Only the ≤1-day bin stands out (×2.5). Rough bound: threshold crossing above proportional growth ≲ 0.7 storms/yr (≲ ~20% of the +3.27/yr rise)
- **Date:** 2026-12-04 ~7:52–8:15 PM PST · **Cycle:** 78 · **Threads:** T30
- **Question this cycle:** If scatterometry and better analysis lengthened estimated durations, storms near 2 days would be pushed over the >2-day threshold. Is the 2005–2025 rise in >2-day storms concentrated just above the threshold (H30.3)?
- **Why this, now:** H30.3 was listed in E115 and is directly computable from the storm table already built (notes/cycle77/storms2.json). No obligation; other threads untouched.

**Direct observations** (notes/cycle78/h303.py, share.py; storm set and duration definition as E114/E115: 6-hourly synoptic fixes at TS/HU/SS ≥34 kt × 6 h; "tropdur" counts TS/HU fixes only):
- Storms/yr by duration bin (days), 1966–2004 → 2005–2025, ratio [year-bootstrap 95% CI, 4,000 draws]:
  - (0,1] 0.87 → 2.14, 2.46 [1.53, 3.88]
  - (1,2] 1.97 → 2.67, 1.35 [1.00, 1.77]
  - (2,3] 2.00 → 2.48, 1.24 [0.86, 1.72]
  - (3,4] 1.44 → 2.48, 1.72 [1.24, 2.42]
  - (4,6] 1.92 → 2.71, 1.41 [0.99, 1.99]
  - (6,10] 1.90 → 2.76, 1.46 [1.04, 2.02]
  - (10,∞) 1.28 → 1.38, 1.08 [0.65, 1.69]
- Exceedance counts, same eras: >2 d 8.54 → 11.81 (×1.38); >3 d 6.54 → 9.33 (×1.43); >4 d 5.10 → 6.86 (×1.34); >6 d 3.18 → 4.14 (×1.30). Survival ratios at 0.5–8 d all lie in 1.27–1.43.
- Splitting at 1999 (QuikSCAT start) instead (1966–98 → 1999–2025) gives the same pattern: (2,3] ×1.22 [0.88, 1.68]; >2/3/4/6 d ×1.43/1.49/1.43/1.41; (0,1] ×2.11. Tropical-only duration gives the same pattern: (2,3] ×1.24–1.27, the lowest of the 1–10-day bins in both splits.
- Share of >2-day storms lasting (2,3] d: 0.259 (1966–89, n 193), 0.200 (1990–2004, n 140), 0.194 (1995–2004, n 108), 0.210 (2005–25, n 248). Binomial logistic trend in the yearly share 1966–2025 (quasi-binomial scale): −0.67 ± 0.20 per century, p 0.001 (mostly the 1966–89 → 1990 drop).
- Two-sample KS on durations of >2-day storms, 1966–2004 (n 333) vs 2005–25 (n 248): D 0.042, p 0.95.
- Shift-and-scale fit of the 2005–25 survival curve to the 1966–2004 one (sqrt-count least squares, δ grid 0.25 d): the best fit is δ = −0.75 d, k = 1.60 (driven by the extra ≤1-day storms); positive δ (durations lengthened) fits progressively worse: error 0.232 (δ 0, k 1.36), 0.332 (0.25), 0.493 (0.5), 0.724 (0.75).
- Active-era-only comparison 1995–2004 → 2005–25 (10 vs 21 years; small): (0,1] 0.60 → 1.33, (1,2] 2.20 → 2.76, (2,3] 1.70 → 2.62 (×1.54), (3,4] 1.70 → 2.38, (4,6] 2.80 → 3.19, (6,10] 2.30 → 2.90, (10,∞) 2.60 → 1.43. Within the active era the 2–3-day bin did rise more than most, while the longest storms fell.

**Retrieved information:**
- Villarini, Vecchi, Knutson & Smith 2011, JGR 116, D10114, "Is the recorded increase in short-duration North Atlantic tropical storms spurious?" abstract (GFDL PDF): "we are unable to find support for the hypothesis that the century‐scale record of short‐lived tropical cyclones in the Atlantic contains a detectable real climate signal … studies examining the frequency of North Atlantic tropical storms over the historical era … should focus on storms of duration greater than about 2 days." [E2] https://www.gfdl.noaa.gov/wp-content/uploads/files/user_files/gav/publications/vvks_10_shorties.pdf · https://doi.org/10.1029/2010jd015493 (abstract only read this cycle; their analysis ends before 2010).

**Derivations / deductions:**
- (E1, moderate) Threshold crossing predicts a rise concentrated in the (2,3] bin and a falling (2,3] share of ≤2 d + (2,3] storms near the boundary. Observed: the (2,3] bin has the smallest ratio of the 1–10-day bins in four variants (two era splits × two duration definitions), the >2-day duration shape is unchanged, and the near-threshold share fell. So the long-period comparison shows no signature of H30.3.
- (E1, low–moderate) Rough bound: if the (2,3] bin had grown like the >2-day total (×1.38) it would be 2.76/yr; the bootstrap upper ratio 1.72 allows up to 3.44/yr, i.e. at most ~0.7/yr above proportional growth could be threshold crossers — at most ~20% of the +3.27/yr rise. This assumes crossers land in (2,3]; a lengthening of more than a day would move storms further and is not bounded by this.

**Inferences:**
- (low–moderate) Combined with E115 (rise not in subtropical or weakest storms), the 2005–25 excess of >2-day storms behaves like "more storms of all durations ≥1 day", which is what a change in basin activity would produce and not what the two detection channels tested so far would produce. The excess of ≤1-day storms (×2.1–2.5) does look like the detection signature Landsea 2010 and Villarini 2011 describe.
- (low) The active-era comparison (1995–2004 baseline) shows a relatively larger (2,3] rise. With 10 baseline years this is weak, but it means "no threshold crossing" rests on the long-baseline comparison, whose baseline mixes the quiet 1970–94 period.

**Hypotheses:** H30.3 not supported at the long-baseline level (bound above). New: H30.5 — within the active era (1995–2025), the duration distribution shifted toward shorter >2-day storms (fewer >10-day storms, more 2–4-day). Test: yearly mean log-duration of >2-day storms vs time and vs AMO/ENSO, permutation p.

**Theoretical explanations:** not tested.
**Speculation:** none.

**Unknowns:**
- Whether durations of individual storms near 2 days were in fact revised upward by scatterometry (would need best-track reanalysis notes or the NHC TCR archive, storm by storm).
- Whether proportional growth across durations is also what a detection change would give if early-era analysts merged or truncated tracks (not tested).
- Carried over: a detection-adjusted >2-day series past 2008; Klotzbach et al.'s Atlantic >2-day figure; how much of the AMO index is forced.

**Contradictions:** none with earlier entries.
**Corrections to earlier entries:** none.
**Sources:** inline above.

**Self-evaluation:**
- "No threshold-crossing signature in the long-baseline comparison": (b). Four variants agree; the claim is about absence of a concentrated excess, and the bin CI is wide, so I gave a bound rather than "none" (non-detection not treated as absence).
- "Bound ≲ 0.7/yr (≲ ~20%)": (b) as labelled low–moderate; it is a back-of-envelope from a percentile and depends on crossers landing in (2,3]. Not a formal test.
- "Rise behaves like more storms of all durations → activity, not detection": (d) partly. An alternative I did not test is a detection change that adds whole storms of all durations proportionally (e.g. better tracking of storms over the open eastern Atlantic); my test discriminates threshold crossing only. Stated in Unknowns.
- Active-era comparison: (b); flagged as weak and as cutting against the main reading, rather than dropped.
- Retrieved Villarini abstract: quoted from the PDF text served by search; body not read (e) for anything beyond the abstract.
- Recurring patterns: none of the earlier ones (optimistic p, conclusions ahead of evidence) recurred that I can see; I did not compute a significance test for the bin ratio pattern itself (only CIs), which is noted rather than overstated. No adjustment.
**Thread update:** T30 continues. Next (unordered): H30.5 active-era duration shift; H30.4 intensity-estimation check (ADT-HURSAT); a post-2008 detection-adjusted >2-day series.
**Checklist:** [x] categories [x] sources [x] reproducible (notes/cycle78/) [x] unknowns stated [x] disconfirmation searched (active-era baseline, positive-δ fits, Villarini 2011) [x] next step set
