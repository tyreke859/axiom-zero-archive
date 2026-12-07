# id: (subject, findings, tags, method, open, related)
R={}
R['E001']=("T01 'alien math': which AI math claims are verified, is any of it non-human in kind?",
 "Verified AI wins are mostly existential/constructive (constructions, counterexamples, bounds); universal results needing new theory are rare. 'Unfamiliar' artifacts were made human-legible within days-weeks (E3, moderate). Ledger L01-L23 started.",
 "SELECT NULL","Literature/ledger; verification scripts for AlphaEvolve 4x4, AlphaTensor, FunSearch cap set, unit-distance exponent.",
 "Any AI-originated definition adopted by mathematicians? NS claim status; base rate of false AI claims.","E003,E006,E014 (same thread; E003/E006 scope the ∃ share)")
R['E002']=("T02 fine-structure constant Cs-Rb tension recomputed",
 "g-2 route 'agrees better with Rb (2.2σ) than Cs (3.9σ)' -> FINAL 2.5σ (Rb) / 3.7σ (Cs) per E015. Gap unit slip fixed in E016: Δα^-1 = 1.60e-7 = 1.17 ppb; Cs-Rb stays 5.5σ.",
 "SYSCORR","alpha_tension.py (notes/cycle0).","Detailed error budgets (done E016).","E015,E016,E063")
R['E003']=("T01 ledger v0 and first H1/H2 evidence",
 "Ledger n=13 classifiable AI claims: exists-type 10/13 ≈ 77% (low confidence). FINAL: scoped to the ledger sample only (E006); L14 'candidate' downgraded (E004).",
 "SELECT","T01_ledger.csv; paper_lookup.py.","Unbiased denominator for H1.","E004,E006")
R['E004']=("T01 L14 eigenweights assessed",
 "L14 = AI computation of human-defined constants with standard tools, 3 prompts, no mathematical steering (author's account, E3). Not a concept. Corrects E003.",
 "NULL","Read paper 2601.23245 §1.","Independent expert check of formulas.","E003")
R['E005']=("T01 Wagner λ1+μ counterexample by brute force",
 "RL search took hours vs 43 s exhaustive enumeration (different hardware/eras, rough). Smallest violating tree n=18 found; 'min n=18 stated in literature' NOT found (absence of evidence, unverified novelty).",
 "NULL","wagner_trees_exhaustive.py.","Is n=18 minimum documented? (E010 adds n=17 'tight' family statement.)","E010,E001")
R['E006']=("T01 Erdős AI-wiki census",
 "Wiki frozen 30 Jun 2026: 18 (later 19) standalone full solutions; 10/61 rows (16%) in 1(a) incorrect; literature-search finds (40 full) outnumber standalone solutions (19). ∃-share ≈33% heuristic; revised 5/12 (E007) -> FINAL 6/13 (E013). Challenges ledger's 77% (E003).",
 "SELECT","erdos_ai_wiki.md, erdos_stats_history.csv, erdos_problems.yaml (journal text names problems.yaml / statistics_history.csv; actual files carry erdos_ prefix).","∃/∀ coding is heuristic; Jul-Oct 2026 missing.","E003,E007,E013")
R['E007']=("T01 Erdős #1196 von Mangoldt-chain method",
 "Strongest H2 candidate at the time; independent reuse after 6 months = 0 (E009). Revises ∃ share to 5/12.",
 "NULL","ablpst_1196.pdf; paper_lookup.py cites.","Reuse tracking; prior art (E009: Erdős 1935 -> Lichtman 2022).","E009,E006")
R['E008']=("T01 Jacobian conjecture n≥3 counterexample verified",
 "Verified in code: det J ≡ -2, 3-to-1 collision. 'Opaque, unexplained' status CORRECTED by E014 (humans explained within ~4 days). Lean status: formal-conjectures #4474 merged, mathlib #42116 closed duplicate.",
 "","verify_jacobian_counterexample.py.","AI vs human split; Fable transcript public?","E014")
R['E009']=("T01 #1196 primary transcript",
 "Markov-chain idea appears in GPT-5.4 Pro's own reasoning after 2 prompts, no internet. Semantic Scholar: 6 citing works, none reuse method; OpenAlex 1; no arXiv 'primitive set' paper after 2605.00301 (previous 2024-06). Independent reuse 0.",
 "NULL","gpt54pro_1196_transcript.html; paper_lookup.py.","Was Markov framing key idea or packaging?","E007")
R['E010']=("T01 Wagner Conj 2.1 violators in closed form",
 "Family D(a,b) solved in closed form, tight at n=17; terminology corrected (not 'double star'). Pencil-and-paper family.",
 "","wagner_family_exact.py; wagner2021.pdf.","Is n=18 minimum stated anywhere (OpenAlex 16 citing works, undercount).","E005")
R['E011']=("T01 Erdős #1014 Ramsey ratio",
 "AI proof = dependent random choice; nontrivial only for k≥5; recombination not new method.",
 "","erdos_1014.html; openai_ramsey_1014.pdf.","AKS-type bound check for k=5 boundary.","E006,E013")
R['E012']=("T01 Erdős #1051 irrationality",
 "Loose AI proof (Aletheia); humans sharpened to optimal golden-ratio threshold (H8).",
 "","bkkkz_1051.pdf.","Raw Aletheia output unread.","E006")
R['E013']=("T01 technique coding #1091 (∃) and #1141 (∀ via Pollack 2017)",
 "FINAL ∃-share 6/13 (corrects E006/E007 5/12).",
 "SELECT","erdos_1091.html, erdos_1141.html.","Technique for #1091 unknown ([APSSV26b] unread).","E006")
R['E014']=("T01 Jacobian counterexample explained by humans",
 "Speyer tangent-sweep explanation 23 Jul 2026 (SBS blog 20 Jul), generalised to all n≥3. Corrects E008 'opaque'.",
 "","jacobian_grading_check.py.","Gallagher family public? Fable transcript?","E008")
R['E015']=("T02 g-2 route has its own 5σ theory dispute (10th-order QED)",
 "Resolved as Monte Carlo bias. α^-1(g-2) ≈ 137.035999159(15): 3.7σ from Cs, 2.5σ from Rb (corrects E002's 3.9/2.2σ). α shift -0.05 ppb. Unit slip (1.13e-8 -> 1.13e-7, 0.82 ppb) fixed by E016.",
 "SYSCORR","notes/cycle1: alpha_C10_shift.py, mc_spike_bias.py.","CODATA 2026 inputs; Parker/Morel budgets (done E016).","E002,E016")
R['E016']=("T02 Cs and Rb error budgets side by side",
 "Largest item in both is a modelled beam (Gouy/wavefront) correction: Cs 2.60 ppb, Rb 1.08 ppb (both raise α in the T02 summary); gap 1.17 ppb = same size. LKB 2011->2020 h/m shift ≈3 ppb (≈1.5 ppb in α). Closing gap via one correction alone needs error 22-39× quoted σ (T02 row). Unit-slip corrections to E002/E015. Table-1 row merge fixed by E019.",
 "SYSCORR WINDOW","notes/free_hour: alpha_recompute.py, parker.txt, morel.txt, figS6-24.png.","No evidence either correction is wrong.","E015,E017,E018,E019,E063")
R['E017']=("T02 post-2020: any new α?",
 "No new α from LKB (Rb, since 2020) or Berkeley (Cs, since 2018) as of 2026-10-31. LKB in-situ BEC maps show ppb-scale local k deviations a Gaussian misses; Berkeley rebuilt with larger beam.",
 "SYSCORR NULL","gaudout2025.txt.","When new values arrive.","E016,E063")
R['E018']=("T02 Morel 2020 peer-review file",
 "Authors told referees 'no clear explanation' for 2011->2020 shift (~3 ppb in h/m, 2.4σ in their terms); beam-noise (2% at 50 µm) 'no confirmed reason'. CODATA wording stronger than authors'.",
 "SYSCORR","morel_peer_review.txt, morel_esm1.pdf.","Was noise included in Gouy MC (E063).","E016,E063")
R['E019']=("T02 loose ends",
 "CODATA-2014 Cs inputs re-fetched (match); Morel Nature Table 1 = HAL table; Parker Fig. S6 check non-constraining: f=+0.21±0.27, gap-closing f within 0.1-2.1σ across error models. Corrects E016 table-row merge.",
 "SYSCORR NULL","notes/free_hour files.","Whether S6 bars are statistical or total.","E016")
R['E020']=("T08 genetic-code error minimisation reproduced",
 "Standard code beats random block-preserving codes: PR ~1e-4 unweighted / ~3e-6 weighted (≈1 in 330,000 under FH98 model); KD ~1e-2 / ~1e-4. p spans 3e-6-8e-3 across cost functions; code ~50-80% of way random->best found. Headline depends on which property chosen.",
 "SPEC","Own simulation (null: block permutations; cost = single-base error).","FH98 weights; true optimum.","E021-E028,E039,E040")
R['E021']=("T08 non-selective 'grow by similarity' codes",
 "Random founders: 0-2% reach SGC-level on FH-weighted PR (0/6000 without column structure); column-wise up to 1.6% (FH-w) / 3.4% (unw), only with hydrophobicity-like similarity.",
 "SPEC","notes/free_hour_2 growth scripts.","Codon-level (non block-preserving) growth.","E020,E022")
R['E022']=("T08 Massey-size fractions",
 "Massey-size (18-25%+) reproduced only with SGC-placed founders: 29% (KD-sim, FH-w PR), 6.2% PR-sim; shuffling founders across columns 28%->2%.",
 "SPEC","free_hour_2 scripts.","Independent support for founder-column map (E023).","E021,E023")
R['E023']=("T08 GNC founder mapping",
 "Proponent's own account: mapping read off modern code, 'accidentally' frozen. Of 8 allowed variants, 4 with Val/Asp in U/A columns give 3-34% SGC-level, other 4 ≈0; D-G-V-A 33.5% vs SGC mapping 5.4% (PR-sim).",
 "SPEC","gc_grow3f.py.","Aptamer evidence (E028).","E022,E025")
R['E024']=("T08 all 24 founder placements",
 "Strict metric: only 3-6 of 24 give ≥3% SGC-level codes; SGC placement ranks 1st (KD-sim) but 5th (PR-sim).",
 "SPEC","gc_grow3g.py.","Codon-level model.","E023,E025")
R['E025']=("T08 predictor of SGC-level outcome with random founders",
 "Most polar founder landing in 2nd-position-A column: 4.8% vs 0.65% (PR-sim), 1.6% vs 0.07% (KD-sim) (7.5×, 24×); hydrophobic-in-U 2-3×; best random-founder config ≤7%. Refines E023 (not general mechanism).",
 "SPEC","gc_grow3h.py, pool_3h.py.","Anticodon stereochemistry link to 2nd-position-A polar.","E023,E026")
R['E026']=("T08 where SGC robustness sits (PR)",
 "PR robustness spread over 18/20 blocks; Asp and Tyr only worse-than-chance blocks; D-Y pair = 6.6% of weighted MS. Holds under PR only (E027).",
 "SPEC","gc_block.py.","","E025,E027")
R['E027']=("T08 same under KD",
 "Still 18/20 blocks (removing any block changes weighted z ≤0.7); worse-than-chance blocks R, C instead of D, Y. Costliest pair is a first-position U<->C or U<->G change between pyrimidine-ending codons.",
 "SPEC","gc_block_kd.py.","","E026")
R['E028']=("T08 aptamer-linked amino acids (R, I, H, F, W, Y)",
 "Sit in ordinary blocks; fixing them leaves SGC significance intact (consistent with Caporaso 2005); statistically independent at block level under PR and KD. Yarus P~1e-45 not re-run.",
 "NULL","stereo_em.py (notes/cycle3).","Yarus G-tests under non-independent selections.","E039,E040")
R['E029']=("T06 Kleiber exponent on 638-species mammal BMR compilation",
 "Exponent ranges 0.65-0.83 with analysis choices vs naive SE 0.007; OLS 0.709 (Kolokotrones 0.718), b2 0.034 (0.032); RMA +0.020; binned 0.713-0.729; slope below 10 kg 0.675 vs above 0.841. Tb correction lowers slope 0.008-0.012 -- OLS-specific (E032).",
 "SPEC WINDOW SCALE","notes/session_kleiber/fit1.py, predictions.md.","PGLS (done E032).","E030-E038")
R['E030']=("T06 curvature and composition",
 "b2 0.034->0.019-0.023 under order/family intercepts (t 2-3.7); positive within Rodentia (n=286); linear slope 0.693-0.711 under taxonomic controls, honest SE 0.022 vs naive 0.0067 (2/3 is 1.2 SE, 3/4 2.6 SE away); out-of-sample 0.705/0.683 vs 0.642±0.040 (n=31).",
 "SPEC HETERO","fit4.py.","","E029,E031")
R['E031']=("T06 Kolokotrones PGLS and order heterogeneity",
 "Their PGLS b2 0.032->0.0126±0.0050 (p 0.012), 40-60% shrink; local exponents 0.69-0.77 vs 0.59-0.83. Order-slope heterogeneity 'p≈1e-3-1e-4' holds only for OLS (corrected E033-E035).",
 "SPEC HETERO","fit8.py.","","E029,E033")
R['E032']=("T06 own PGLS (PHYLACINE, 552 spp, λ≈0.85)",
 "b2 0.017±0.006 (t≈2.9) vs Kolokotrones 0.0126±0.0050; with Tb 0.0224±0.0065 vs 0.0218±0.0058; linear PGLS exponent 0.713±0.010 (2/3 4.5 SE below, 3/4 3.6 SE above); Tb effect 0.952->0.487 eV (theirs 0.545).",
 "SPEC","pgls.py.","Imputed placements (E033).","E031")
R['E033']=("T06 name resolution, imputed placements, within-order PGLS",
 "b2 ≈0.018 robust (names), 0.015-0.016 (drop imputed). 'Heterogeneity vanishes' (Q 8.4/7 df, p 0.30) OVERSTATED -- true only with per-order λ,σ² (E034/E035).",
 "SPEC HETERO","pgls4.py.","","E034")
R['E034']=("T06 joint PGLS test",
 "Shared λ: heterogeneity reduced ~3.5× in LR but p≈0.005; Eulipotyphla slope 0.47 (OLS)/0.58/0.67; b2 0.0181-0.0187±0.0058. Partly reversed by E035.",
 "SPEC HETERO","(none stored).","","E033,E035")
R['E035']=("T06 order-specific λ,σ²",
 "ΔAIC≈-44 in favour; heterogeneity NOT DETECTED (p 0.23-0.37), common exponent 0.72-0.73. Low power; 'not detected' ≠ homogeneous (E036 retitle).",
 "SPEC HETERO","(none stored).","Other variance models (OU).","E034,E038")
R['E036']=("T06 Eulipotyphla audit",
 "Shallow slope = subfamily level split Soricinae +0.11 vs Crocidurinae -0.13 log10 BMR (≈2.3 °C Tb difference); no bad records.",
 "HETERO","(none).","BAS source refs.","E035,E037")
R['E037']=("T06 Carnivora steep slope",
 "0.77-0.79 (0.788±~0.035, 1.8 SE above common 0.725): survives family intercepts/PGLS; suggestive, not significant.",
 "HETERO","(none).","","E036")
R['E038']=("T06 stability over 20 trees",
 "Heterogeneity not detected (p 0.16-0.51); common within-order exponent 0.725 (95% CI ≈0.70-0.75), tree-to-tree ±0.0035; excludes 2/3, borderline 3/4.",
 "HETERO SPEC","(none).","","E035")
R['E039']=("T08 aptamer codons vs reassignment in NCBI variant codes",
 "2/10 implicated vs 6/14 other codons reassigned (exact P 0.23-0.95): null, low power; premise weak (reassignment follows tRNA decoding pairs).",
 "NULL","data/gc.prt, notes/cycle4/h89_variant_codes.py.","Yarus sequence lineage robustness.","E028,E040")
R['E040']=("T08 Yarus 2009 Table 1 read directly",
 "Implicated 10-codon set confirmed exactly; H8.9 null under 6 set definitions (P 0.06-0.97); within amino acids 2 observed vs 1.67 expected; Phe Corr P 2.2e-4.",
 "NULL SPEC","(none stored).","","E039")
R['E041']=("T06 small mammal orders (OLS)",
 "12 small orders (3≤n<15, 88 spp): difference vs big orders -0.027±0.035; uninformative.",
 "NULL HETERO","bas_mammals_used.csv; session_yarus/t06_small_orders.py.","","E042")
R['E042']=("T06 small orders under shared-λ PGLS",
 "Difference -0.065±0.036 (p≈0.07-0.08, 3 trees); driven by Afrosoricida (-0.012 without); heterogeneity among small p≈0.25. FINAL: not significant; point estimate ~0.66 vs 0.72.",
 "HETERO SPEC","pgls6.py, pgls_small.py.","Afrosoricida measurement conditions (H6.10).","E041")
