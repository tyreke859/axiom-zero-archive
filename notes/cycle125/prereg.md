# Cycle 125 Pre-Registration (E163 — 2026-12-20 PST)

## FU-1 — Full Follow-Up of H45.4 (T45 SURVIVOR from E162)
**Question:** What drives the local earthquake magnitude-increment asymmetry $S_{\text{inc}}(M) = -0.0183$ ($z = -5.40\sigma$ at $R = 0.25^\circ$, ComCat $M \ge 5.0$, 2000–2025)?
**Three rival mechanisms & pre-registered discriminating predictions:**
- **M1 (Finite-window ETAS fertility conditioning, exact i.i.d. GR, zero STAI):**
  - *P1a:* Exact i.i.d.-GR ETAS simulation ($b=1.0, \alpha=0.8, p=1.1, n=0.7$) matched to ComCat's $0.25^\circ$ cell-$N$ distribution produces $|S_{\text{inc}}(M)| < 0.004$ in high-$N$ cells ($N \ge 20$), whereas real ComCat retains $S_{\text{inc}}(M) < -0.012$ ($z < -3\sigma$) at $N \ge 20$.
- **M2 (Short-Term Aftershock Incompleteness, STAI):**
  - *P2a (lag-time profile):* Partitioning consecutive same-cell pairs at $R=0.25^\circ$ by inter-event lag $\Delta t$ ($<1$ h, $1$–$24$ h, $1$–$7$ d, $7$–$30$ d, $>30$ d): pure STAI predicts peak negative $S_{\text{inc}}(M)$ at $\Delta t < 1$ h and collapse to $|z| < 2$ for $\Delta t > 7$ days.
  - *P2b (held-out older era 1975–1999):* On held-out `old_1975-1999.csv` ($M \ge 5.0$, $R=0.25^\circ$), STAI predicts $S_{\text{inc}}(M)$ is at least as negative as 2000–2025 ($\le -0.018$).
  - *P2c (magnitude-threshold decay):* Raising $M_{\text{cut}}$ from $5.0 \to 5.5 \to 6.0 \to 6.5$ weakens $S_{\text{inc}}(M)$ toward zero at $M \ge 6.0$ (especially for $\Delta t > 1$ h).
  - *P2d (ETAS + Helmstetter-Kagan STAI simulation):* Adding $M_c(t) = \max(M_0, M_{\text{main}} - G - H \log_{10}(\Delta t_{\text{days}}))$ ($G=4.5, H=0.75$) to i.i.d.-GR ETAS reproduces both the sign, amplitude ($\sim -0.015$ to $-0.030$), and short-lag concentration of ComCat.
- **M3 (Genuine physical post-mainshock magnitude decay / non-i.i.d. GR):**
  - *P3a (post-mainshock pairs excluding $M_{\text{main}}$):* After $M_{\text{main}} \ge 6.5$ in the same $0.25^\circ$ cell, strictly subsequent pairs $(M_{k+1}, M_{k+2})$ ($k \ge 1$) at $\Delta t_{\text{from main}} > 1$ d and $M \ge 5.5$ show $S_{\text{inc}}(M) < 0$ ($z < -2.5$) under M3 vs. null ($|z| < 2$) under pure STAI.
  - *P3b (time-symmetric declustering):* Removing events with either a preceding OR following neighbor within $\Delta t_{\text{sym}}$ eliminates E162's one-sided $+8.2\sigma$ bias and yields $|z| < 2$ on background events.

## LS-1 — T45 × T04 × T44: Exact $n \mapsto -n$ 2-adic Conjugation Theorem
- *P-LS1a:* For finite-horizon $K$-step 2-adic valuation sums $V_K(n) = \sum_{j=0}^{K-1} \nu_2(T_{a,b}^j(n))$ over a full period $n \in [0, 2^{K+1}-1]$, $S_{\text{inc}}(V_K; a, -b) = -S_{\text{inc}}(V_K; a, +b)$ and $\tau_{\text{rev}}(V_K; a, -b) = -\tau_{\text{rev}}(V_K; a, +b)$ **exactly** for all $a \in \{3, 5, 7\}, b \in \{1, 5\}$.
- *P-LS1b:* On $n \in [1, 2\times 10^5]$, the $3.7\times$ amplitude mismatch from E162 ($3n-1$ vs $3n+1$) vanishes for $V_K$ (ratio $1.00 \pm 0.02$), demonstrating that E162's amplitude asymmetry came from total stopping time's absorbing boundary / divergence.

## LS-2 — T45 × T13: Syntactic Function-Word Sawtooth in Zipf Log-Rank Sequences
- *P-LS2a:* Across 40 Gutenberg novels (`notes/cycle119/pg*.txt`), raw word-sequence Zipf log-rank increments $\Delta \log r_t$ show $S_{\text{inc}}(\log r) > +0.02$ and $\text{skew}(\Delta \log r) < 0$ in $\ge 38/40$ books ($p < 10^{-10}$).
- *P-LS2b (ablation):* Removing top-50 function words reduces $|S_{\text{inc}}(\log r)|$ by $\ge 60\%$.
- *P-LS2c (Markov-1 & lag decay):* A bigram (Markov-1) surrogate reproduces $\ge 80\%$ of $S_{\text{inc}}(\log r)$, and lag-$\ell$ asymmetry decays sharply by $\ell = 5$–$10$, showing linguistic rank irreversibility is a short-range syntactic flux rather than a long-range narrative arrow.

## LS-3 — T39: CNEOS .9-km Deficit Mechanism
- *P-LS3a:* If the post-2012.56 `.9`-km deficit (5/424) is asymmetric rounding up (`.9 -> .0`), then `.0` has a compensating excess ($\ge +25$ above uniform) while `.1` is not similarly depleted.
- *P-LS3b:* Stratify by altitude band ($<30$, $30$–$45$, $>45$ km) and era (2013–2018 vs 2019–2026) to test whether the `.9` deficit is localized to a specific altitude regime or pipeline era.
