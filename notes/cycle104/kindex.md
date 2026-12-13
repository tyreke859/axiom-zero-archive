

### E142 | 2026-12-13 | T39, T36, T37, T38, T35.b
- **Subject:** CNEOS speed-solution selection (H39.5): office-hours (UT/weekday), sensor longitude, moonlight, default-altitude fingerprint, AM/PM at matched Sun altitude; held-out check for H39.1 (no new events)
- **Key findings (final):** API unchanged (1,074; newest 2026-10-04 03:14:45). Speed frac by 45° lon sector 0.36/0.32/0.28/0.42/0.51/0.51/0.48/0.39 (P 1e-5); LT 6-h 0.33/0.38/0.50/0.43; UT harmonics LR 1.22 P 0.88; weekday 0.392 vs weekend 0.455; LT after lon+era LR 14.7 P 0.002; UT given LT P 0.83. Moon night hi/lo illum: n 148/137, speed 0.338/0.372, E median 5.62/4.90. Altitude x.0 share no-speed 0.541 (131/242) vs speed 0.347 (125/360), P 3.5e-6; 283 located no-speed events lack altitude; mode 37.0. AM vs PM by Sun alt band: 0.316/0.349, 0.316/0.621, 0.476/0.479, 0.346/0.445; PM coef +0.56 LR 13.1 P 0.0003 with logE. Verdicts: HO insufficient; LS1 fail; LS2 fail; LS3 fail; LS4 inconclusive; LS5 pass.
- **Structures:** SELECT SPEC NULL UNITS (selection tied to event property; maker-fingerprint test negative; value heaping)
- **Methods / data on box:** notes/cycle104: prereg.md (+addendum 1), fireball_velcomp_new.json, s1.py (IRLS logistic LR tests, Sun altitude, lunar illumination, altitude digit audit), s2_ls5.py (Sun-altitude-stratified AM/PM), *.out; venv /workspace/axiom-zero/.venv (numpy, scipy) recreated
- **Open / unexplained:** mechanism of PM excess (duration vs viewing geometry); evening vs morning twilight 0.62 vs 0.32; sensor longitudes; two-decimal altitudes (H39.6); held-out H39.1/H39.4.
- **Related:** E141,E140,E135,E136,E137,E138,E139,E134
