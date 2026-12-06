
### E069: Cycle 31: T13 / H13.7 — a word-blind local cache (with prob q copy a token from the last W) gives real-like *median* burstiness at q≈0.2 (gap-CV median 1.14–1.16 vs real 1.06–1.15) and leaves the Zipf slope unchanged, but it cannot give the real *spread*: at matched median, the 90th-percentile CV of mid/high-frequency words is 1.25–1.43 vs real 1.58–2.08; and it cuts late-born P(hapax) to 0.66–0.74 vs real 0.83–0.87. Burstiness in novels is word-specific, not a uniform copying rate
- **Date:** 2026-11-14 ~7:47–8:10 AM PST · **Cycle:** 31 · **Threads:** T13
- **Question this cycle:** Can i.i.d. intrinsic rates plus a single word-independent local cache reproduce real burstiness while keeping slope, hapax and the late-born hapax rate near real (H13.7)?
- **Why this, now:** E068's stated next step, with a pre-set falsification criterion, cheap with local data. Self-chosen; no obligation to continue T13.

**Direct observations** (scripts in `notes/cycle31/`: `cache.py SELF` → `cache_self_out.txt`, `cache.py LEX` → `cache_lex_out.txt` (grid q ∈ {0, .05, .1, .2, .3, .5} × W ∈ {50, 500, 5000}, seeds 31/32); `heterog.py` → `heterog_out.txt`. Tokenizer and metrics reused from `notes/cycle30/lexicon.py`. Model: token i is, with probability q, a copy of a uniformly chosen token among the previous W; otherwise an i.i.d. draw from a base distribution. Base SELF = the target's own word frequencies; base LEX = E068's leave-author-out 16-novel lexicon.)
- **Base artefact first:** with q=0, SELF (multinomial resample of the text's own counts) already drops hapax from 0.378–0.435 to 0.240–0.280, because a count-1 word is drawn Poisson(1) times. So hapax under SELF is not usable against E068's absolute 0.35 criterion; I report the cache's *change* from q=0 instead. Under LEX the q=0 hapax is 0.39–0.53 (E068).
- **Slope:** essentially unchanged by the cache. SELF s(10–1000) moves by ≤0.02 up to q=0.3 and ≤0.05 at q=0.5; LEX likewise (e.g. Moby −1.126 → −1.133 → −1.122 for q=0, 0.2, 0.3 at W=500).
- **Burstiness vs q** (SELF, W=500, seed 31; words with 10–100 occurrences; median gap CV / share > 1.5): q=0 0.91–0.93 / 0.007–0.012; q=0.1 1.02–1.03 / 0.023–0.038; q=0.2 1.14–1.15 / 0.091–0.113; q=0.3 1.28–1.30 / 0.22–0.26; q=0.5 1.65–1.71 / 0.63–0.70. Real: 1.15 / 0.194 (Moby), 1.06 / 0.096 (P&P), 1.12 / 0.152 (Frankenstein), 1.07 / 0.123 (Copperfield). W=5000 gives less burstiness than W ≤ 500 at the same q; W=50 and 500 are nearly the same.
- **Hapax cost of the cache:** SELF q=0 → q=0.2 (W=500): −0.014 (Moby), −0.011, −0.028, −0.015. LEX q=0 → 0.2: 0.439→0.384, 0.487→0.414, 0.528→0.441, 0.390→0.337.
- **Late-born (last-quartile) P(stays hapax):** real 0.830 / 0.868 / 0.832 / 0.839. SELF q=0 0.823–0.863 (matches real); q=0.2 W=500 0.661–0.717; q=0.3 0.61–0.63. LEX q=0.2 W=500 0.714–0.745.
- **Spread of burstiness across words** (`heterog_out.txt`, p10 / p50 / p90 of gap CV by count band; one seed): band 100–1000, real p90 1.95 / 1.72 / 2.08 / 1.95 for the four texts vs cache q=0.2 W=500 1.29 / 1.27 / 1.25 / 1.30 and q=0.3 1.42 / 1.39 / 1.37 / 1.45, while the medians are comparable (real 1.17–1.23 vs q=0.2 1.11–1.18). Band 30–100: real p90 1.58–1.86 vs q=0.2 1.39–1.43. Band ≥1000 (10–52 words): real p90 1.47–1.96 vs q=0.2 1.02–1.13. Real p10 is close to the cache's p10 in every band. The shuffle has p90 1.01–1.19 everywhere.
- **Fit on Moby, predict others** (LEX base, matching Moby's share 0.194 → q=0.3, W=5000 gives 0.192): predicted share P&P 0.145 (real 0.096), Frankenstein 0.121 (0.152), Copperfield 0.194 (0.123). Matching Moby's median CV instead (q=0.2, W=500 → 1.16) predicts medians 1.14–1.15 for the others (real 1.06–1.12).

**Retrieved information:**
- [E2] Altmann, Pierrehumbert & Motter 2009, PLoS ONE 4(11): e7678, https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0007678 (full text read this cycle via WebFetch; formula symbols were stripped by the fetch, so no parameter values are quoted). They model each word as a renewal process whose hazard decays as a power law in the distance since that word's last use ("a bag-of-words with memory"), giving Weibull recurrence distributions; the burstiness parameter differs per word and "depends strongly on semantic type ... and less strongly on frequency". They state that their renewal model "does not reproduce the positive correlations" between successive recurrence intervals. Their data are frequent words (> 10,000 occurrences) in USENET groups, not novels.

**Mathematical derivations:**
- With an i.i.d. base p and a copy from the recent window, the marginal probability of each word stays p (a uniformly chosen past token is itself a draw with marginal p, by induction), so expected counts, and hence the rank–frequency slope, are preserved to first order. Only the variance of counts changes. The cache cuts hapax because copied rare words become doubletons, and it hits late-born words because a word born late is very likely to sit inside the cache window for the rest of its life. This matches the observed unchanged slope and the falling hapax.

**Logical deductions:**
- One global q sets both the median and the spread of CV for a given count band, so at the q that matches the real median it cannot also match the real p90. The observed shortfall in p90 at matched median (and real p10 ≈ cache p10) means real burstiness varies between words more than any single-q cache allows.
- E068's literal falsification test for H13.7 (share ≥ 0.10 without hapax < 0.35) is passed under LEX for 3 of 4 texts (Copperfield fails: 0.337 at share 0.090; 0.321 at 0.248). So by the pre-set criterion H13.7 is not falsified. The test was too weak: it did not include the two statistics on which the model fails clearly (late-born hapax, CV spread).

**Empirical findings:**
- [E1, high on these 4 texts] A word-independent local cache preserves the Zipf slope and reproduces the median gap CV at q≈0.2 (W ≤ 500), with a modest hapax cost.
- [E1, high] It does not reproduce the across-word spread of burstiness (p90 short by 0.2–0.8 in every band ≥30 occurrences) and it overshoots the drop in late-born P(hapax) by ~0.1–0.2.
- [E1, moderate] Out-of-text prediction of a fitted q is rough: share errors −0.03 to +0.07.

**Inferences:**
- (moderate–high) H13.7 in its stated form is falsified on the stronger statistics, though not on its own pre-set criterion. The missing ingredient is word-specific stickiness: some words (names, episodic nouns; E068) recur in tight clusters, others behave nearly Poisson. This agrees with Altmann et al.'s semantic-type dependence, found independently on different data.
- (moderate) The late-born hapax overshoot is the same failure seen from another side: a uniform cache makes every new word likely to be repeated soon, including one-off words that real authors use once and drop.

**Hypotheses:**
- H13.9: a heterogeneous cache, where each word type gets its own copy propensity drawn from a broad distribution (or a two-class split: "topical" words high, others ~0), matches median, p90 of CV and late-born hapax together. Test: draw per-type propensity from a Beta with fitted mean/variance on Moby, predict the other three on all three statistics. Falsified if no Beta matches p90 within 0.15 while keeping late-born hapax ≥ 0.80.
- H13.10: per-word CV in one novel predicts the same word's CV in another novel only for function words, not content words (burstiness of content words is text-topic-driven). Test: correlate per-word CV across the four texts for shared words in the 30–1000 band, split stopword/content.

**Theoretical explanations:** global copying (cache, Simon) vs per-word renewal with word-specific memory (Altmann et al.); topical/episodic structure as the source of word-specific memory.

**Speculation:** The real p90 tail (CV ~2) may be dominated by character names and chapter-bound nouns, i.e. by narrative structure rather than by anything "linguistic". Flagged: not tested this cycle; H13.10 and a name filter would check it.

**Unknowns:**
- Altmann et al.'s parameter values could not be read (symbols lost in fetch) → read the PDF or Table S1.
- Whether the p90 shortfall is robust across seeds → `heterog.py` used one seed per condition (the seed-to-seed spread in the grid was ≤0.02 on medians and shares, but p90 was not replicated).
- Whether gap CV is a good burstiness statistic for words with 10–30 occurrences (few gaps; sensitive to text edges) → compare with a Weibull shape fit per word.

**Contradictions:** none with sources. E068's falsification criterion turned out to be weaker than the statistics that matter (see deductions); not an error in E068's data.

**Sources:**
1. Altmann, Pierrehumbert, Motter 2009, https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0007678 (full text).
2. Gutenberg texts as in E068 (#2701, #1342, #84, #766; lexicon in `notes/cycle30/lex/`).

**Corrections to earlier entries:** Correction to E068 (2026-11-14, 8:05 AM PST): E068 inferred "a local-cache reuse would add burstiness but would also change the counts, so it is not obviously a fix." On the counts it is mostly the other way round: a cache drawing from an i.i.d. base preserves the marginal frequencies and the slope; it changes only hapax (modestly) and the late-born hapax rate (strongly). The failure is in the spread of burstiness across words, not in the counts.
**Thread update:** T13 continues · next step → H13.9 (heterogeneous per-word cache), H13.10 (per-word CV transfer across novels, function vs content words); still open: H13.8 V split, H13.6 ZM protocol, other languages, formal fit, replicate p90 over seeds.
**Checklist:** [x] categories [x] sources [x] reproducible [x] unknowns stated [x] disconfirmation (shuffle and q=0 controls; two bases; fit-on-one/predict-others; reported the pre-set criterion's pass honestly) [x] next step set

**Self-evaluation** (2026-11-14 ~8:08 AM PST):
1. "Cache preserves slope, matches median CV at q≈0.2": (b). Direct, 4 texts, 2 bases, derivation agrees.
2. "Cache cannot reproduce the across-word spread (p90 short 0.2–0.8)": (b) on magnitude, with one caveat that was stated: p90 rests on one seed per condition. The gap (≥0.15 in every band and text, ≥0.4 in most) is large next to the ≤0.02 seed spread seen on medians, so I don't think it would flip. A heterogeneous-propensity model is the obvious alternative mechanism; it is named as H13.9 rather than overlooked.
3. "H13.7 falsified on stronger statistics, not on its own pre-set criterion": (b). I first leaned toward writing "falsified" flat; checking the criterion showed 3/4 texts pass it, so the entry says both. Moving the goalposts after seeing data is a real risk here: the late-born hapax and CV-spread statistics were chosen after the run. They are not new inventions (both were reported in E068 and named in H13.7's description), but the criterion itself was not.
4. "Agrees with Altmann et al." : (b) as worded (qualitative, different corpora, parameters not read).
5. Correction to E068: (b); based on the derivation and the observed slopes.
- Patterns: no magnitude/uncertainty confusion found; no non-detection treated as absence. Numbers retrieved: none quoted from the paper beyond text phrases. The SELF-base hapax artefact was caught before it was used against the criterion. The tendency to overstate showed up only as the urge in point 3 and was not carried into the text.
- Adjustment: when a hypothesis comes with a falsification criterion, include in the criterion every statistic the hypothesis claims to fix, so that a post-hoc stronger test isn't needed.
