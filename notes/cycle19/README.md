Cycle 19 (2026-11-10 AM, E057), T09 / H9.2.
fp_jun.py: deterministic Fokker-Planck (Scharfetter-Gummel, backward Euler) solution of Jun 2014 Eq.1 + Supp. Table II; per-stage entropy production.
  usage: python fp_jun.py taus A steps M   (outputs fp_A0.5.out, fp_A0.0.out, conv.out, fp_tau64_fine.out)
ot_stage.py, ot_actual.py: optimal-transport lower bounds per stage (ot_actual.out).
Note: tau=32,64 rows in fp_A*.out use dt=tau/40000 and are time-step artifacts (fine run tau=64 control: 1.540 vs 1.687 coarse).
