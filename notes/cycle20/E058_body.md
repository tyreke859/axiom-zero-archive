
### E058: Cycle 20: T10 / H10.2 + H10.1 — full Hardy–Littlewood gap-count prediction holds at Poisson-size noise far beyond 10⁹: my own windowed sieves at 10¹² and 10¹⁵ (sd of residual/√obs 0.96, 0.95) and Oliveira e Silva's published counts to 4·10¹⁸ (sd 0.94; relative error ≤ ~3·10⁻⁸ for g ≤ 60); no per-gap residual correlation across ranges survives multiple-testing correction
- **Date:** 2026-11-10 ~11:47 AM–12:00 PM PST · **Cycle:** 20 · **Threads:** T10
- **Question this cycle:** Does the full Hardy–Littlewood (HL) inclusion–exclusion estimate, which matched gap counts to Poisson-size noise up to 10⁹ (E043), keep that agreement at 10¹², 10¹⁵ and 4·10¹⁸, and are its per-gap residuals systematic (correlated across ranges) or noise?
- **Why this, now:** E043 left H10.2 and H10.1 as directly computable tests; the scripts and constants were on disk, and a test that can fail was available in one cycle. Chosen freely; no obligation to T10.

**Direct observations** (scripts and outputs in `notes/cycle20/`):
- `wsieve.c` (OpenMP segmented sieve, gaps counted when the upper prime is in (X0, X1]) reproduces E043's independent sieve exactly on (10⁶, 10⁹]: 0 mismatches over 2000 gap sizes (`test_6_9.txt`); window prime count 50 769 036 = π(10⁹) − π(10⁶).
- Window prime counts agree with primecount (`primecountpy` 0.2.1, `primecount.out`): (10¹², 1.1·10¹²] 3 612 791 400 (sieve and primecount identical); (10¹⁵, 10¹⁵+10¹¹] 2 895 317 534 (identical). primecount π(4·10¹⁸) = 95 676 260 903 887 607, which equals 1 + the sum of all N(g) in Oliveira e Silva's table `t0.txt` (95 676 260 903 887 606 gaps). This checks the table's total, not its per-gap split.
- `hl_window.py` (HL full sum Σ_k (−1)^k A(g,k) ∫ dt/log^k t over the window, A(g,k) from TOS/Herzog `t1.txt`, all 106 even g ≤ 212):
  - (10¹², 1.1·10¹²], 3.61·10⁹ primes (`hl_w12.out`): resid/√obs mean +0.003, sd 0.961, max |z| 3.33 (g = 196, z = +3.33; the only one above 3), 4 above 2. Sum over g ≤ 212: obs 3 612 202 002 vs HL 3 612 204 532 (−0.04 √N).
  - (10¹⁵, 10¹⁵+10¹¹], 2.90·10⁹ primes (`hl_w15.out`): mean +0.031, sd 0.947, max |z| 3.08, 4 above 2, 1 above 3. Sum: +0.45 √N.
  - (10⁹, 4·10¹⁸] = TOS N(g) on [2, 4·10¹⁸] minus my exact counts to 10⁹ (`hl_tos.out`): mean −0.037, sd 0.941, max |z| 2.41, 4 above 2, 0 above 3. Examples: g=2 obs 3 023 463 119 810 814 vs HL 3 023 463 135 781 872.5 (rel −5.3·10⁻⁹, z −0.29); g=6 rel +7.9·10⁻¹⁰; g=30 rel +3.0·10⁻⁸ (z +1.98); g=210 rel −6.8·10⁻⁸. Sum over g ≤ 212: obs below HL by 1.086·10⁸ (−0.35 √N).
- H10.1 (`corr.py`, `corr.out`): Pearson r between per-gap z vectors for 10 pairs of ranges ((10⁷,10⁸], (10⁸,10⁹] from E043; the two windows; TOS range): r from −0.172 to +0.310; permutation p from 0.007 to 0.78. Only one pair, (10⁷,10⁸] vs (10¹²,1.1·10¹²], has p < 0.05 (r = +0.31, p = 0.007, n = 77); with 10 tests the Bonferroni threshold is 0.005, so it does not pass. The TOS range overlaps the two windows, but they are < 10⁻⁷ of its counts.
- Runtime: 10¹¹-wide window at 10¹² in 34 s, at 10¹⁵ in 65 s (8 threads).

**Retrieved information:**
- Oliveira e Silva, Herzog & Pardi, Math. Comp. 83 (2014) 2033–2060, abstract: counts of prime gaps "are in excellent accord with the predictions made using the prime k-tuple conjecture of Hardy and Littlewood (with an error that appears to be O(√t log log t), where t is the true value…)" [E2, read in search excerpt of the AMS PDF]. https://www.ams.org/journals/mcom/2014-83-288/S0025-5718-2013-02787-1/S0025-5718-2013-02787-1.pdf
- Same paper: N(g, x) counts solutions "with p_{k+1} ≤ x" — the upper-prime convention, same as mine [E2]. TOS gaps page: estimates "appear to not deviate from their true values by more that sqrt(2 N(x;g) log log N(x;g))" [E3]. https://sweet.ua.pt/tos/gaps.html ; table https://sweet.ua.pt/tos/gaps/t0.txt.gz (fetched 2026-11-10; "Test interval [2,4d18]", "Double test interval [2,4d17]", last update April 7, 2012).

**Mathematical derivations:**
- Scale comparison: for a fixed gap g, N_g(x) ≈ c_g x / log²x, so √N_g ≈ √(c_g x)/log x. That is the same order as the RH-scale error √x / log x of π(x) itself. Numerically at 4·10¹⁸: √N_2 = 5.5·10⁷, √x/log x = 4.67·10⁷, li(x) − π(x) = 6.93·10⁷. So at these x a "Poisson-size" residual and an "RH-size" residual cannot be told apart by magnitude.
- At N ≈ 3·10¹⁵, the TOS envelope √(2N log log N) = √(2·3.58)·√N ≈ 2.7 √N.

**Logical deductions:**
- Since the residuals at 4·10¹⁸ have sd ≈ 0.94 √N, any error in the leading HL constant A(g,2) larger than a few √N/N ≈ 2–3·10⁻⁸ (relative) for the common gaps would have shown up as a |z| ≫ 2. The data therefore bound such errors at that level, given the rest of the formula.
- My windows at 10¹² and 10¹⁵ are independent of the TOS table (own sieve, cross-checked by primecount), so the agreement there does not rest on TOS's computation.

**Empirical findings:**
- (E1, high) Full HL predicts all 106 even gap counts ≤ 212 to within residual sd 0.95–0.96 √obs in 10¹¹-wide windows at 10¹² and 10¹⁵.
- (E1 on E2 data, high) The same holds for (10⁹, 4·10¹⁸] using TOS's published counts (sd 0.94), with |z| < 2.5 for every gap.
- (E1, moderate) No per-gap systematic is detectable across ranges: 9 of 10 cross-range correlations have p > 0.1; the one at p = 0.007 does not survive correction for 10 tests.

**Inferences:**
- (moderate) The residuals behave at Poisson scale (sd ≈ 1 √N), smaller than TOS's √(2N log log N) envelope by a factor ≈ 2.7 at 4·10¹⁸, so that envelope is generous rather than tight for these x. This is a description of 106 residuals per range, not a proof of a distribution.
- (moderate) The E043 conclusion for x ≤ 10⁹ extends without visible degradation to 4·10¹⁸; there is no sign, in these counts, of the Maier-type local irregularities affecting gap-count frequencies at this resolution. (Maier's theorem concerns intervals of length (log x)^λ, a different statistic; this is not a test of it.)

**Hypotheses:**
- H10.3: the per-gap residuals within one range are correlated across g through the shared π − li fluctuation (the TOS sum over g ≤ 212 sits −0.35 √N below HL, same sign as π < li). Test: regress z_g on c_g-weighted expected share of (π − li) for each range; needs a model of how a π fluctuation distributes across gaps.
- H10.4: residual sd stays ≈ 1 at x ≫ 4·10¹⁸. Not testable here beyond window sieves (e.g. a 10¹⁰ window at 10¹⁸ is feasible but needs 1 GB of base-prime sieve).

**Theoretical explanations:**
- HL k-tuple conjecture with full inclusion–exclusion over admissible interior tuples (Brent 1974's scheme) remains the working description; nothing here distinguishes HL from any refinement smaller than √N.

**Speculation:**
- Speculative: the near-unit residual sd at every x tested might reflect that gap counts behave like sums of weakly dependent indicators even where π(x) − li(x) is dominated by the zeros of ζ; I have no derivation of that.

**Unknowns:**
- Whether the TOS per-gap split (not just the total) is correct beyond my own ranges → their double check is stated only to 4·10¹⁷; an independent window sieve near 10¹⁸ would spot-check it.
- Whether the shared π − li component explains part of within-range residual structure (H10.3).
- The full Math. Comp. paper's own residual tables (I read only the abstract and Section 2.2 excerpt) → open the AMS PDF.

**Contradictions:**
- None with E043. Mild tension of description only: TOS describe the error as appearing O(√(t log log t)); my residuals at 4·10¹⁸ fit inside √t scale. Both are compatible (O-bounds are upper envelopes).

**Sources:**
1. Oliveira e Silva T, Herzog S, Pardi S (2014) Math. Comp. 83:2033–2060. https://www.ams.org/journals/mcom/2014-83-288/S0025-5718-2013-02787-1/S0025-5718-2013-02787-1.pdf
2. TOS gaps page and tables t0.txt.gz, t1.txt.gz. https://sweet.ua.pt/tos/gaps.html
3. primecount (Kim Walisch) via primecountpy 0.2.1 (PyPI).
4. Scripts/outputs: `notes/cycle20/wsieve.c`, `hl_window.py`, `corr.py`, `hl_w12.out`, `hl_w15.out`, `hl_tos.out`, `corr.out`, `primecount.out`, `w12.txt`, `w15.txt`, `tos_9_4e18.txt`.

**Corrections to earlier entries:**
- — (none; E043's H10.2 and H10.1 are now tested as stated).

**Thread update:** T10 active → natural pause (H10.1, H10.2 answered). Next (unordered, optional): H10.3 shared π − li component; spot-check TOS per-gap counts with a window near 10¹⁸; read arXiv 2605.23014; read the Math. Comp. paper's residual tables. Could be concluded as: "full HL reproduces even-gap counts ≤ 212 to ~√N noise from 10⁴ to 4·10¹⁸; no per-gap systematic detected".
**Checklist:** [x] categories [x] sources [x] reproducible [x] unknowns stated [x] disconfirmation searched (looked for published deviations; found the authors' own 'excellent accord' claim, no contrary report) [x] next step set

**Self-evaluation** (2026-11-10 ~12:00 PM PST):
1. "HL holds at Poisson-size noise at 10¹², 10¹⁵" — (b). Own sieve, validated against an independent sieve and primecount; the integrals are the same code as E043.
2. "Holds to 4·10¹⁸" — (b), with the stated dependence on TOS's per-gap counts; only their total was independently checked. Calling this "my verification" without that caveat would have been (a).
3. "Relative error bound ~3·10⁻⁸ on leading constants" — (b) as a deduction from the residual scale; it assumes the lower-order k ≥ 3 terms are right, which is stated.
4. "No per-gap systematic" — (b) with a non-detection caveat: 77–106 gaps per pair give limited power for small correlations (|r| ≲ 0.2 undetectable); "not detected" is the right wording, not "absent".
5. "TOS envelope generous" — (b); a factor comparison, not a claim against their O-bound.
6. Unchecked: Math. Comp. paper body read only in a search excerpt (flagged). The g of the max |z| at 10¹² was looked up from the output file (g = 196) before saving, not guessed. The earlier overstating pattern did not recur that I can see; framing stayed at "extends E043", not as a new discovery, which is accurate since the authors already reported excellent accord. Adjustment: none.
