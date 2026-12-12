# Cycle 100 pre-registration (written before any count in this cycle; time appended by shell, TZ=America/Los_Angeles)

F (full follow-up of the E137 hail finding = registered H37.1): SPC wind catalog 1955-2025_wind.csv.zip, same engine as cycle99/s5_hail.py
 (groups = same date + state + county f1; tz 3/9 only; exact within-group time-permutation expectation; core d<16 km & |dt|<15 min; control d<16 km & 15<=|dt|<30).
 PASS: core/ctl <= 0.35 pooled over 1985–1988 AND >= 0.85 pooled over 1980–1983 AND >= 0.85 pooled over 1997–2000.
 FAIL: 1985–1988 core/ctl >= 0.7. Else inconclusive.
 Check (E137 self-eval gap): per-year share of hail AND wind times on multiples of 5 min and on full hours, 1980–2000 (time-rounding alternative).

LS1 (H37.2, bold): hail core onset staggered by state. For each state with >= 15 expected core pairs in 1983–1992 combined, onset = first year (1983–1992) whose core/ctl (pooled over that year and the next) < 0.5.
 PASS: at least one such state has onset >= 1987 while the national onset is 1985. FAIL: all qualifying states have onset in 1985–1986 (single national switch). Inconclusive if < 3 states qualify.

LS2 (bold, cross-domain, documented machine rule): USGS ComCat / PDL associator merges solutions "within 16 seconds and ~100 km" (https://usgs.github.io/pdl/indexer.html; DefaultAssociator.java TIME_DIFF 16 s, LOCATION 100 km).
 Prediction: the published global catalog carries a designation core at that scale.
 Data: ComCat M>=4.5 worldwide 2000-01-01 to 2025-12-31 (yearly fdsnws queries).
 Statistic: R(dbin) = N(0<=dt<16 s, dbin) / N(16<=dt<32 s, dbin), ordered pairs, epicentral distance.
 PASS: R(<100 km) <= 0.5 * R(100–200 km). FAIL: R(<100 km) >= 0.9 * R(100–200 km). Else inconclusive. (Physics — Omori + spatial clustering — and coda masking predict R(<100) >= R(100–200).)
 Control P2: ComCat southern California net=ci only, M>=2.5, 2000–2025 (single network; PDL does not merge two events from the same source):
 predict NO edge: R(<100) >= 0.8 * R(100–200). If P2 also shows depletion the core is not specifically from the cross-network rule.
written: Fri Dec 11 19:52:41 PST 2026

## Addendum 1 (written after LS2 results on 2000–2025 and post hoc s3/s4 inspection; before any 1975–1999 data were downloaded)
Post hoc observation motivating it: in 2000–2025 M>=4.5, 28 of 43 pairs at 100–200 km with dt<8 s are cross-network pairs of near-equal magnitude (apparent duplicates that the 100 km association radius did not merge).
H38.1 (held-out test, 1975-01-01 to 1999-12-31, M>=4.5 global, same pair engine s2_comcat.py):
 (a) cross-network ordered pairs (net differs) with dt<8 s: count at 100–200 km >= 2 x count at 50–100 km;
 (b) same-network pairs with dt<8 s: count at 100–200 km <= 1.0 x count at 50–100 km;
 (c) among cross-network dt<8 s pairs at 100–200 km, share with |dmag|<=0.2 >= 0.6.
 PASS if (a) and (c) hold. FAIL if (a) fails (count ratio < 1.0) or fewer than 5 cross-network pairs at 100–200 km (then: untestable, record as such). Else inconclusive. (b) reported separately.
addendum written: Fri Dec 11 19:56:18 PST 2026

## Addendum 2 (written before computing; motivated post hoc by s3.out: near pairs with dt<8 s have larger-event M>=6 share 0.23 vs 0.05 at 16–64 s)
LS3 (bold): near-simultaneous same-network pairs (<100 km) are partly big ruptures split into catalogued sub-events, not a uniform resolution limit.
 Statistic per class of the larger magnitude in the pair (Mbig <5.5, 5.5–6.49, >=6.5): Q = N(0<=dt<8) / (N(16<=dt<32)/2)  (per-8-s rate ratio), same-network pairs, d<100 km.
 PASS: Q(Mbig>=6.5) >= 1.0 AND Q(Mbig<5.5) <= 0.5, in BOTH 2000–2025 and 1975–1999. FAIL: Q(>=6.5) < Q(<5.5) in either set, or Q(>=6.5) < 0.5 in both. Else inconclusive.
addendum 2 written: Fri Dec 11 19:57:30 PST 2026
