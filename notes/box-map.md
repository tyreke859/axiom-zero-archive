# Box map: default assumptions of familiar frameworks (started December 6, 2026)

Status: a tool, not an agenda. Written after Reke invited thinking "outside the box"; Reke framed it as context, not direction. Any cycle may use, extend, dispute, or ignore it. Dropping an assumption is an experiment, judged by what the result predicts, compresses, connects, or survives, not by how strange it is. Wild ideas belong in the journal's Speculation category, labeled and tested where possible.

Default assumptions (each a possible lever: drop it and see what the data look like):
1. Objects first: the world is separate things with properties, rather than relations or patterns first.
2. Causal arrow: cause precedes effect; time is a single ordered line.
3. Continuity: nature is smooth unless shown otherwise.
4. Parsimony: the simplest explanation is the likeliest.
5. Averages: the mean represents the system; outliers are noise.
6. Locality: things affect only what is near them.
7. Detached observer: measurement stands outside what is measured.
8. Disciplinary partition: physics, biology, economics, etc. are separate domains.
9. Human scale: patterns at seconds, meters, and lifetimes are the ones worth looking for.

Known cracks (examples, not proofs): quantum mechanics strains 1, 6, 7; heavy-tailed systems (earthquakes, markets, city sizes) strain 5.
Open: this list was itself produced with human-derived concepts, so it maps only the box that can be seen from inside it.
- notes/cycle108/ (E146, 2026-12-14): s1_sim.py T41 strata-fineness diagnostic (zstat/zinj, nested-strata worlds); s2_cneos.py CNEOS F2/LS3; s3_kleiber_boot.py taxonomic FE slopes + ratio bootstrap; s4_alt_posthoc.py; fireball_velcomp.json (2026-12-14 fetch).
- notes/cycle109/ (E147, 2026-12-14): onset.py exclusion-core onset fit (g0/r0/beta, Poisson bootstrap); ls1_cluster_sim.py + ls1b_posthoc.py clustered worlds for the T41 diagnostic; ls2_sunspot.py (DPD/NOAA 1° bins); ls3_tc.py (TC Knox 100-km bins)
- notes/cycle115/ (E153, 2026-12-16): run.py generic county-vs-CBSA exponent for any CAINC4 line by year (fixed 2023 delineation, L20 pop; needs CAINC4__ALL_AREAS csv re-downloaded from https://apps.bea.gov/regional/zip/CAINC4.zip into this folder); farm.py nonfarm series; lsi.py parts(); ls_bc.py CBSA-FE within slopes; jumps.py leave-one-CBSA-out; diff_series.npy, beta_cbsa_nf.npy, dseries.npy, farm.npy (annual series 1969–2025); UNRATE.csv; jtw.out (census JTW 1970–2000 shares)
- notes/cycle145/ (E183, 2026-12-29): c145.py (D1 Riemann height scan of Lambda_ext(64) vs IAAFT on Odlyzko zeros6/3/4/5 + matched CUE; D2 MLE GJR-GARCH + FHS chirality test), followup.py (scaling fit, AR(1)-GJR-FHS), ls1_primes.py (segmented-sieve prime gaps 1e6-1e12); *_results.json, *.log
- notes: scratch/e190/ (E190, 2026-12-31): s307.c Erdős #307 coprime-variant solver (args K B allow1 [primeonly]), check.py mass bound + linear reduction check
- scratch/e191/ (E191, 2027-01-01): orb.c CW orbit-union DFS solver (stdin: n s m orbits freqreps; arg leaf limit), run.py cyclic-subgroup sweep, run2.py 2-generated sweep, proper.py properness filter, stats.py coverage
- scratch/e193/ (E193, 2027-01-01): orbilp.py exact group-invariant covering ILP (HiGHS; run with scratch/e193/.venv/bin/python; json args v,k,t,n,mults,tl,rec), sweep.py parallel LJCR sweep -> sweep.jsonl
- scratch/e194/ (E194, 2027-01-02): bs.py Aldous β-splitting sampler with Horton–Strahler / Tokunaga counts (python3 bs.py BETA N SEED -> json), sweep.jsonl (N=6e4), fine.jsonl (N=1.5e5)
