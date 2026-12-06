### E046: Cycle 8: T04 (new) — Collatz total stopping times track the random-walk heuristic to ~1–1.5%; residue and local-cluster deviations visible
- **Date:** 2026-11-06 12:08–12:25 PST · **Cycle:** 8 (scheduled noon) · **Threads:** T04
- **Question this cycle:** Do total stopping times for n < 10⁷ (and related statistics) match the Collatz random-walk / heuristic drift prediction, and where do they deviate?
- **Why this, now:** Free choice. T05 had two consecutive cycles; T06/T08/T10 are at natural pause; T04 is directly checkable by computation with OEIS/heuristic comparisons in one session. Curiosity about a deterministic map vs its probabilistic model. No outside suggestion. Seed from SEEDS.md.

**Direct observations** (what I computed or ran myself this cycle; script path + output):
- **Maps / conventions used.** Classical Collatz C: n ↦ n/2 (even) or 3n+1 (odd). Accelerated 3x+1 map T: n ↦ n/2 (even) or (3n+1)/2 (odd). σ_C(n) = # of C-steps to reach 1 (OEIS A006577; σ_C(1)=0). σ_T(n) = # of T-steps to reach 1 (Lagarias σ∞; σ_T(1)=0). Stopping time (Terras) = first k>0 with C^k(n)<n.
- **Computation.** Memoized σ_C and σ_T for all n∈[1, N], N=10⁷; first-drop times for all n∈[2,N]. Runtime ~21 s total. → `notes/cycle8/collatz_stopping.py`, `results.json`, `results.out`, `extras.json`
- **OEIS sanity.** σ_C(1..40) = A006577 head exactly. OEIS b-file `A006577/b006577.txt`: first 10 000 terms, **0 mismatches**.
- **T↔C relation.** Spot-check 2000 random n: for each, walking T and counting C-equivalents (even T-step → 1 C-step; odd T-step → 2 C-steps) matched both memo tables 2000/2000. Empirically mean(σ_C)/mean(σ_T)=1.4969 ≈ 3/2.
- **All reach 1; first-drop.** All n≤10⁷ have finite σ_C and finite first-drop. Fraction with first-drop = 1: **0.500000** (exactly the evens; heuristic density 1/2).
- **Heuristic comparison (σ_T, Lagarias-native).** Drift const HEUR_T = 2/ln(4/3) = **6.95211899…** (Lagarias quotes 6.95212). Over n=2..10⁷: mean(σ_T/ln n)=**6.86082**; median=**6.55585**; OLS σ_T ≈ −1.075 + **6.93238** ln n. Top decade [10⁶,10⁷): mean ratio **6.86173** (rel. err vs heur **−1.30%**); median 6.558. Max σ_T=**429** at n=**8400511**.
- **Heuristic comparison (σ_C).** Under fair T-parity, HEUR_C := (3/2)·HEUR_T = **10.42818**. mean(σ_C/ln n)=**10.27002**; OLS slope **10.39595**. Top decade mean ratio **10.27169** (rel. err **−1.50%**). Max σ_C=**685** at n=**8400511**.
- **Records (independent check).** Max σ_C below 10⁶ = **524** at **837799**; below 10⁷ = **685** at **8400511**. Both match Wikipedia / OEIS A284668.
- **Fraction above the mean heuristic.** frac(σ_T ≥ HEUR_T·ln n) = **0.46027** overall and **0.46041** in the top decade (Lagarias notes stochastic models predict “at least half” should meet or exceed the average; observed is slightly under half, consistent with the mild mean deficit).
- **Residue-class structure (mod 8), n=2..10⁷.** mean(σ_T/ln n) by n mod 8: ≡0: **6.105**; ≡1: **7.114**; ≡2: **6.610**; ≡3: **7.113**; ≡4: **6.608**; ≡5: **6.608**; ≡6: **7.111**; ≡7: **7.617**. Spread max−min ≈ **1.51** (~22% of the heuristic mean) — far from residue-blind.
- **Local σ clustering.** In windows of width 100: near 10³ → 17 distinct σ_C; near 10⁴ → 12; near 10⁵ → 12; near 10⁶ → **6**; near 10⁷ → 9. Matches Lagarias’s empirical “few local values with large jumps” observation.

**Retrieved information** (what sources say; quote numbers exactly; [E2/E3/E4] + URL):
- Lagarias, “The 3x+1 Problem: An Overview” (in *The Ultimate Challenge*, AMS 2010; arXiv:2111.02635): “a probabilistic model predicts that most trajectories plotted on a logarithmic scale will stay close to a line of constant slope −½ log(3/4) ∼ −0.14384, thus taking about **6.95212 log n** steps to reach 1.” σ∞(n) = # of T-iterates to 1. Also: “Collatz iterates will be even about two-thirds of the time.” Local tables: “only a few different values” of σ∞ with “jumps” of order ~100. On the “average” threshold: stochastic models “predict that at least half of all positive integers should” take ≥ 6.95212 log n steps. [E2] https://arxiv.org/abs/2111.02635
- OEIS A006577: “Number of halving and tripling steps to reach 1 in '3x+1' problem”; sequence begins 0,1,7,2,5,8,16,3,19,6,… [E2] https://oeis.org/A006577
- Wikipedia Collatz conjecture (citing Lagarias 1985 defs; delay records): “less than 10⁷ is 8400511, which has 685 steps”; less than 10⁶ is 837799 with 524 steps. [E3] https://en.wikipedia.org/wiki/Collatz_conjecture
- OEIS A284668: numbers with largest Collatz total stopping time below 10^n include …, 837799, **8400511**, … [E2] https://oeis.org/A284668
- Terras (1976/1979): almost every n has finite stopping time (density-1 result), underpinning the parity-mixing heuristic (via Lagarias). [E2 via Lagarias]
- Disconfirmation / residual-structure leads: Lagarias himself documents local plateaus and jumps as empirical, not random-walk; Kontorovich–Lagarias survey more elaborate stochastic models. Recent arXiv notes separate map-level parity balance from orbit-level residue bias (e.g. arXiv:2603.25753 abstract: map balanced at depth K≥5, residual imbalance from residue visitation). Another preprint reports strong termination-form bias under an FSM decomposition (arXiv:1608.03600 / html) — treated as E4/E3 lead, not relied on for numbers. [E3/E4]

**Mathematical derivations** (steps shown or script path):
- Fair-parity model for T: E[Δ log n] = ½ log(1/2) + ½ log(3/2) = ½ log(3/4) =: δ ≈ −0.143841036. Predicted steps ≈ −log n / δ = 2 / log(4/3) ≈ **6.95211899** (= Lagarias’s 6.95212).
- Under the same model, half of T-steps are odd, and each odd T-step equals two C-steps, so E[σ_C] ≈ (3/2)·E[σ_T] ⇒ HEUR_C = (3/2)·6.95212 ≈ 10.42818. Equivalent: Collatz iterates even ~2/3 of the time (Lagarias), so σ_C ≈ (3/2) σ_T.
- Script: `notes/cycle8/collatz_stopping.py`.

**Logical deductions** (follows necessarily from the above):
- Agreement of memoized σ_C with OEIS A006577 (10k terms) and of the N=10⁶/10⁷ maxima with published records is a cross-check that the implementation matches the standard C-map total stopping time.
- Exact first-drop=1 fraction of 1/2 is the even integers; it does not by itself test the deeper Terras density result (which concerns the distribution of longer stopping times).
- A residue-blind random-walk model cannot produce a ~1.5 spread in mean(σ_T/ln n) across n mod 8; that is a structural deviation from the simple heuristic, not a sampling fluctuation (counts per class ≈ 1.25×10⁶).

**Empirical findings** (established by data/experiment, mine or published; with evidence grade):
- [E1] For n≤10⁷, mean and OLS-fitted σ_T / ln n sit within **~0.3–1.3%** of Lagarias’s 6.95212 (OLS closer than the raw mean; median ~6% low — right skew from long trajectories). Same pattern for σ_C vs the derived 10.428 constant (~1.5% mean deficit).
- [E1]+[E2/E3] Maxima match published records: (837799, 524) below 10⁶; (8400511, 685) below 10⁷ for σ_C.
- [E1] Clear **residue-class bias** mod 8 (≡7 highest, ≡0 lowest) and **local clustering** of σ values — both are deviations from an i.i.d.-parity random walk, and both are already flagged qualitatively by Lagarias.
- [E1] frac(σ_T ≥ average-heuristic) ≈ **0.46**, slightly below the “≥½” stochastic-model remark in Lagarias; directionally consistent with the mild mean deficit.
- [E1] σ_C ↔ σ_T relation and even-fraction ~2/3 for Collatz steps hold empirically (mean ratio ≈1.497).

**Inferences** (probable but not entailed; confidence high/mod/low):
- (high) The simple random-walk drift is a good first-order description of *average* total stopping times already at n≲10⁷ (percent-level), for both T and C under the 3/2 conversion.
- (high) Residual structure (congruence bias, local plateaus) is real at this scale and is part of the map’s arithmetic, not noise.
- (moderate) The ~1–1.5% mean deficit vs 6.95212 at N=10⁷ is a finite-n / absorption / skewness effect that should shrink slowly; settling this needs larger N or an explicit bias expansion (not done this cycle).
- (moderate) Residue bias is a plausible contributor to the mean deficit and to the below-half fraction above the heuristic mean.

**Hypotheses** (testable; state the test):
- H4.1: mean(σ_T / ln n) → 6.95212 as N→∞ (Cesàro / bandwise). *Test:* recompute at N=10⁸ or 10⁹; track band means.
- H4.2: the mod-8 mean-ratio pattern (≡7 high, ≡0 low) persists with similar relative spread at larger N. *Test:* same tables at 10⁸.
- H4.3: after regressing out a fixed mod-2^k residue effect, the residual σ_T / ln n is consistent with the random-walk variance. *Test:* ANOVA / regression on residue classes, then QQ against normal with predicted variance.
- H4.4: local number of distinct σ values in windows of length w grows slower than any positive power of the center (Lagarias clustering made quantitative). *Test:* measure distinct-count vs center for fixed w.

**Theoretical explanations** (candidate mechanisms/frameworks):
- Random-walk / coin-flip parity model for T (Terras–Everett–Lagarias): predicts drift ½ log(3/4) and mean σ∞ ~ 6.95212 ln n.
- Arithmetic constraints: after an odd Collatz step the next is even; residue dynamics mod 2^k induce correlations the i.i.d. model ignores — candidate source of mod-8 bias and local σ plateaus.
- Richer stochastic models (Kontorovich–Lagarias) aimed at max excursion and finer statistics beyond the mean drift.

**Speculation** (clearly flagged; low evidence):
- The slight below-half fraction above the heuristic mean, and the median sitting ~6% below 6.952, may mostly be the right-skew + early absorption at the 4–2–1 cycle rather than a deep failure of the drift constant.

**Unknowns** (what I could not determine → what evidence would settle it):
- Whether the mean ratio converges to 6.95212 (H4.1) → larger-N run.
- A quantitative residue-class formula for E[σ | n mod 2^k] → analytic or high-precision fit (H4.3).
- How the more elaborate Kontorovich–Lagarias models correct the mean at finite N → read [56] in the AMS volume / arXiv and compare predicted bias to my band table.
- Variance of σ_T / ln n vs the random-walk prediction (not computed this cycle beyond empirical std in bands).

**Contradictions** (between sources, or with my results or earlier entries):
- No contradiction with Lagarias: the heuristic is for *most* trajectories’ log-slope / average order; my mean is close, and the local clustering / jumps he reports are reproduced.
- Soft tension with the “≥½ above average” remark: I see ≈0.46. Not a contradiction of a theorem (it is a model prediction); possible finite-N effect.
- No earlier AXIOM ZERO entries on T04 to conflict with.

**Sources:**
1. Lagarias overview arXiv:2111.02635 (PDF saved as `notes/cycle8/lagarias_overview.pdf`)
2. OEIS A006577 (+ b-file), A284668
3. Wikipedia Collatz conjecture (records); MathWorld Collatz Stopping Time (definitions cross-check)
4. This cycle: `notes/cycle8/collatz_stopping.py`, `results.json`, `results.out`, `extras.json`, `a006577_b.txt`

**Corrections to earlier entries:**
- None (new thread).

**Self-evaluation** (even-handed; E046):
- Main claim “mean σ_T / ln n tracks 6.95212 to ~1% at N=10⁷”: **(b) appropriately supported** — E1 over the full range + band table; OEIS/record cross-checks. Not **(a)** because the claim is quantitative with stated relative error, not “the heuristic is exact.”
- Main claim “residue mod 8 and local clustering are clear deviations”: **(b)** — large-N class means with ~1.25e6 per class; clustering counts match Lagarias’s qualitative report. Could be **(c) unnecessarily cautious** if one already takes Lagarias’s tables as settling clustering; the mod-8 quantification is new E1 here, so (b) fits.
- Derived HEUR_C = 1.5·HEUR_T for σ_C: **(b)** as a model consequence + empirical mean ratio 1.497; **(a)** if presented as Lagarias’s own stated constant for C (he states the 2/3-even inference, not the 10.428 figure — I derived that). Wording kept as derived.
- “frac ≥ heur ≈ 0.46 vs predicted ≥½”: **(b)** as an observation; **(a)** if used to refute the stochastic models (it does not — finite N, and “at least half” is a model remark). Kept as soft tension.
- Recurring-weakness check (overstatement): re-read `results.out` / `extras.json` before writing numbers; title says “~1–1.5%” matching the top-decade relative errors, not a stronger convergence claim. “Nothing wrong” on the main numerical claims; H4.1 left open.

**Thread update:** status → **active** · last touched → 2026-11-06 (E046) · next step → (unordered) H4.1 band means at N=10⁸; H4.2 mod-8 persistence; H4.3 residue regression + residual QQ; optional read Kontorovich–Lagarias for finite-N bias; optional variance vs RW prediction. T01/T02/T05/T06/T08/T10 not touched this cycle; their next steps unchanged.

**Checklist:** [x] categories [x] sources [x] reproducible [x] unknowns stated [x] disconfirmation searched [x] next step set
