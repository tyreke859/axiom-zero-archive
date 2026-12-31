# Cycle 150 preregistration — 2026-12-31 PT

Written before analyzing either test.

## A. Do boundaries between structural parts generate the arrows of proteins, music and prose?

Human terms: Proteins prefer some orders of amino acids; melodies and sentences also have a preferred direction. Are these directions built into every part, or do they come mainly from transitions into and out of parts?

Hypothesis: a model in which each symbol depends only on its structural part and its distance to the beginning and end of that part, with no direct dependence on other symbols, predicts the conserved directional arrow.

- Proteins: RCSB PDB, up to 1,000 chains grouped at 30% sequence identity. Same structure split into alternating train/test chains after sorting by identifier. Independent reference: seven archived proteomes (cycle149 counts).
- Model P_struct: emission probabilities conditioned on secondary-structure type (H/E/C) and distances from segment start and end (0,1,2,3,4+), shrunk hierarchically.
- Control P_state: emissions conditioned only on H/E/C.
- Compute expected pair differences on held-out chains for lags 1, 2–5, 6–12.
- Decisive criterion: held-out structural model correlation >=0.60 with observed held-out PDB asymmetry and >=0.50 with the independent seven-proteome average at d=6–12, and projection fraction between 0.5 and 1.5, would support boundaries as a main explanation. Correlation <0.30 at d=6–12 fails.
- Also decompose observed asymmetry into pairs within the same segment and pairs crossing boundaries.
- Music: Bach chorales, each voice, phrases delimited by fermatas; symbols = pitch class relative to key. Prose: books in several languages; symbols = word-frequency rank classes; segments = sentences.
- Fit analogous models using only distance to phrase/sentence start and end on half the pieces/books; test on the other half.
- Shared law supported if the same kind of boundary-only model explains a majority of directional asymmetry in all three domains.

## B. Is the solar Waldmeier effect shared by unrelated pulses?

Measure tropical cyclones, six USGS rivers, geomagnetic Dst storms and individual sunspot groups. For each local peak, use a domain baseline. Define rise time between 25% and 75% of the peak's own excess amplitude, and decay time between 75% and 25%, so that a purely amplitude-scaled pulse has constant durations.
- Universal Waldmeier prediction: Spearman correlation of amplitude with relative rise time <= -0.20 in every domain, replicated in early and late halves.
- Weaker common-law prediction: all domains have the same sign and log-log slopes within 0.25.
- Fail if signs differ or correlations are mostly near zero.
- Compare with permutation nulls / shuffled versions only as needed.
