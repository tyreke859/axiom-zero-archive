# Cycle 149 preregistration — 2026-12-30 PT

Question: Is the conserved N→C ordering arrow of proteins (E179) specific to the translated protein, or does the underlying double-stranded DNA carry a directional organization visible in other reading frames? Does the synonymous layer carry a separate conserved direction?

Reframing: drop the assumption that the annotated reading frame is the natural unit. Treat each coding DNA segment as one double-stranded object and read all six frames.

Data: seven archived CDS sets (E. coli, B. subtilis, B. thetaiotaomicron, M. jannaschii, H. volcanii, S. cerevisiae, H. sapiens), unique sequences, ≥120 codons, remove 30 codons at each end, up to 5000 per species.

Primary statistic: for 190 amino-acid pairs, A(a,b) = (N(a→b) − N(b→a)) / sqrt(N(a→b)+N(b→a)), at lags d=1, d=2–5, d=6–12. Stops excluded from pairs without shifting positions.

Predictions:
- P1: if DNA itself carries one conserved directional field, an alternative frame in one organism predicts the canonical arrow of other organisms, |r| ≥ 0.3 in most organisms.
- P2: if each frame has its own conserved arrow, the same alternative frame correlates across organisms, r ≥ 0.3.
- P3: synonymous third bases of four-fold degenerate codons carry a directional arrow conserved across domains, r ≥ 0.3.
- If none hold, the conserved arrow is confined to the annotated protein reading frame.

Controls: within-gene synonymous codon permutation; within-gene whole-codon permutation; random relabeling of amino acids for significance; local-gradient check.
