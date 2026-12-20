# Cycle 123 Pre-registration (2026-12-19 PST)

## Follow-up 1 — H44.3 (T44 x T04 x T11/T09): Exact Discrete Renewal Transfer-Operator Eigenvalue vs. Gaussian Law
Exact transcendental equation: $(1 - q_{\text{up}}) e^{-\lambda} + q_{\text{up}} e^{(L - 1)\lambda + 2\pi i \tilde{\delta}_k} = 1$, where $\lambda = -c_{\text{exact}} + i \omega_{\text{exact}}$ and $\tilde{\delta}_k = k L - \mathrm{round}(k L)$.

- **P1a (5-adic $(6n+r)/5$, $k=53, 106, 159$, $N=2{,}000{,}000$ per $P$ across $P \in \{10, 14, 18, 22, 26, 30, 35, 40\}$):**
  - Exact eigenvalue predicts $c_{53}=0.03418$, $c_{106}=0.10782$ ($3.155\times$), $c_{159}=0.18940$ ($5.542\times$) vs. Gaussian $1 : 4.000 : 9.000$.
  - **Pass:** Phase-locked $c_k$ matches $c_{\text{exact}}$ within $\pm 3\%$ for $k=53, 106$ and $\pm 5\%$ for $k=159$ (SNR $\ge 5$ points); ratios $c_{106}/c_{53} \in [3.05, 3.26]$ and $c_{159}/c_{53} \in [5.30, 5.78]$, rejecting Gaussian $4.000, 9.000$ by $>10\sigma$.
- **P1b (2-adic $(3n+1)/2$ & $(3n-1)/2$, $k=53, 106, 159$, $N=2{,}000{,}000$ per $P$ across $P \in \{24, 36, 48, 60, 72, 90, 110\}$):**
  - Exact eigenvalue predicts $c_{53}=0.004835$, $c_{106}=0.017615$ ($3.644\times$), $c_{159}=0.035046$ ($7.249\times$) vs. Gaussian $1 : 4.000 : 9.000$.
  - **Pass:** On BOTH $3n+1$ and $3n-1$, $c_{106}/c_{53} \in [3.50, 3.79]$ and $c_{159}/c_{53} \in [6.95, 7.55]$, matching $c_{\text{exact}}$ within $\pm 4\%$ and rejecting Gaussian by $>5\sigma$.
- **P1c (3-adic $(4n\pm 1)/3$ $k=42, 84, 126$ residual resolution, $N=2{,}000{,}000$ per $P$ across $P \in \{20, 40, 60, 80, 100, 130, 160\}$):**
  - Exact eigenvalue predicts $c_{42}=0.003888$, $c_{84}=0.014765$ ($3.798\times$), $c_{126}=0.030816$ ($7.927\times$).
  - **Pass (resolving E160's 0.776 anomaly as MC noise):** $c_{42}/c_{\text{exact}} \in [0.95, 1.05]$ and $c_{84}/c_{42} \in [3.60, 4.00]$. If $c_{42}/c_{\text{exact}} \le 0.85$ at high SNR, that confirms a genuine $p$-adic tree correlation beyond the i.i.d. renewal operator.
- **P1d (Phase-drift sub-linearity):** Exact eigenvalue predicts $\omega_{\text{exact}}/\omega_{\text{gauss}} < 1$ (5-adic: $0.9415, 0.7689, 0.5179$ for $k=53, 106, 159$; 2-adic: $0.9803, 0.9234, 0.8358$). **Pass:** Measured $\omega_k$ matches $\omega_{\text{exact}}$ within $\pm 5\%$ and is strictly closer to $\omega_{\text{exact}}$ than $\omega_{\text{gauss}}$ on $k=106, 159$.

## Follow-up 2 — H39.9 (T39 x T36 x T41): CNEOS Integer-Heaped Altitude PM Excess
- **P2a (Precision-heaping fingerprint):** Fractional digit `.0` in `alt` has massive excess over 10% uniform baseline while `.1...9` are near-uniform ($\chi^2$ test on `.1...9`); check whether `alt` integer-heaping co-occurs with rounding/heaping in `lat`, `lon`, `energy`, `impact-e`, or `vel`.
- **P2b (Confounding & mechanism test — UT vs. Local Solar Time PM vs. Longitude vs. Energy/Altitude/Weekend):** Fit multivariable logistic regression `has_vel ~ alt + log10(energy) + abs(lat) + PM + cos(UT) + sin(UT) + weekend` stratified by heaped vs. non-heaped (2012.56+, and era-split 2012.56–2017.99 vs. 2018+).
  - **Pass for genuine local-solar-time PM effect in heaped subset:** Adjusted $\beta_{\text{PM}} > +0.70$ ($p < 0.01$) in heaped subset after UT/energy/lat/weekend controls, AND pooled `heaped x PM` interaction $p < 0.05$.
  - **Falsification / confound resolution:** If $\beta_{\text{PM}}$ collapses ($< +0.35$ or $p > 0.10$) once UT, longitude, energy, or altitude bins are controlled, report the exact confounder.
- **P2c (Out-of-sample check on newly added 2025–2026 CNEOS events):** Compare `fireball_live_20261219.json` against `notes/cycle102/fireball_all.json` and test H39.9 on any newly added events.

## Bold Long Shot 3 — LS-3 (T25 x T34 x T36 x T18 — H46.2): Scale-Dependent & Seasonal Time-Irreversibility Spectrum
Measure $S_{\text{inc}}(\Delta t) = P(\Delta_{\Delta t} x > 0 \mid \Delta \ne 0) - 0.5$ and $\tau_{\text{rev}}(\Delta t)$ with moving-block bootstrap ($B=2000$):
- **P3a (HadCET daily 1772–2026, deseasonalized + detrended):**
  - Lag localization: $|z(S_{\text{inc}})|$ peaks at $\Delta t = 1$–$3$ days and drops below $|z| < 2$ by $\Delta t = 15$–$30$ days.
  - Seasonal contrast: DJF vs. JJA $S_{\text{inc}}(\Delta t=1)$ differs by $|\Delta S_{\text{inc}}| > 0.008$ ($p < 0.01$).
- **P3b (Monthly geophysical oscillators — Sunspots, Niño 3.4, GISTEMP, Arctic Sea Ice):**
  - Sunspots (SILSO monthly 1749–2026): Waldmeier fast-rise / slow-fall produces $S_{\text{inc}}(\Delta t) < 0$ with $z < -3$ at $\Delta t = 6$–$24$ months.
  - Niño 3.4 (monthly, deseasonalized): test whether ENSO recharge-discharge gives $|z| > 3$ at $\Delta t = 3$–$12$ months.
  - Compare with GISTEMP monthly/annual and September Arctic sea ice (expect $|z| < 2.5$ once detrended).

## Bold Long Shot 4 — LS-4 (T15 x T35 x T38 x T25 — H46.3): Spatial Superposition Erasing of Point-Process Time-Irreversibility (Excitatory Earthquakes vs. Repulsive Tropical Cyclones)
Measure consecutive inter-event gap asymmetry $A_{\text{gap}}(R) = P(\Delta t_{i+1} > \Delta t_i \mid \Delta t_{i+1} \ne \Delta t_i) - 0.5$ inside spatial grid cells of size $R$:
- **P4a (Global earthquakes $M \ge 5.0$, 2000–2025, $R \in \{0.25^\circ, 0.5^\circ, 1^\circ, 2^\circ, 5^\circ, 10^\circ, 30^\circ, 90^\circ, \text{global}\}$):**
  - Raw catalog: $A_{\text{gap}}(R) > +0.025$ ($z > 5$) at $R = 0.5^\circ$–$1^\circ$, decays monotonically for $R \ge 2^\circ$, and falls below $+0.005$ globally.
  - Declustered (30d / 200 km): $A_{\text{gap}}(R)$ collapses to $|z| < 2.5$ at ALL scales $R$ (Omori aftershocks are the sole carrier).
- **P4b (Tropical Cyclones — HURDAT2 Atlantic 1966–2025 & NE Pacific 1971–2025, genesis times):**
  - Test $A_{\text{gap}}(R)$ at $R \in \{5^\circ, 10^\circ, 20^\circ, \text{basin}\}$ (within-season consecutive pairs only, so off-season gaps are excluded).
  - Prediction (excitatory vs. repulsive contrast): unlike Omori aftershock clustering, T35's 750-km/3-day TC genesis suppression is hard-core repulsive and **time-symmetric**: $|A_{\text{gap}}(R)| < 0.015$ and $|z| < 2.5$ at all scales $R$.
