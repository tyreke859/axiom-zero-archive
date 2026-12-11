# Cycle 99 pre-registration (written before any count; time from TZ=America/Los_Angeles date, appended below by shell)

Engines reused: cycle98/dpd.py analyse() (same-date/latitude null, CMD redrawn uniform ±60°, NS=200), cycle97 groups.npz (RGO/NOAA), cycle98 gDPD files.
Conditional null is the primary statistic everywhere (E136 adjustment).

H36.3 (registered E136, operationalised now): NOAA 1977–1996 core births (emergence with a live same-day group born earlier, nearest live group <3°).
  For each, take its nearest live group r. "Continuation" = (a) new group's first-day area within factor 2 of r's last-record area (areas >0; if either area 0 -> not continuation), AND (b) great-circle distance between new group's first position and r's last position < 2° (Carrington coords, no extra rotation).
  PASS: continuation fraction >= 0.50 among core births AND < 0.10 among 6–10° births (nearest live group 6–10°). FAIL: core fraction < 0.25. Else inconclusive.

H36.4 (registered E136 in words; fixed now): 1°-bins 0–20° of the same ratio. Crossing radius = lower edge of first bin with ratio >= 1.00 such that the next bin is also >= 0.95.
  Catalogs: RGO 1874–1976; NOAA 1977–1996; NOAA 1997–2016; DPD 1977–2016 (matched days). Caveat: DPD 6–10°/10–20° coarse values were seen in E136, so the DPD part is partly post hoc.
  PASS: DPD crossing >= 8° AND DPD crossing >= max(RGO, NOAA77–96) + 2° AND NOAA97–16 crossing > NOAA77–96 crossing. FAIL if DPD crossing <= max(RGO, NOAA77–96). Else inconclusive.

LS-A (bold, cross-domain audit statistic; T36 speculation "core = catalog-practice fingerprint"): SPC tornado database 1950–2023 (torn.csv), whole-track records only (sg != 2), times to UTC from tz field.
  Pair statistic: ordered pairs (A, B) same CST date, 0 < tB − tA <= 60 min, d(A end point, B start point); A end = start if end missing (elat==0).
  Null: B times permuted among tornadoes of the same date (200 perms), positions fixed. Core = d < 3 km; shell = 3–15 km.
  Windows: 1950–1972, 1973–1989, 1990–2006, 2007–2023.
  Prediction (could fail): (P1) the core ratio is < 0.7 of the shell ratio in at least one window (a designation core exists after the outbreak excess is factored out); (P2) the core/shell ratio changes between 1973–1989 and 1990–2006 by more than any other adjacent-window change (WSR-88D/damage-survey era). FAIL if core/shell >= 0.9 in all windows (no designation core). P2 judged separately.

LS-B (bold, T36): the NOAA core shift (0.56 in 1977–1996 vs 0.14 in 1997–2016) is a single abrupt step (a rule change), not a drift. Yearly-pooled 0–3° obs/exp for NOAA 1985–2008 in 2-year blocks; fit (i) one step at the best block boundary, (ii) linear trend, both by binomial-Poisson likelihood on obs given exp. PASS if step beats trend by ΔlogL >= 2 and the best step boundary is within 1993–2001. FAIL if trend beats step or ΔlogL < 0.5.

LS-C (bold, T35/T36 unification): if core depth is set by designation practice, catalogs with deeper cores should also show a lower rate of "close-in-time" designations overall. Test only within sunspots: per-catalog fraction of emergences that have ANY live group within 3° vs within 6–10° is just the ratio again — so instead: DPD vs NOAA matched days, the share of NOAA core births whose (NOAA) number appears in DPD as a lettered sub-group of the live group's number (i.e., DPD merged them). PASS if >= 50%. FAIL if < 20%.
written: Fri Dec 11 11:57:05 PST 2026

## Addendum 1 (written after LS-A results, before any hail data were read)
LS-D (bold, cleanest test of "core = designation rule"): Schaefer (SPC database paper, https://www.spc.noaa.gov/publications/schaefer/database.htm) states hail/wind reports "within any one county" must "be separated by at least 16 km or 15 minutes (Grenier and Halmstead, 1986)".
  SPC hail database 1955–2023 (1955-2023_hail.csv). Ordered pairs same date, same state+county (f1), 0 <= dt < 15 min vs 15 <= dt < 30 min; distance d < 16 km vs 16–30 km. Null: times permuted within same date+county (100 perms).
  Statistic: core = obs/exp for (d<16, dt<15); control = obs/exp for (d<16, 15<=dt<30).
  PASS: in 1995–2023, core <= 0.3 x control. FAIL: core >= 0.7 x control. Also: in years before 1986 the core/control ratio is higher than in 1995–2023 (secondary; pass if higher by >= 0.2).
addendum written: Fri Dec 11 12:00:45 PST 2026
