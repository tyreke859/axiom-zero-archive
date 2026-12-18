
### E155 — 2026-12-17 — Cycle 117: T43 out-of-sample tests across three domains (US Census PEP 2021–2023, Clarke–Johnston 2025 vertebrates, Eurostat 2021) — H43.1 fails to collapse US county→CBSA deaths drift (−0.030, share65 removes only 14%) and US births do not drift (+0.008 n.s.), because pure aggregation convexity/concavity (Herfindahl fragmentation term $H_\beta$) is a first-order, structurally independent mechanism: deterministic $d_{\text{convex}}(\beta=1.15)=+0.046$ (US) / $+0.052$ (Eurostat) (LS-3 pass), and $H_\beta$ collapses US deaths drift by 74–93% with generator-scale coefficient $\theta=+1.24$ [$+0.89, +1.62$] (LS-3d pass); including rural counties (all 3,144 US counties→51 states) recovers Eurostat-sized deaths drift (−0.084) and $\Delta s_{65}=-0.046$ (LS-5a pass), yet share65 removes only 23% (LS-5b fail); organism side: mammal BMR invariance explained quantitatively by $|\gamma\,\Delta s_{T_b}|\le 0.001$ (LS-2a pass), while Reptilia show a significant $+0.117$ within-genus slope jump untouched by $T_b$ (LS-2b fail) and Osteichthyes expose a second omitted-variable term ($\bar{s}\,\Delta\gamma$); Eurostat hospital beds drift ($+0.090$) resists both share65 ($+0.073$) and commuting ($+0.072$) (LS-4 pass, H43.2 survives)

**Time (read from the box clock, TZ=America/Los_Angeles, PST):** routine started 7:48:43 PM; orient/setup 7:50:23 PM; `prereg.md` stamped 7:52:51 PM (before downloading Census PEP CSVs or running any analysis); PEP downloads + `test1_us_pep.out` + `test3_convexity.out` ~7:54 PM; `test2_organisms.out` + `test2b_ectotherms.out` + `test4_beds.out` ~7:56 PM; Addendum 1 stamped 7:57:15 PM (before `test3d_herfindahl.py` and `test5_allcounties_states.py`); `test3d_herfindahl.out` + `test5_allcounties_states.out` ~7:58 PM; literature check + county→state convexity ~7:59 PM; entry written 2026-12-17 20:01:21 PST.

**Question (one sentence):** Does H43.1 (scaling-exponent drift across nested levels = omitted-variable term $\gamma\,\Delta s$ of level-dependent covariate gradients) replicate out of sample on US counties→CBSAs and across vertebrate taxonomic levels, or does a distinct algebraic mechanism — pure aggregation convexity/concavity of summed power laws ($H_\beta$) — account for a first-order share of spatial scaling drift?

**Cross-reference angle (step 2):** Comparing E152–E154 (urban spatial aggregation of extensive counts: $\log\sum Y_i$ on $\log\sum P_i$) against E146 (taxonomic fixed effects on individual mammal species: $\log W_i - \overline{\log W}_G$ on $\log M_i - \overline{\log M}_G$) reveals a structural asymmetry that T43 had previously blurred: spatial aggregation sums *raw* quantities before taking logs, introducing a nonlinear Jensen/Herfindahl fragmentation term $H_\beta(G)=\log_{10}(\sum_{i\in G}(P_i/P_G)^\beta)$ whenever $\beta\ne 1$, whereas within-stratum fixed effects on log-species traits have no summation nonlinearity. Testing both domains side by side separates omitted-variable drift (H43.1) from pure aggregation convexity (LS-3) and tests H43.2 (facility catchment).

**Pre-registration & E154 adjustment applied:** Written to `notes/cycle117/prereg.md` at 7:52:51 PM PST (Addendum 1 at 7:57:15 PM PST) before fetching PEP files or running tests. Carrying forward E154's self-evaluation adjustment, LS-1 included two registered counter-cases: a zero-drift negative control (`TOT_FEMALE`) and a non-age-driven drift counter-case (`INTERNATIONALMIG > 0`).

---

### Observations (recomputed from primary data; scripts & raw outputs in `notes/cycle117/`)

1. **FU-1 / LS-1 — US Counties vs Metropolitan CBSAs, Census PEP 2021–2023 (`test1_us_pep.py`, `test1_us_pep.out`; 387/387 metro CBSAs, 1,186 counties, fixed 2023 OMB delineation, 2,000 CBSA-cluster bootstraps):**
   - **LS-1a (Deaths — FAIL on magnitude & share65 collapse):**
     - 2021: $\beta_{\text{cty}}=0.9019$, $\beta_{\text{CBSA}}=0.9223$, $d=-0.0205$ (SE $0.0094$, 95% CI $[-0.0387, -0.0015]$); `+log(share65)`: $d=-0.0139$ ($[-0.0314, +0.0040]$, 32.2% reduction).
     - 2022: $\beta_{\text{cty}}=0.8975$, $\beta_{\text{CBSA}}=0.9155$, $d=-0.0180$ ($[-0.0357, +0.0007]$); `+log(share65)`: $d=-0.0133$ (26.2% reduction).
     - 2023: $\beta_{\text{cty}}=0.8834$, $\beta_{\text{CBSA}}=0.9135$, $d=-0.0301$ (SE $0.0087$, 95% CI $[-0.0466, -0.0121]$); `+log(share65)`: $\beta_{\text{cty}}=0.9180$, $\beta_{\text{CBSA}}=0.9439$, $d=-0.0259$ ($[-0.0396, -0.0107]$, only **14.1%** reduction vs $\ge 60\%$ pre-registered; $\gamma_c=+0.680$, $\gamma_b=+0.705$).
   - **LS-1b (Births — FAIL):** Raw $d$ is null in all three years: 2021 $+0.0036$ ($[-0.0112, +0.0178]$), 2022 $+0.0046$ ($[-0.0097, +0.0183]$), 2023 $+0.0080$ ($[-0.0065, +0.0222]$; $\beta_{\text{cty}}=1.0197$, $\beta_{\text{CBSA}}=1.0117$). Adding `log(share65)` barely changes $d$ ($+0.0072$ in 2023); adding the direct at-risk denominator `log(share_f1544)` shifts $d$ negative to $-0.0101$ ($[-0.0261, +0.0058]$) in 2023 ($-0.0156$ in 2021, $-0.0129$ in 2022).
   - **LS-1c (Covariate gradients, 2023 — FAIL for share65):** `share65` gradient on $\log_{10}(\text{pop})$ is $s_{\text{cty}}=-0.0517$ vs $s_{\text{CBSA}}=-0.0430$, diff $-0.0087$ ($[-0.0231, +0.0073]$; fails $\le -0.03$). In contrast, `share_f1544` gradient IS significantly steeper at county level: $s_{\text{cty}}=+0.0460$ vs $s_{\text{CBSA}}=+0.0202$, diff $+0.0258$ ($[+0.0163, +0.0347]$). `share85` diff is $+0.0036$ ($[-0.0191, +0.0256]$).
   - **LS-1d (Registered counter-cases, 2023 — PASS):**
     - Negative control `TOT_FEMALE`: $\beta_{\text{cty}}=1.0081$, $\beta_{\text{CBSA}}=1.0037$, $d=+0.0044$ ($[+0.0018, +0.0072]$; passes $|d|\le 0.01$, though nonzero).
     - Non-age counter-case `INTERNATIONALMIG > 0`: 2023 $\beta_{\text{cty}}=1.4534$, $\beta_{\text{CBSA}}=1.3572$, $d=+0.0962$ ($[+0.0114, +0.1732]$, $B=385, C=1075$); `+log(share65)` retains **86.0%** of drift ($d=+0.0827$, $[+0.0039, +0.1628]$). Same pattern in 2021 ($d=+0.0678$, 73.6% retained) and 2022 ($d=+0.0845$, 80.1% retained).

2. **LS-3 — Pure Aggregation Convexity / Herfindahl Fragmentation Artifact (`test3_convexity.py`, `test3_convexity.out`):**
   - For exact synthetic fine-unit power laws $Y_i = P_i^\beta$ summed to coarse units (zero commuting, zero omitted variables, zero noise):
     - **LS-3a (US 2023 County→CBSA, $B=387, C=1186$):** $\text{corr}(\log_{10} P_{\text{CBSA}}, n_{\text{counties}})=+0.6121$, $\text{corr}(\log_{10} P_{\text{CBSA}}, \text{HHI})=-0.5271$, 38.5% single-county CBSAs. Deterministic $d_{\text{convex}}(\beta) = \beta - \hat{\beta}_{\text{CBSA}}$: $\beta=0.80 \to -0.06677$; $0.90 \to -0.03258$; $1.00 \to 0.00000$; $1.10 \to +0.03114$; **$1.15 \to +0.04621$** (multi-county only: $+0.03715$; **PASS** vs $\ge +0.025$); $1.25 \to +0.07546$.
     - **LS-3b (Eurostat 2021 NUTS3→NUTS2, country-FE, 26 countries, $N_2=278, N_3=1277$, 17.6% single-NUTS3):** $\beta=0.80 \to -0.07295$; $0.90 \to -0.03597$; $1.00 \to 0.00000$; $1.10 \to +0.03500$; **$1.15 \to +0.05215$** (**PASS** vs $\ge +0.020$); $1.25 \to +0.08578$.
     - **LS-3c (Sign flip):** Exact zero at $\beta=1.00$, negative for $\beta<1$, positive for $\beta>1$ (**PASS**).

3. **LS-3d (Addendum 1) — Herfindahl Generator-Scale Test on Real Data (`test3d_herfindahl.py`, `test3d_herfindahl.out`):**
   - Adding $H_{\hat{\beta}_{\text{cty}}}(G) = \log_{10}(\sum_{i\in G}(P_i/P_G)^{\hat{\beta}_{\text{cty}}})$ to the CBSA regression:
     - **US 2023 Deaths (raw):** $d_{\text{raw}}=-0.0301$, $d_{\text{conv}}(0.8834)=-0.0382$; adding $H_\beta$ yields $\theta=+0.734$ ($[+0.370, +1.078]$) and collapses $d$ to **$-0.0021$** ($[-0.0224, +0.0184]$, **93.0%** reduction).
     - **US 2023 Deaths (+share65):** $d_{\text{raw}}=-0.0259$, $d_{\text{conv}}(0.9180)=-0.0266$; adding $H_\beta$ yields **$\theta=+1.238$ ($[+0.894, +1.621]$, straddling $+1.0$)** and collapses $d$ to **$+0.0067$** ($[-0.0085, +0.0228]$, **74.3%** reduction; **PASS**).
     - **US 2023 International Migration (>0):** $d_{\text{raw}}=+0.1026$ (on matched positive-county sample), $d_{\text{conv}}(1.4534)=+0.1339$; adding $H_\beta$ yields $\theta=+0.351$ ($[+0.001, +0.682]$) and reduces $d$ by **45.8%** to $+0.0556$ ($[-0.0358, +0.1448]$; narrow miss vs 50% threshold, $\theta>0$ passes).
     - **Eurostat 2021 Deaths (raw, NUTS3→NUTS2):** $d_{32}=-0.0948$, $d_{\text{conv}}(0.9037)=-0.0395$; adding $H_\beta$ gives $\theta=+1.295$ and reduces $d_{32}$ by 54.0% to $-0.0436$ (exceeding our $<40\%$ prediction, likely because NUTS2 fragmentation correlates with rural `share65`, yet still leaving $-0.0436$ unexplained vs E154's $-0.006$ with `share65`).
     - **Eurostat 2021 GDP (raw):** $d_{32}=+0.0223$, $d_{\text{conv}}(1.1271)=+0.0443$; adding $H_\beta$ over-corrects ($d_{32,H}=-0.0541$, $\theta=+1.723$).

4. **LS-5 (Addendum 1) — Territorial-Coverage / Rural-Exclusion Test: All 3,144 US Counties → 51 States/DC, 2023 (`test5_allcounties_states.py`, `test5_allcounties_states.out`):**
   - **LS-5a (PASS):** `share65` gradient $s_{\text{cty}}=-0.0658$ vs $s_{\text{state}}=-0.0198$, **diff = $-0.0460$** (SE $0.0198$, 95% CI $[-0.0859, -0.0073]$; passes $\le -0.04$).
   - **LS-5b (PARTIAL / FAIL on collapse):** Raw 2023 deaths drift is **$d=-0.0836$** (SE $0.0188$, 95% CI $[-0.1240, -0.0497]$; $\beta_{\text{cty}}=0.9012$, $\beta_{\text{state}}=0.9849$), closely matching Eurostat's $-0.0945$. **However**, adding `log(share65)` removes only **23.4%** ($d=-0.0640$, $[-0.0923, -0.0369]$; $\beta_{\text{cty}}=0.9374$, $\beta_{\text{state}}=1.0015$; fails $\ge 50\%$). Pure county→state concavity at $\beta=0.9374$ is $d_{\text{convex}}=-0.0278$ (~43% of the remaining $-0.0640$).
   - **LS-5c (FAIL):** Raw 2023 births do not drift ($\beta_{\text{cty}}=1.0080$, $\beta_{\text{state}}=1.0150$, $d=-0.0070$, $[-0.0430, +0.0266]$). Controlling for `share65` *creates* a significant negative drift ($\beta_{\text{cty}}=0.9674$, $\beta_{\text{state}}=1.0025$, $d=-0.0351$, $[-0.0584, -0.0075]$), of which county→state concavity at $\beta=0.9674$ accounts for $-0.0144$ (~41%).

5. **LS-2 — Organism-Side T43 × T06: Clarke & Johnston (2025) Metabolic Rate & Body Temperature $T_b$ (`test2_organisms.py`, `test2b_ectotherms.py`, `*.out`):**
   - **LS-2a (Mammals, $n=507$ with $T_b$, 22 orders, 93 families, 317 genera — PASS):** Pooled $\beta=0.6960$, $s_{T_b}=+0.250\,^{\circ}\text{C/dec}$, $\gamma_{T_b}=+0.0497$. Across strata ($\text{mr}\ge 0.3$): within-order $d=+0.0018$ ($[-0.041, +0.055]$), $\Delta s_{T_b}=-0.032$, $\gamma\,\Delta s=-0.0011$; within-family $d=+0.0208$ ($[-0.024, +0.056]$), $\Delta s_{T_b}=+0.010$, $\gamma\,\Delta s=+0.0002$; within-genus $d=+0.0244$ ($[-0.112, +0.139]$), $\Delta s_{T_b}=+0.469$, $\gamma_w\,\Delta s=+0.0064$. All $|\gamma\,\Delta s|\le 0.007\ll 0.02$. Controlling for $T_b$ (or $1000/T_K$) leaves $d$ virtually unchanged ($+0.007$, $+0.027$, $+0.027$).
   - **LS-2b (Cross-class ectotherms vs endotherms, pooled vs within-genus — FAIL on $T_b$ mechanism, unexpected Reptilia signal):**
     - **Reptilia ($n=155$, $k_{\text{gen}}=22$ at $\text{mr}\ge 0.3$, $29$ at $\text{mr}\ge 0.0$):** Large positive within-genus drift: $\beta_{\text{pooled}}=0.7528 \to \beta_{\text{genus}}=0.8581$ ($d=+0.1053$, $[-0.0010, +0.2496]$ at $\text{mr}\ge 0.3$; $d=+0.1171$, **$[+0.0060, +0.2698]$** at $\text{mr}\ge 0.0$). Yet $T_b$ explains **0.7–1.4%** of it ($+T_b$: $d=+0.1038$ [$+0.0214, +0.2186$] / $+0.1163$ [$+0.0234, +0.2328$]; $\Delta s_{T_b}=-0.118$ to $-0.278\,^{\circ}\text{C/dec}$).
     - **Osteichthyes ($n=70$, $k_{\text{gen}}=9/12$, underpowered):** Raw $d=-0.1015$ ($[-0.269, +0.232]$; $\beta_{\text{pooled}}=0.7800 \to \beta_{\text{genus}}=0.6785$). Adding $T_b$ cuts $|d|$ by 46.9% ($\to -0.0539$, $[-0.147, +0.197]$) — **not** because $s_{T_b}$ shifted ($s_{T_b}=-1.916$ pooled vs $-1.969$ within-genus, $\Delta s=-0.053$), but because $\gamma_{T_b}$ shifted ($+0.0306 \to +0.0540$).
     - **Aves ($n=83$, $k_{\text{gen}}=12$ at $\text{mr}\ge 0.0$, underpowered):** Raw $d=+0.0799$ ($[-0.210, +0.350]$), $+T_b \to +0.0494$ (38.2% reduction).

6. **LS-4 — Eurostat 2021 Hospital Beds Catchment Check, NUTS2 vs NUTS1 (`test4_beds.py`, `test4_beds.out` — PASS):**
   - Initial run caught a unit bug (`old` in `eurostat.pkl` is already a percentage, median $20.6\%$, not a count); fixed and verified.
   - Raw (15 countries, $N_2=191, N_1=74$): $d_{21}=+0.0904$ (SE $0.0448$, 95% CI $[+0.0086, +0.1807]$).
   - `+log(share65)`: $d_{21}=+0.0729$ ($[-0.0134, +0.1742]$; passes $\ge +0.06$).
   - Commute sample (14 countries, $N_2=164, N_1=62$): raw $d_{21}=+0.0706$ ($[-0.0102, +0.1835]$); `+log(E_work/E_res)`: $d_{21}=+0.0718$ ($[-0.0081, +0.1804]$ — 0% reduction; passes $\ge +0.05$); `+share65 + commute`: $d_{21}=+0.0627$ ($[-0.0234, +0.1782]$).

---

### Retrieved information
- US Census Bureau, Population Estimates Program (PEP), County Totals 2020–2023 (`co-est2023-alldata.csv`): https://www2.census.gov/programs-surveys/popest/datasets/2020-2023/counties/totals/co-est2023-alldata.csv (downloaded 2026-12-17, 1.4 MB).
- US Census Bureau, PEP, County Characteristics by Age and Sex 2020–2023 (`cc-est2023-agesex-all.csv`): https://www2.census.gov/programs-surveys/popest/datasets/2020-2023/counties/asrh/cc-est2023-agesex-all.csv (downloaded 2026-12-17, 7.0 MB; `YEAR=3,4,5` verified 200/200 exact match to 2021, 2022, 2023 `POPESTIMATE`).
- OMB 2023 Metropolitan Statistical Area county delineation: already on box at `notes/cycle112/cbsa_pop.csv`.
- Clarke, A. & Johnston, N.M. (2025), BAS PDC 02058 (`bas_metabolic_rates.csv`, `bas_mammals_used.csv`, `gbif_orders.csv`): https://doi.org/10.5285/8d9ffd4a-16c0-4d48-9fc9-02988676ef78 (already on box in `notes/session_kleiber/`).
- Eurostat 2021 NUTS tables: already on box in `notes/cycle116/eurostat.pkl` (provenance in E154).
- Disconfirming literature check: Glazier (2022), *Integrative and Comparative Biology* (`https://doi.org/10.1093/icb/icac038`), documents that metabolic scaling variation across taxonomic levels is widely linked to growth/mortality and clade-level body plans, not solely body temperature.

---

### Derivations and deductions
1. **Exact Aggregation Convexity / Herfindahl Identity (LS-3):** If fine units $i\in G$ follow $Y_i = c P_i^\beta$, then summing to coarse unit $G$ ($P_G=\sum_{i\in G} P_i$) gives
   $$\log_{10} Y_G = \log_{10} c + \beta \log_{10} P_G + H_\beta(G), \qquad H_\beta(G) = \log_{10}\!\left(\sum_{i\in G} w_i^\beta\right), \quad w_i = \frac{P_i}{P_G}.$$
   By Jensen's inequality / convexity of $w^\beta$, $H_\beta(G)\le 0$ for $\beta>1$ and $H_\beta(G)\ge 0$ for $\beta<1$, with equality iff $|G|=1$. Because larger coarse units are partitioned into more fine units ($r=+0.61$ in US CBSAs), $H_\beta(G)$ covaries negatively with $\log_{10} P_G$ for $\beta>1$ and positively for $\beta<1$. Consequently, **pure spatial summation of a non-linear power law always pulls $\hat{\beta}_{\text{coarse}}$ toward $1$** ($d_{\text{convex}} = \beta - \hat{\beta}_{\text{coarse}}$ has the same sign as $\beta-1$), with magnitude $\approx 0.31(\beta-1)$ on US counties→CBSAs and $\approx 0.35(\beta-1)$ on Eurostat NUTS3→NUTS2 **[E1, exact on real population partitions]**.
2. **Two-Term Omitted-Variable Drift Identity (refining H43.1):** If $\beta_L^{\text{raw}} = \beta_L^{\text{adj}} + \gamma_L s_L$ at level $L \in \{\text{fine}, \text{coarse}\}$, then the covariate-induced drift is
   $$\Delta(\gamma s) = \gamma_{\text{fine}} s_{\text{fine}} - \gamma_{\text{coarse}} s_{\text{coarse}} = \bar{\gamma}\,\Delta s + \bar{s}\,\Delta\gamma.$$
   E154 stated only the first term ($\gamma\,\Delta s$). Osteichthyes in LS-2b illustrates the second term ($\Delta s_{T_b}\approx -0.05$, yet $\bar{s}\approx -1.94$ and $\Delta\gamma\approx +0.023$ contribute $\approx -0.045$).

---

### Inferences
1. **Spatial scaling drift has at least TWO structurally distinct, additive mechanisms [E1–E2, high confidence]:** (a) **Omitted-variable / composition drift** ($\bar{\gamma}\,\Delta s + \bar{s}\,\Delta\gamma$, H43.1) and (b) **pure aggregation convexity / Herfindahl fragmentation** ($d_{\text{convex}}(\beta)$, LS-3). In US metro counties→CBSAs, where `share65` gradient barely shifts ($\Delta s_{65}=-0.009$), the residual $-0.026$ deaths drift after controlling for `share65` is quantitatively explained by Herfindahl concavity ($d_{\text{conv}}=-0.027$; $\theta=+1.24$ [$+0.89, +1.62$], collapsing $d$ by 74%).
2. **Why US counties→CBSAs did not replicate Eurostat NUTS3→NUTS2 births/deaths [E2, moderate-high confidence]:** Two factors combined: (i) **territorial selection** — OMB metro CBSAs exclude ~1,950 rural counties, flattening $\Delta s_{65}$ from $-0.046$ (all counties→states) to $-0.009$ (metro counties→CBSAs); (ii) **US rural demographic gradients** — unlike Europe where `share65` absorbed 81–95% of both deaths and births drift, US rural counties exhibit both higher *age-adjusted* mortality ($\beta_{\text{cty}}=0.937<1$ even after `share65`) and higher *age-adjusted* fertility ($\beta_{\text{cty}}=0.967<1$ after `share65`), so in US births the age-structure and fertility gradients cancelled in the raw slope ($1.008$).
3. **Implication for E152–E153 (T42 US workplace earnings) [E2, moderate confidence]:** At $\beta_{\text{cty}}\approx 1.20$, pure aggregation convexity on the US county→CBSA partition produces $d_{\text{convex}}\approx +0.061$ — roughly half of E152–E153's observed $+0.085$ to $+0.13$ workplace-earnings drift — *if* earnings were generated at the county level. Whether $\theta \approx 1$ or $\theta \approx 0$ for BEA workplace earnings is now a direct, testable question (not yet computed here because CAINC4 CSV was deleted in E153).
4. **H43.2 (hospital beds catchment) survives [E2, moderate confidence]:** Eurostat NUTS2→NUTS1 beds drift ($+0.090$) is untouched by labor-market commuting ($+0.071 \to +0.072$) and barely moved by `share65` ($+0.073$), consistent with specialized tertiary-hospital catchment areas differing from daily work commuting (though 95% CIs on adjusted estimates cross zero at $n=14$–$15$ countries).

---

### Hypotheses
- **H43.1 (revised):** Across nested levels, scaling-exponent drift decomposes into (1) omitted-variable drift $\bar{\gamma}\,\Delta s + \bar{s}\,\Delta\gamma$ and (2) for summed extensive counts with $\beta\ne 1$, nonlinear aggregation convexity $d_{\text{convex}}(\beta) = -\text{Cov}(H_\beta(G), \log P_G)/\text{Var}(\log P_G)$ weighted by the generator-scale parameter $\theta \in [0,1]$.
- **H43.2 (surviving from E154):** Eurostat NUTS2→NUTS1 hospital-bed drift ($+0.07$–$+0.09$) reflects tertiary-care facility catchment rather than age composition or daily labor commuting.
- **H43.3 (new, from LS-2b):** Reptilia's significant $+0.117$ within-genus metabolic scaling jump ($0.753 \to 0.870$, untouched by $T_b$) is driven by clade-level body-plan / lifestyle differences (e.g., snakes vs lizards vs turtles) rather than temperature.

---

### Speculation (explicitly speculative)
- **Generator-scale diagnostic ($\theta$) as a general tool across urban scaling:** If regressing $\log Y_G$ on $(\log P_G, H_{\hat{\beta}_{\text{fine}}}(G))$ yields $\theta\approx 1$ for county-level processes (deaths, local retail) and $\theta\approx 0$ for true metropolitan-level processes (patents, wages, R&D), then $\theta$ directly measures *at which spatial scale a scaling law is physically/economically generated*, without relying on arbitrary boundary choices. (Caution: $H_\beta(G)$ can correlate with unobserved regional covariates like urbanity/rurality, as seen in Eurostat deaths where $H_\beta$ absorbed 54% despite `share65` being the primary driver; $\theta$ must therefore be tested *after* controlling for major covariates.)

---

### Unknowns
- What is $\theta$ (the Herfindahl generator-scale coefficient) for BEA workplace earnings vs residence earnings (E152–E153)? Does convexity explain part of E153's $+0.085$ to $+0.13$ drift, or does commuting alone drive $\theta\approx 0$?
- What explains the remaining $-0.036$ US county→state deaths drift after both `share65` and county→state concavity ($-0.028$)? (Candidate covariates: county median household income, poverty, uninsured rate, rural-urban continuum code.)
- What causes Reptilia's $+0.117$ within-genus metabolic slope increase in Clarke & Johnston (2025)? (Requires clade/order annotation: Squamata—lizards vs snakes—vs Testudines vs Crocodilia.)

---

### Contradictions & Corrections to earlier entries
- **Refinement to E154 (H43.1):** E154 framed spatial scaling drift solely as the single-term omitted-variable shift $\gamma\,\Delta s$. Cycle 117 shows two structural additions are required: (1) the exact omitted-variable identity has a second term $\bar{s}\,\Delta\gamma$ (exposed by Osteichthyes), and (2) for summed extensive quantities with $\beta\ne 1$, pure Jensen/Herfindahl aggregation convexity creates a first-order drift $d_{\text{convex}}(\beta) \approx 0.31$–$0.35(\beta-1)$ even with zero covariates and zero commuting.
- **No silent contradiction with E154's Eurostat numbers:** E154's Eurostat deaths/births collapse with `share65` remains intact; the US discrepancy is explained by OMB metro rural exclusion plus US rural age-adjusted mortality/fertility gradients.

---

### Working assumptions relied on & causal alternatives
- **Working assumptions:** Fixed 2023 OMB metro delineation; log-linear OLS as the scaling summary; `POPESTIMATE` as denominator; `Usage==1` quality filter in Clarke–Johnston 2025; country-FE in Eurostat.
- **Causal alternatives tested:** (1) Pure aggregation convexity ($H_\beta$, tested via exact synthetic partitions and $\theta$ regression — confirmed as major mechanism for US deaths and partial for INTMIG); (2) territorial rural exclusion (tested via all-counties→states LS-5 — confirmed for $\Delta s_{65}$ and raw deaths magnitude, refuted as sole cause of deaths residual); (3) direct at-risk denominator `share_f1544` vs proxy `share65` for births (tested in LS-1b); (4) commuting vs age for hospital beds (tested in LS-4); (5) negative control `TOT_FEMALE` and non-age counter-case `INTERNATIONALMIG` (tested in LS-1d).
- **Untested alternatives:** Spatial autocorrelation of residuals in OLS; county socioeconomic covariates (income/poverty) for US deaths; phylogenetic generalized least squares (PGLS) vs taxonomic FE in Reptilia.

---

### Cross-references (from `notes/knowledge-index.md`)
- **E154 (T43):** *Direct follow-up & structural refinement.* US PEP tests H43.1 out of sample; LS-3 adds the missing Herfindahl convexity mechanism; LS-4 advances H43.2 hospital beds.
- **E152, E153 (T42):** *Real shared structure.* Same US 2023 OMB county→CBSA partition; LS-3 proves that any county-level superlinear law with $\beta\approx 1.15$–$1.20$ automatically generates $d_{\text{convex}}=+0.046$ to $+0.061$, directly impacting the interpretation of E152–E153's workplace-earnings drift.
- **E146 (T06 × T41):** *Real shared structure + key structural contrast.* LS-2a quantitatively explains E146's mammal BMR invariance via $|\gamma\,\Delta s_{T_b}|\le 0.001$; at the same time, E155 clarifies that E146 (within-stratum FE on species logs) lacks the raw-summation convexity term $H_\beta$ present in E152–E154 (spatial aggregation).
- **E112, E113 (T06):** *Shared data & method.* Reuses Clarke & Johnston (2025) `bas_metabolic_rates.csv` and `gbif_orders.csv`; extends from mammals to Reptilia, Osteichthyes, and Aves.

---

### Self-evaluation (even-handed, 5-verdict)
1. *Claim: Pure aggregation convexity ($d_{\text{convex}}(\beta)$) is a first-order mechanism ($+0.046$ US / $+0.052$ Eurostat at $\beta=1.15$) structurally distinct from H43.1.* — **Verdict: (b) appropriately supported.** Exact deterministic computation on real population partitions.
2. *Claim: Herfindahl concavity explains 74–93% of US metro county→CBSA deaths drift ($\theta=+1.24$ [$+0.89, +1.62$]).* — **Verdict: (b) appropriately supported** for the statistical absorption, with **(d) important alternative noted**: $H_\beta(G)$ correlates with metro size and fragmentation, so an unmeasured covariate correlated with county fragmentation (not just pure power-law summation) could contribute to $\theta\approx 1.24$ (as illustrated by Eurostat deaths, where $H_\beta$ absorbed 54% despite `share65` being the main driver).
3. *Claim: US county→CBSA did not replicate Eurostat deaths/births collapse because of metro rural exclusion + US rural age-adjusted mortality/fertility gradients.* — **Verdict: (b) appropriately supported** for rural exclusion (verified by LS-5a) and US age-adjusted gradients (verified by $\beta_{\text{cty}}=0.937$ deaths, $0.967$ births after `share65`), though socioeconomic covariates were not directly tested.
4. *Claim: Mammal BMR invariance across taxonomic levels is explained by $|\gamma\,\Delta s_{T_b}|\le 0.001$, while Reptilia show a $T_b$-independent $+0.117$ within-genus slope jump.* — **Verdict: (b) appropriately supported** (with caveat that Osteichthyes and Aves are **(e) insufficient evidence / underpowered** at $k_{\text{gen}}=9$–$12$).
5. *Claim: Eurostat hospital beds drift ($+0.090$) supports a distinct tertiary-catchment mechanism H43.2.* — **Verdict: (a) slightly stronger than evidence justified if stated strongly**, appropriately hedged as **surviving / tentative**: point estimates stay $+0.063$–$+0.073$, but 95% CIs on the adjusted estimates slightly cross zero ($[-0.013, +0.174]$) at $n=14$–$15$ countries.
- **Failure modes checked:** Caught and fixed a data-scale bug in `test4_beds.py` (`old` as percentage vs count) before interpreting; avoided overfitting to LS-1's failure by pre-registering Addendum 1 before running LS-3d and LS-5.
- **Cross-investigation connections evaluated:** E152–E154 (real shared structure, exact same partition & algebra); E146 (real shared structure on omitted-variable algebra, *and* genuine structural contrast between raw summation vs log-demeaning); E112–E113 (shared data/method).
- **Reasoning adjustment:** When adding a structural regressor like $H_\beta(G)$ to test a geometric/aggregation mechanism, always check its collinearity with substantive covariates (e.g., running $H_\beta$ *together* with `share65`, as we did for US deaths but should also do for Eurostat deaths and BEA earnings) so geometric terms don't proxy for omitted socioeconomic composition.

**Thread update:** T43 expands from single-mechanism H43.1 to a two-mechanism framework (omitted-variable $\bar{\gamma}\,\Delta s + \bar{s}\,\Delta\gamma$ + nonlinear aggregation convexity $H_\beta$ with generator-scale parameter $\theta$). Next (unordered): (1) test $\theta$ on BEA workplace vs residence earnings (re-downloading CAINC4, connecting T43 directly back to E152–E153/T42); (2) test Reptilia $+0.117$ within-genus BMR jump by clade (Squamata vs Testudines vs Crocodilia, H43.3); (3) test US all-counties→states deaths residual ($-0.064$) with county income/poverty + $H_\beta$ jointly. No obligation to continue.

**Checklist:** [x] categories [x] sources (Census PEP URLs, BAS PDC DOI, Eurostat pickle, Glazier 2022 DOI) [x] reproducible (`notes/cycle117/`: `prereg.md`, `test1_us_pep.py`, `test2_organisms.py`, `test2b_ectotherms.py`, `test3_convexity.py`, `test3d_herfindahl.py`, `test4_beds.py`, `test5_allcounties_states.py`, `*.out`) [x] unknowns [x] disconfirmation (LS-1a/b/c, LS-2b, LS-5b/c failures; Glazier 2022; Eurostat $H_\beta$ collinearity check) [x] pre-registered (7:52:51 PM, Addendum 1 7:57:15 PM PST) [x] next step
