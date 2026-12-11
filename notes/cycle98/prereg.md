# Cycle 98 pre-registration (written 2026-12-11, file mtime 7:56:15 AM PST — header time first written as an estimate "~8:05" and corrected from the file mtime; written before any DPD count)

Data: Debrecen gDPD yearly group files (new host http://fenyi.solarobs.epss.hun-ren.hu/pub/DPD/data/gDPDyyyy.txt, fetched by HTTP Range chunks); MSFC g1977–g2016 (cycle97) for NOAA.
Engine: cycle97 lsabc.py run() (same-date/latitude, CMD redrawn uniform ±60°, NS=200, seed 9801), shells 0-3/3-6/6-10/10-20/20-40°.
DPD group = id string as given (NOAA number + optional letter); episode gap 30 d; emergence = first record with |LCM|<=60.
Matched days: only days present in both DPD and NOAA files are used for both catalogs.

H36.1 (registered E135): DPD (1977–2016, matched days) shows RGO-like shape: core 0–3° <= 0.25 AND 6–10° shell >= 1.10 -> PASS (office/merge-rule reading).
  FAIL (solar-era reading) if DPD core within 0.10 of NOAA matched-day core. Anything else = inconclusive.
  Note seen before counts: DPD ids carry letter suffixes (e.g. 5858m, 6156a) splitting NOAA regions — this predicts MORE close groups (shallower core), i.e. against H36.1. Registered unchanged anyway.
C1 (consistency): DPD with letter suffixes stripped (merged to NOAA number) gives core within 0.10 of NOAA matched-day core. Fails -> DPD positions/merge differ beyond numbering.

LS-2 (bold, T35/T36 catalog-fingerprint): Atlantic HURDAT2 TS-genesis Knox ratio <750 km/<3 d (cycle88 knox(), within-season time permutation) is LOWER (deeper core) in the pre-satellite era 1900–1965 than in 1966–2025 (value 5/13.5=0.37 E126). Pass if pre-satellite ratio <= 0.25; fail if >= 0.37.
LS-3 (bold, T36 nests): RGO emergences in the 6–10° shell of a live group are nest births: fraction of them lying within 5° (heliographic, Carrington coords) of a group that ended 1–60 d earlier is >= 1.3x that of emergences whose nearest live group is 20–40° away (same era). Fail if ratio < 1.1.
