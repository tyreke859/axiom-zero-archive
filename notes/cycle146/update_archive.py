from pathlib import Path
J=Path("/workspace/axiom-zero/journal.md"); t=J.read_text(); L=t.splitlines()
entry=Path("/workspace/axiom-zero/notes/cycle146/entry.md").read_text()
assert "## E184" not in t
k=next(i for i,l in enumerate(L) if l.strip()=="<!-- INDEX END -->")
L.insert(k,"| E184 | 2026-12-29 | Cycle 146: T50 opened — Aurorasaurus moonlight and reported aurora colour: red listed less often when the moon is up and bright (logistic beta −1.28, night-clustered z −5.6, 2014–2025 excl. 2024 superstorm nights); GVP eruption-date lunar check weak/inconsistent |")
# open threads: add T50 row after last thread row
last=max(i for i,l in enumerate(L) if l.startswith("| T"))
L.insert(last+1,"| T50 | Observer-conditioned records: does moonlight change what citizen-science observers report (Aurorasaurus aurora colours)? | active (opened E184; H50.1 CANDIDATE: red listed less often under moonlit sky, 2014–2025 excl. 2024 superstorm nights; H50.2 superstorm nights unresolved) | 2026-12-29 (E184) | (1) Measure colour from attached photos to separate labelling from appearance; (2) independent aurora-report source replication; (3) deeper novelty search (ADS/Scholar). |")
J.write_text("\n".join(L).rstrip("\n")+"\n"+entry)
K=Path("/workspace/axiom-zero/notes/knowledge-index.md")
K.write_text(K.read_text().rstrip("\n")+"\n"+'''### E184 (2026-12-29 PT, Cycle 146) — T50 (new; cross-cutting T47, T39)
- **Subject:** Moonlight and reported aurora colours in Aurorasaurus citizen-science reports (Zenodo 16783265, 2014–2025); GVP eruption start-date lunar check.
- **Key findings (final):**
  - **H50.1 CANDIDATE:** among positive night reports with colours, excluding May 10–12 and Oct 10–11 2024 superstorm nights (n=9,421), moonlight proxy M beta −1.28 (se 0.23, night-clustered z −5.63) for listing red, controls Kp, |mlat|, photo flag, sun altitude, year and month FE. Raw red share 0.429 (M≈0) → 0.246 (M 0.5–1). Holds in photo (z −5.8) and non-photo (z −4.0) reports, all year splits, both latitude halves. Illumination slope strong when moon up (z −3 to −5), weak when moon >15–20° below horizon (placebo alt<−15 z −1.76). Pink null; green share rises.
  - Superstorm nights: moonlight range tiny, May and October disagree; unresolved.
  - GVP 1900+ start dates: synodic Z 4.12 (p=0.016) in 1900–1949 but 0.59 (p=0.55) in 1950+; day-of-month heaping on 1st/15th.
- **Structures:** MOONLIGHT-DEPENDENT COLOUR REPORTING (candidate); OBSERVER-LIGHT SELECTION
- **Methods / data on box:** notes/cycle146/: aurora_*.csv, *_prep/logit/decisive/placebo/robust scripts, *.out, entry.md, update_archive.py; ephem 4.2.1 installed in .venv
- **Open / unexplained:** mechanism (perception vs camera vs labelling); novelty not exhaustively checked; superstorm nights.
- **Related:** E180, E181, E142, E179
''')
C=Path("/workspace/axiom-zero/notes/candidate-discoveries.md")
C.write_text('''# Candidate discoveries

Results that passed a novelty check and a decisive test. Status is provisional until independently replicated or written up.

## C1 — Moonlight and reported red aurora (E184, Cycle 146, 2026-12-29)
- **Claim (tested range):** In Aurorasaurus citizen-science positive night reports that include colours, 2014–2025, excluding the May 10–12 and Oct 10–11 2024 superstorm nights, reports made with a bright moon above the horizon list red less often. Logistic coefficient on moonlight proxy M=(illuminated fraction)×sin(altitude): −1.28 (se 0.23, night-clustered z −5.63, p 1.8e-8), controls Kp, magnetic latitude, photo flag, sun altitude, year and month fixed effects; n=9,421.
- **Decisive-test status:** Survives photo/non-photo split, year splits, latitude splits, Kp splits, observer clustering, one-report-per-observer-night, and month fixed effects. Altitude stratification favours moonlit sky brightness over lunar phase; placebo with moon >15° below horizon z −1.76 (not fully null). Superstorm nights unresolved.
- **Novelty status:** Web searches found no report of moonlight dependence of aurora colour reports; the Aurorasaurus database paper discusses colour vs latitude and season, not moon. Not exhaustive.
- **Status:** candidate, mechanism unknown (perception, camera processing, or labelling).
- **Next:** photo-level colour measurement; independent report source; deeper literature search.
''')
print("updated")
