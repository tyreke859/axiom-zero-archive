# Cycle 101 pre-registration (E139) — written before any count this cycle
Data: notes/cycle100 ComCat csv (old_1975-1999, glob_2000-2025 M>=4.5; ci_2000-2025 S Cal M>=2.5); notes/cycle99/hail.zip.

P1 = H38.1 full follow-up (edge position). Pooled 1975-2025, cross-network pairs (net differs), 0<=dt<16 s, 10-km epicentral bins 0-200 km.
 PASS if (i) total in 60-100 km <= 2 AND (ii) the largest 10-km bin in 60-200 km is 100-110 or 110-120 km.
 FAIL if (i) fails or the largest bin is >=140 km. Otherwise INCONCLUSIVE. Secondary (descriptive): share of shell pairs involving gcmt or iscgem.

P2 = H38.2(b) sub-event position. Same-network, <100 km, Mbig>=6.5. L = Wells & Coppersmith 1994 all-type surface rupture length, log10 L = -3.22 + 0.69 M (km) [from memory; to verify].
 Sub-event/foreshock reading PASSES if share(d <= L) among dt<8 s pairs >= 0.8 AND exceeds the share among 16-64 s pairs by >= 0.2. FAIL otherwise. Depth difference reported descriptively.

P3 = H38.3 masking timescale. Same-network, <100 km, unequal magnitudes; smaller-first share by lag bins 0-8,8-16,16-32,32-64,64-128,128-256,256-512,512-1024,1024-2048,2048-3600 s. T* = lower edge of first bin with share < 0.5.
 Prediction: T*(global Mbig>=6.0) > T*(global Mbig 4.5-4.99) AND T*(ci Mbig 2.5-3.49) < T*(global Mbig 4.5-4.99). PASS if both strict orderings hold; FAIL if either is reversed; INCONCLUSIVE if ties or any class never drops below 0.5.
 Uses 2000-2025 global + ci. 1975-1999 global as replication of the first ordering.

LS-B (bold, catalog arrow outside seismology). SPC hail 1996-2023 (post merge-rule era), same date+state+county, d<16 km, 0<dt<15 min, unequal size: share smaller-first > 0.55 = PASS; <= 0.50 = FAIL; between = INCONCLUSIVE. Control reported: 15-60 min.
Written Sat Dec 12 07:47:07 PST 2026

Addendum 1 (after P1, P2, P3, LS-B results; before any wind-order count): LS-C. SPC wind 1996-2023 (notes/cycle100/wind.zip), same engine as LS-B (mag = wind speed kt). Bold claim: the 'catalog arrow' is general across SPC report types. PASS if smaller-first share (0-15 min, d<16 km, unequal) > 0.55; FAIL if <= 0.50; else INCONCLUSIVE. Also report 15-60 min.
Addendum 1 written Sat Dec 12 07:49:00 PST 2026
