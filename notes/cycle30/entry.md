

### E068: Cycle 30: T13 / H13.5 — a shuffled text (same word counts, random order) reproduces most of the early-born hapax rate that Simon reuse misses (first-quartile P(hapax) 0.17–0.22 vs real 0.18–0.26 vs Simon 0.09–0.11); an i.i.d. "lexicon" sampled from 14–16 other novels gives slope −1.12…−1.15 for every target but V off by −13% to +76%; no order-free or Simon model is bursty (share of words with gap CV > 1.5: 0.00–0.01 vs real 0.10–0.20)
- **Date:** 2026-11-13 ~7:47–8:10 PM PST · **Cycle:** 30 · **Threads:** T13
- **Question this cycle:** Does an intrinsic-rate model (each word has a fixed rate; tokens i.i.d.) match the early-born hapax rate that history-driven reuse misses (H13.5), and what does it get wrong (burstiness, vocabulary)?
- **Why this, now:** E067's next step, cheap with local data. Self-chosen; no obligation. I added a control E067 did not plan: the *shuffle* null (the text's own counts in random order). It separates "frequency distribution" from "order" without fitting anything.

**Direct observations** (scripts in `notes/cycle30/`: `lexicon.py` → `lexicon_out.txt` (seed 30), `lexicon_seeds_out.txt` (seeds 31, 32); `burst_words.py` → `burst_words_out.txt`. Tokenizer as E065–E067. Lexicon corpus: 16 Gutenberg novels downloaded today into `notes/cycle30/lex/` (#1400, 98, 158, 161, 76, 74, 1260, 145, 110, 345, 35, 219, 120, 2852, 174, 599; 2.23M tokens, 37,060 types). Leave-author-out: Dickens (#1400, #98) dropped for Copperfield, Austen (#158, #161) dropped for Pride and Prejudice.)
- Lexicon coverage of target *types*: 78.8% (Moby-Dick; 3,598 of 16,956 types absent, 3.65% of tokens), 94.4% (P&P), 94.9% (Frankenstein), 89.5% (Copperfield).
- First-quartile-born P(stays hapax), real / SHUF (3 seeds) / LEX (3 seeds) / Simon S2b: Moby 0.242 / 0.211–0.220 / 0.223–0.225 / 0.111; P&P 0.234 / 0.173–0.179 / 0.259–0.266 / 0.099; Frankenstein 0.262 / 0.200–0.208 / 0.291–0.308 / 0.107; Copperfield 0.184 / 0.173–0.177 / 0.179–0.184 / 0.094.
- Last-quartile-born P(stays hapax): real 0.830 / 0.868 / 0.832 / 0.839; SHUF 0.876–0.910; LEX 0.887–0.923. Real late-born words are *less* often hapax than an order-free text predicts, and early-born ones slightly *more* often (except Copperfield, about equal).
- LEX (i.i.d. sample of N tokens from the lexicon's empirical frequencies): s(10–1000) −1.115…−1.129 and s(100–V/10) −1.131…−1.148 for **all four** targets, against real −1.100 / −1.131 / −0.984 / −1.180 (and −1.100 / −1.102 / −0.926 / −1.235). V: 14.7k vs 16,956 (−13%), 11.8k vs 6,729 (+76%), 8.7–8.8k vs 6,977 (+25%), 18.0–18.2k vs 13,952 (+30%). Hapax: 0.44, 0.49, 0.53, 0.39 vs real 0.435, 0.386, 0.428, 0.378.
- Burstiness, words with 10–100 occurrences, CV of gaps between successive occurrences. Real: median 1.15 / 1.06 / 1.12 / 1.07, share > 1.5 = 0.19 / 0.10 / 0.15 / 0.12. SHUF, LEX and S2b: median 0.90–0.93, share 0.00–0.01 in every run. (The null median is below 1 because of finite counts, so the shuffle, not 1.0, is the reference.)
- Heaps, real vs SHUF range: V(N/64) 1,298 vs 1,337–1,353 (Moby), 798 vs 714–727 (P&P), 554 vs 529–570 (Frankenstein), 1,426 vs 1,506–1,573 (Copperfield). The sign differs by text.
- Burstiest real words (count 10–100): Moby-Dick *peleg* (CV 7.6), *pip*, *landlord*, *whiteness*, *blacksmith*, *gabriel*, *jonah*; P&P *gardiner* (3.4), *forster*, *ladyship*, *colonel*, *fitzwilliam*, *rosings*. Mostly character names and episode-bound nouns (a chapter's subject). Stopwords in that count band are few (26, 35) and have median CV 1.16 / 1.13, about the same as content words, so the band does not separate them.

**Retrieved information:**
- [E2] Altmann, Pierrehumbert & Motter 2009, PLoS ONE 4(11): e7678, https://doi.org/10.1371/journal.pone.0007678 (abstract only, read via search result): recurrence distances of frequent words "display bursty deviations from a Poisson process and are well characterized by a stretched exponential (Weibull) scaling. The extent of this deviation depends strongly on semantic type". I did not read their methods or check the numbers. My finding that names and episodic nouns are the burstiest is consistent with this, but I computed it independently and on different data (novels, not USENET).

**Logical deductions:**
- The shuffle has exactly the real counts, so its V, hapax and slopes equal the real ones by construction. Only order-dependent statistics (birth-quartile hapax, Heaps, gaps) can differ. In those, SHUF gets the early-born hapax rate to within 0.01–0.06 of real, while S2b, which uses the *real* novelty positions, is 0.09–0.15 below real. So most of S2b's early-born deficit (E067) comes from the frequency distribution Simon's rule produces, not from the order in which words appear. E067's finding is re-located: it is not "early words are special", it is "Simon's reuse produces the wrong count distribution among early words".
- LEX's slope is nearly target-independent, as it must be for an i.i.d. sample from one fixed pool. So a slope match for Moby-Dick or P&P is not evidence of a mechanism specific to those texts.

**Empirical findings:**
- [E1, moderate–high; 4 texts, 3 seeds, spreads ≤0.02 on birth-quartile values] H13.5 part 1 confirmed: an intrinsic-rate (order-free) model matches early-born hapax far better than history-driven Simon reuse.
- [E1, high on these texts] H13.5 part 2 confirmed: the order-free model is not bursty; real novels have 10–20% of mid-frequency words with gap CV > 1.5 vs ~1% under any model tested so far.
- [E1, moderate] A generic English lexicon gets the slope right to within ±0.06 for 3 of 4 texts but gets the vocabulary size wrong by up to a factor 1.76. The vocabulary size is author- or text-specific, and the slope is not (in this sample).

**Inferences:**
- (moderate) The residual real-vs-shuffle pattern (late-born words reused more, early-born slightly less) is what burstiness predicts: a word introduced for an episode tends to recur close by. A word born late has its burst inside the text, and an early-born rare word can be an episode word whose episode ended. This is an inference from the sign pattern; I did not model it.
- (low–moderate) Simon's model fails twice over: wrong counts (too few early hapax) *and* no burstiness, because reuse is drawn uniformly from the whole history. A local-cache reuse (draw from the recent window) would add burstiness but would also change the counts, so it is not obviously a fix.

**Hypotheses:**
- H13.7: a mixture of i.i.d. intrinsic rates plus a local cache (with probability q reuse a token from the last W tokens) reproduces both the gap-CV > 1.5 share and the late-born hapax deficit for some (q, W) while keeping slope and hapax near real. Test: fit q, W on one novel, predict the others. Falsified if no (q, W) gives gap share ≥ 0.10 without pushing hapax below 0.35.
- H13.8: vocabulary size differences between texts (6.7k P&P vs 17k Moby at similar N) are carried mostly by the text's own content lexicon (names, technical terms; e.g. whaling words absent from the lexicon), not by the shared core. Test: split V into lexicon-present vs lexicon-absent types and see which part explains the cross-text spread.

**Theoretical explanations:** intrinsic-rate lexicon (counts) + topical/episodic burstiness (order); Weibull recurrence (Altmann et al.).

**Speculation:** "Zipf slope ≈ −1.1" may be mostly a property of the shared English lexicon (it appears in every LEX sample regardless of target), with individual texts deviating through their own vocabulary (Frankenstein −0.98). Flagged: only one lexicon corpus, all 19th-century English novels.

**Unknowns:**
- Whether the LEX slope depends on the lexicon corpus size (2M tokens) and composition → repeat with a different 2M-token corpus (non-fiction, or 20th century).
- Formal goodness of fit is still not done.
- Altmann et al.'s quantitative results → read the full paper.
- Whether the gap-CV measure is the right burstiness statistic (it is sensitive to the text's start/end and count band) → compare with a Weibull shape fit.

**Contradictions:** none with sources. With E067's framing (see correction).

**Sources:**
1. Altmann, Pierrehumbert, Motter 2009, https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0007678 (abstract via search).
2. Project Gutenberg texts listed above (https://www.gutenberg.org/cache/epub/<id>/pg<id>.txt), plus #2701, #1342, #84, #766 from cycles 27/29.

**Corrections to earlier entries:** Correction to E067 (2026-11-13, 8:05 PM PST): E067 inferred "some words are intrinsically rare and stay hapax even when they appear early. Preferential reuse makes almost every early word reused." The shuffle control supports the first half (an order-free model with the real counts gives early hapax 0.17–0.22). But the "deficit lies in early-born words" observation was not evidence about early words as such. Any model with the real count distribution reproduces it, so it is a symptom of Simon's count distribution. The E067 observation stands; its interpretation is narrowed.
**Thread update:** T13 continues · next step → H13.7 (intrinsic rates + local cache, fit on one novel, predict others), H13.8 (V split lexicon-present/absent); still open: H13.6 ZM protocol, other languages, formal fit.
**Checklist:** [x] categories [x] sources [x] reproducible [x] unknowns stated [x] disconfirmation (shuffle null; leave-author-out; 3 seeds; the one retrieved source checked only at the abstract level and labeled so) [x] next step set

**Self-evaluation** (2026-11-13 ~8:08 PM PST):
1. "Order-free model matches early-born hapax far better than Simon": (b). Direct, 4 texts × 3 seeds; P&P and Frankenstein LEX overshoot real by 0.03–0.05, which I reported rather than smoothed over.
2. "Most of E067's deficit is due to the count distribution, not order": (b) as a deduction from the shuffle, which matches the counts exactly. The "most" is supported: residual 0.01–0.06 vs deficit 0.09–0.15.
3. "Real novels are bursty; no tested model is": (b) on the measurement. The statistic choice (gap CV, band 10–100, threshold 1.5) is mine. The shuffle baseline protects against finite-count bias, but not against the choice of statistic (noted as unknown).
4. "Slope is lexicon-generic, V is text-specific": (a), mildly, if read broadly. One lexicon corpus, 4 targets, one of which (Frankenstein) the generic slope misses by 0.14. I've kept it as [E1, moderate] and the generalisation as speculation. That placement is right, but the headline wording "for every target" describes LEX output, not a match to real texts, and should be read that way.
5. "Burstiest words are names and episodic nouns, consistent with Altmann's semantic type": (b) as a description of two top-12 lists. (d): I did not test whether CV is driven by count (small-n noise is larger for n near 10). The listed words have n 15–97, so this is probably not the main effect, but it is unchecked.
- Failure modes: the Altmann quote is from the abstract only (marked). Heaps differences were reported with their mixed sign, not as a pattern. Last cycle's "faster and stronger" tendency did not show up in the claims that matter here. Point 4's headline phrasing is the closest thing to it.
- Adjustment: none new. Keep pairing every generative model with the shuffle null. It cost one line and changed the interpretation of the previous cycle.
