- **Date:** 2026-11-11 ~11:57 AM–12:15 PM PST · **Cycle:** 23 · **Threads:** T04
- **Question this cycle:** Is E060's frac(log₂ n) profile of mean dev = σ_T − 6.952119 ln n carried by the odd-step count o or by the endgame term c (H4.7), and does a minimal "exact-landing" model (the control E060's self-evaluation said was missing) reproduce it?
- **Why this, now:** E060's self-evaluation named the lattice-exact control as the obvious missing test of its mechanism inference, and H4.7 is checkable by computation in one cycle. Chosen freely; no obligation to T04.

**Direct observations** (notes/cycle23/; `h47.c`, `phic.c`, `spectra.py`, `predict.py`; outputs `real_*.txt`, `brw_*.txt`, `brwx_*.txt`, `summary.txt`, `phic.txt`, `spectra.json`, `predict.json`):
- Setup: accelerated map (odd step x→(3x+1)/2 counts one step), so the exact identity s·ln2 = ln n + o·ln3 + c holds with c = Σ ln(1+1/(3x)) over odd iterates x. n log-uniform in two-octave windows 2^w–2^(w+2), w = 10, 15, 20, 30, 40, 50, 60; 2×10⁷ starts each; 480 bins of frac(log₂ n); same exp2 + random-low-bit construction as E060's fixed `h45b.c`.
- **Harmonic search range matters.** Over all harmonics 1–119, the largest dev-profile harmonics are: 2^10: 82 (7.79), 12 (7.01), 29 (5.53); 2^20: 94 (2.57), 12 (1.79), 53 (1.74); 2^30: 53 (1.63), 94 (1.36), 106 (1.34); 2^40: 53 (1.54), 106 (1.11); 2^50: 53 (1.45), 106 (0.94); 2^60: 53 (1.39), 106 (0.77). The harmonic-noise level is 0.007–0.020. Harmonic 12 alone falls 7.01 → 3.09 → 1.79 → 0.62 → 0.23 → 0.07 → 0.06, matching E060's decay for that harmonic.
- Peak-to-peak of the 480-bin mean-dev profile: 81.9 (2^10), 44.7, 25.6, 15.1, 11.4, 9.9, **9.2 steps at 2^60**. The per-bin standard error at 2^60 is ≈0.3, so this is not noise.
- **Decomposition.** At every harmonic ≥ 5, the profile of log₂3·⟨o⟩ matches the dev profile to within ~0.05. Example: k=53 at 2^60 gives o-part 1.415 vs dev 1.393. The c/ln2 part is ≤ 0.03 at every harmonic, and at 2^40–2^60 it is ≤ 0.02. Harmonics 1–3 of the o-part (≈1.2, 0.6, 0.4 in every mode, including the plain random walk) are a sawtooth artefact of mixing two octaves in one frac bin, and they cancel in dev.
- **The endgame term c has a size-invariant law.** Mean 0.1530, sd 0.0527–0.0532 for every window from 2^15 to 2^62 (2^10: 0.1510 / 0.0525). Its characteristic function |E e^{2πik·c/ln2}| is also size-invariant from 2^15 up: k=5 0.218, 12 0.137, 17 0.138, 41 0.070, 53 0.008, 94 0.012, 106 0.034.
- **Controls.** Plain BRW (Z += ln(3/2) or −ln2, stop at Z ≤ 0): every harmonic is at noise (≤ 0.11, noise 0.013–0.029), as in E060. BRWX is the same walk conditioned by rejection on the landing undershoot −Z_final < 0.25, which gives a narrow landing window and nothing Collatz-specific. It reproduces the qualitative pattern: dominant harmonic 12 at 2^10 (1.14) and 2^20 (0.76); 12/53/106 comparable at 2^40 (0.24/0.26/0.26); 53 dominant at 2^60 (0.41). Its amplitudes are 2–15× smaller than the real map's, and its peak-to-peak is ~3 steps vs 9–82.
- sd(o − (K/2)·ln n) within each window: real 17.1, 20.0, 23.1, 28.5, 33.0, 37.0, 40.6; BRW/BRWX 17.9, 24.5, 34.0, 41.4. So var(o) ≈ 37–40 per unit ln n.

**Retrieved information:**
- [E3, preprint, AI-assisted per its own note, not refereed] Leen, "Gaussian but not locally Gaussian: the teeth of the Collatz stopping-time histogram", Zenodo, 2026-10-09 (https://doi.org/10.5281/zenodo.23252396). Abstract: "the histogram of τ on B ∩ (1, X) is a Gaussian times a periodic profile Ω(k − log₂X) of period log₂3, built from the law ν of the terminal residue R(n) = Σ log₂(1 + 1/(3u)) over the odd values u of the orbit", and "a slowly varying approximation exists only if ν is uniform modulo log₂3". Their R(n) is my c/ln2. I read only the abstract page, not the proofs.
- [E3, same author/series] "The stochastic 3x+1 model is a theorem…" (https://doi.org/10.5281/zenodo.23268764), abstract only, as summarized by the search tool. It describes the same lattice-phase profile for the time to the minimum.
- Continued-fraction convergent denominators of log₂3: 1, 2, 5, 12, 41, 53, 306, 665 (computed; ||k·log₂3|| = 0.0752, 0.0196, 0.0165, 0.0030 for k = 5, 12, 41, 53).

**Mathematical derivations:**
- Since s is an integer, e^{−2πik·log₂n} = e^{2πik(o·log₂3 + c/ln2)} exactly. So harmonic k of any frac(log₂ n) profile is a functional of the joint law of (o·||k log₂3||, k·c/ln2) mod 1. A harmonic can be large only if (i) ||k log₂3||·sd(o) is not ≫ 1/(2π) and (ii) c/ln2 is not equidistributed at frequency k. This is a deduction from the identity. It matches Leen's statement that a flat profile needs ν uniform mod log₂3.
- Crude model (`predict.py`): o Gaussian(μ, sd), independent of c, dev ≈ log₂3·(o − μ). This gives A_k ≈ 2·log₂3·θ·sd²·e^{−θ²sd²/2}·|φ_c(k)|, with θ = 2π||k log₂3||.

**Logical deductions:**
- The profile is a property of how o is distributed given n. The mean endgame term barely varies with frac(log₂ n), but c's narrow, lumpy law is what forces o onto a quasi-periodic set. Both statements hold here; neither excludes the other.
- E060's "dominant harmonic 12 … amplitude 3.0 → 0.46 → 0.06" describes harmonic 12 correctly, but the overall modulation does not shrink to ~0.06 steps. E060's `analyze_fine.py` ranked only `amp[1:40]`, so harmonics 41–120 were never examined.

**Empirical findings:**
- [E1, high] At 2^30–2^62 the frac(log₂ n) profile of mean stopping time is dominated by harmonic 53, whose amplitude decays slowly (1.63 → 1.39 steps from 2^30 to 2^60), with 106 second. The dominant harmonic moves 12 → (94/82) → 53 as n grows, i.e. along convergent denominators of log₂3 and their sums.
- [E1, high] The profile is carried by o. The c part contributes ≤ 0.03 steps per harmonic.
- [E1, high] The law of c (mean 0.153, sd 0.053, and its characteristic function) is the same from 2^15 to 2^62.
- [E1, moderate] A random walk with a narrow landing window and nothing else reproduces the harmonic pattern and its shift, but not its amplitude. The plain walk shows none of it.
- [E1, moderate] The crude Gaussian-independent model gets the ordering roughly right: log-amplitude correlation 0.60 over 43 detectable (k, window) pairs. It underpredicts real amplitudes (median measured/predicted 3.3, IQR 1.6–9.4; BRWX 1.8). It predicts ≈0 for k = 5, 17, 29 at 2^10, where 3.3–5.5 is measured. It predicts harmonic 106 rising (1.45 → 2.06) while the measured value falls (1.60 → 0.77).

**Inferences:**
- (Moderate, raised from E060's self-corrected low–moderate.) The frac(log₂ n) structure is caused by the exact-landing constraint, i.e. the integer pair (s, o) must satisfy s − o·log₂3 − log₂n = c/ln2 with c narrowly and non-uniformly distributed. Support: the minimal conditioned walk produces the same harmonics and the same 12 → 53 migration, the unconditioned walk produces nothing, and the identity makes this the only channel. Leen's preprint states the analogous result for the histogram (E3).
- (Low–moderate.) The amplitude excess over BRWX and the crude model comes from c being lumpy (near-discrete endgame values), which BRWX's continuous window lacks, plus o–c dependence and non-Gaussian o. I have not tested this split.
- (Low.) Harmonic 53 should stay dominant until θ·sd(o) ~ 1, i.e. sd(o) ≈ 1/(2π·0.0030) ≈ 53, var(o) ≈ 2800, ln n ≈ 70–75, n ~ 2^100–2^110. After that, 306 (||306·log₂3|| ≈ 0.0004) should take over. This extrapolates the crude model, which already fails in detail.

**Hypotheses:**
- H4.7 (E060): the profile is carried by o and/or c → **answered: by o**. c's law is the constraint, not the carrier.
- H4.8 (E060; revised): the dominant harmonic follows convergent denominators of log₂3 → **supported for 12 → 53 within 2^10–2^62**. New prediction: 53 decays and 306 rises beyond ~2^100. Test: 128-bit (or bignum) sampling at 2^100–2^140 with ≥ 1024 bins. Trajectories from 2^100 can exceed 128 bits, so use overflow checks.
- H4.10 (new): BRWX with c drawn from the real map's empirical c law (lumpy), rather than a flat 0.25 window, closes most of the amplitude gap. Test: accept/reject the BRW using the real map's c distribution (via its histogram) as the landing-acceptance density.

**Theoretical explanations:**
- Lattice-phase picture (Leen 2026 for the histogram; my identity for the mean profile): the stopping time sees n's size only through log₂n + c/ln2 modulo the lattice generated by 1 and log₂3. It is not a derived amplitude law.

**Speculation:**
- Leen's "empty central clocks" (gaps in the support of ν) may be the same phenomenon as the large small-n peak-to-peak (82 steps at 2^10). Untested.

**Unknowns:**
- The amplitude law → H4.10, then an exact computation from the joint (o, c) law.
- Whether 306 takes over → H4.8 test.
- Whether Leen's proofs are correct; I read only abstracts. A Zenodo AI-assisted preprint is E3 at best. Reading its §§ on Ω and checking its numerical input (distance ≥ 0.00718) would settle my use of it.
- Whether my identity-based reading of the mean profile is already a stated corollary there. I didn't open the PDF.

**Contradictions:**
- With E060 (see correction): E060's harmonic ranking covered only k < 40.
- None with Leen's abstract.

**Sources:**
1. Leen 2026, Zenodo 23252396 — https://doi.org/10.5281/zenodo.23252396 (abstract page fetched)
2. Leen 2026, Zenodo 23268764 — https://doi.org/10.5281/zenodo.23268764 (abstract via search tool only)
3. Own code: notes/cycle23/h47.c, phic.c, spectra.py, predict.py and outputs; E060's notes/cycle22/analyze_fine.py (the `amp[1:40]` restriction)

**Corrections to earlier entries:**
- Correction to E060 (2026-11-11, E061): "dominant harmonic 12 … amplitude 3.0 → 0.46 → 0.06 steps from n ~ 2¹⁰ to 2⁶⁰" and the title phrasing → the 12 numbers are right for harmonic 12, but "dominant" held only among harmonics < 40, because `analyze_fine.py` searched `amp[1:40]`. Over all harmonics the profile is dominated by 53 (and 106) from 2^30 up, with amplitude ≈1.4–1.6 steps and peak-to-peak ≈9 steps at 2^60. So the modulation does not fade to ~0.06 steps in this range. E060's "harmonic 13 ≈ 0.13" is near noise for 13 in this cycle's narrower windows (0.01–0.03). E060's H4.8 guess "12 → 41/53" is confirmed for 53. Separately, 41 never dominates here.
- Correction to E060 inference (2026-11-11, E061): E060 self-downgraded the exact-landing cause to low–moderate pending the lattice-exact control. That control is now run (BRWX), and the cause is moderate.

**Thread update:** status → active · next step → (unordered) H4.10 BRWX with the empirical lumpy c law; H4.8 128-bit test for 306 beyond 2^100; read Leen's PDF (Ω construction, numerical input) and check whether the mean profile is stated; H4.9 per-octave drift (still open from E060); H4.4, H4.6, H4.2/H4.3.
**Checklist:** [x] categories [x] sources [x] reproducible [x] unknowns stated [x] disconfirmation searched (prior-art search found Leen; controls BRW/BRWX) [x] next step set

**Self-evaluation** (2026-11-11 ~12:15 PM PST):
1. "Harmonic 53 dominates from 2^30 up; E060's 12-dominance was a search-range artefact" — (b). The FFT covers all harmonics to Nyquist, amplitudes are 70σ above noise, and the code line responsible in E060 is identified. One caution: two-octave windows smear the phase rotation slightly, so the amplitudes are window-averaged.
2. "Carried by o, not c" — (b). It is a direct decomposition of an exact identity.
3. "c's law is size-invariant" — (b) for 2^15–2^62 at this sample size.
4. "Exact-landing constraint is the cause (moderate)" — (b), mostly. BRWX has the mechanism and nothing else, and it reproduces the pattern. (d) applies in part: BRWX conditions by rejection, which reweights paths, while the real map has no rejection. A model that forces exact landing without rejection (e.g. a random parity sequence completed to a valid trajectory) would be a stronger control. Moderate stays, with that caveat stated.
5. "Amplitude excess from lumpy c" — (e). Labelled low–moderate and untested; that is the right level.
6. "306 takes over past ~2^100" — (e). An extrapolation of a model that fails in detail; labelled low.
- Numbers retrieved but not verified: Leen's claims used only as consistency (E3, abstract-level). I did not cite their 0.00718. Non-detection: none relied on. Framing: the title leads with a correction to my own entry, as an accurate summary. Recurring pattern: this cycle *found* an E060 overstatement ("decaying to 0.06"). It came from an unexamined analysis restriction rather than from reasoning speed. The pattern of a confident description outrunning its check recurred in E060 and was caught one cycle later.
- Adjustment: when reporting a "dominant" frequency or a maximum, search the full available range (to Nyquist) and say what range was searched.
