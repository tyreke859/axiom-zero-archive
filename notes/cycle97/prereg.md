# Cycle 97 pre-registration (written 2026-12-10 7:50 PM PST [box clock showed 03:50 AM UTC], before any sunspot-group pair count was computed)

Data: RGO/USAF-NOAA sunspot group file gYYYY.txt 1874-2016 (MSFC, https://solarscience.msfc.nasa.gov/greenwch.shtml). Columns used: date (yr, mo, day.frac), group id (cols 13-20), whole-spot corrected area (5th numeric after type), Carrington lon, lat, CMD.

Definitions:
- Emergence = first record of a group id, with |CMD| <= 60 deg (born on visible disk; groups first seen near the east limb are rotations into view, excluded).
- Live group at an emergence = any other group id with a record on the same calendar day whose first record is earlier than the emergence's day.
- Distance = great-circle angle on the Sun between emergence and live group's same-day position.
- Null: each emergence keeps its date and latitude; CMD is redrawn uniform in [-60, 60] (Carrington lon shifted accordingly); 200 redraws per emergence (seed 9701). Expected = mean null count.
- Shells (deg): 0-3, 3-6, 6-10, 10-20, 20-40.

LS-A (cross-catalog: human-designated catalogs carry a merge-rule exclusion core, transferred from T35):
- P1: ratio obs/exp in 0-3 deg <= 0.6 (core). Fail if > 0.8. Between: inconclusive.
- P2 (nest shell, the known 'activity complex' alternative): 3-10 deg ratio >= 1.2.
- P3 (designation discriminator): within 3-6 deg, ratio around LARGE live groups (same-day area >= 300 MSH) is lower than around SMALL (< 50 MSH) by >= 0.2. Opposite sign or |diff| < 0.1 = fail.
- P4 (office change, transfer of E130/E133 1988 design): |core ratio(0-3) RGO 1874-1976 - USAF/NOAA 1977-2016| >= 0.2 supports designation; < 0.1 against.
LS-B (T35.b analogue, sympathetic cross-hemisphere emergence): for triggers = emergences whose group reaches max area >= 300 MSH, count emergences in the opposite hemisphere 1-7 d after vs 1-7 d before. Bold prediction: after/before >= 1.15 with bootstrap (over triggers) 95% CI excluding 1. Fail if CI includes 1 or ratio < 1.05.
LS-C (zeros/T35.a core+shell on time axis): in each hemisphere, gaps between consecutive emergences (days) compared with a null of the same daily emergence count redistributed with a 27-day smoothed rate (inhomogeneous Poisson, 200 sims). Bold prediction: fraction of gaps < 1 d is >= 1.2x null (clustering, opposite of EP TC). Fail if <= 1.0.

## Addendum 1 (2026-12-10 7:54 PM PST [header first written as "~8:02 PM", an estimate; corrected from file mtimes], after parsing only; no pair counts yet)
- Parsing: group id = cols 13-20 (a first whitespace-split parse misread lines; replaced by fixed-column parse, 246,132 records, 0 bad). Episodes = same id with no gap > 30 d.
- LS-C resolution fix (lesson of E125/E130): emergence times are plate/observation times (about once a day), so "gaps < 1 d" means "first seen on the same observing day". Implemented as: fraction of consecutive same-hemisphere emergence pairs on the same calendar day, vs null where each observed day's emergence count is Poisson with a 27-day centred moving-average rate (observed days only), 200 sims. Thresholds unchanged (>= 1.2 pass, <= 1.0 fail).

## Addendum 2 (2026-12-10 7:55 PM PST [header first written as "~8:10 PM", an estimate; corrected from file mtimes], after lsabc.out; follow-ups are post hoc in motivation, thresholds fixed here before running)
- F1 era check (is the RGO vs NOAA core difference an office effect or an era effect?): RGO 1874-1925 vs 1926-1976 core (0-3 deg). Office reading predicts |diff| < 0.1 within RGO (vs 0.31 across offices). If within-RGO |diff| >= 0.2, the office reading is not supported.
- F2 rounding check: fraction of NOAA-era positions that are integer degrees; re-run the RGO era with positions rounded to integer degrees. If rounding alone moves the RGO core by >= 0.15 toward NOAA, the office difference is partly a resolution artefact.
- LS-D (size-scaled core): live-group radius rg = 57.3*sqrt(2e-6*area) deg (spot area only). Ratio within 4 rg for live groups 50-300 MSH vs >= 300 MSH; prediction: |diff| < 0.15 (core scales with spot size). Fail if >= 0.25.

## Addendum 3 (2026-12-10 ~7:58 PM PST, before downloading/parsing DPD)
- H36.1 test: Debrecen Photoheliographic Data (DPD), 'g' (group) lines, 1977-2016, same emergence/live/null/shell definitions as lsabc.py (group id = DPD group label incl. any sub-letter; episode gap 30 d).
- Pass (RGO-like, office/rules reading): core 0-3 <= 0.2 AND 6-10 shell >= 1.1. NOAA-like (core >= 0.35, 3-6 <= 0.6, shell < 1.05) = fail. Caveat registered now: DPD labels groups by NOAA numbers, so a NOAA-like result is ambiguous (solar era OR DPD inheriting NOAA grouping); only an RGO-like result discriminates.
- Addendum 3 outcome: DPD not obtainable this run (files > 512 KB fetch limit; Range ignored; box curl empty reply). Truncated downloads deleted. H36.1 untested.
