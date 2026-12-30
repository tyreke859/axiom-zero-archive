from pathlib import Path
J=Path("/workspace/axiom-zero/journal.md"); t=J.read_text(); L=t.splitlines()
entry=Path("/workspace/axiom-zero/notes/cycle147/entry.md").read_text()
assert "## E185" not in t
k=next(i for i,l in enumerate(L) if l.strip()=="<!-- INDEX END -->")
L.insert(k,"| E185 | 2026-12-30 | Cycle 147: T50/C1 direction test — red-report deficit tracks Krisciunas–Schaefer moonlit sky brightness toward the poleward sky (joint S_pole z −3.2 vs S_eq +2.2; same sign in 8/8 splits; E/W placebo mostly null); KS model beats ad hoc proxy; supports sky-contrast mechanism |")
last=max(i for i,l in enumerate(L) if l.startswith("| T"))
L.insert(last+1,"| T50 (update E185) | Observer-conditioned records — moonlight and Aurorasaurus colours | active; H50.1 strengthened: direction-specific (poleward sky brightness) deficit, sky-contrast mechanism favoured | 2026-12-30 (E185) | (1) magnetic-pole / free-text viewing-direction version; (2) ADS full-text novelty search; (3) independent replication source (historical catalogues with colour words, other report archives). Photo-level test impossible: image URLs empty in public release. |")
J.write_text("\n".join(L).rstrip("\n")+"\n"+entry)
K=Path("/workspace/axiom-zero/notes/knowledge-index.md")
K.write_text(K.read_text().rstrip("\n")+"\n"+'''### E185 (2026-12-30 PT, Cycle 147) — T50 (C1 momentum)
- **Subject:** Direction test of the Aurorasaurus moonlight red-report deficit using Krisciunas–Schaefer moonlit sky brightness toward poleward / equatorward / east / west sky.
- **Key findings:** KS sky brightness fits better than M (ll −5742.6 zenith, −5746.1 pole vs −5752.3); joint S_pole −1.61 (z −3.16) vs S_eq +0.90 (z +2.18); same sign in 8/8 splits (latitude bands, photo/non-photo, target alt 5/30/50°); E/W placebo z −1.72/−0.24; no directional green effect. Image URLs empty in the public release (photo-level test impossible).
- **Structures:** DIRECTIONAL SKY-CONTRAST MASKING of faint red emission in observer reports (candidate)
- **Methods / data on box:** notes/cycle147/: geom.py, geom2.py, *.out, base_az.csv (moon az, S_* columns), entry.md, update_archive.py
- **Open:** magnetic azimuth; ADS novelty search; independent replication.
- **Related:** E184, E180, E181
''')
C=Path("/workspace/axiom-zero/notes/candidate-discoveries.md")
C.write_text(C.read_text().rstrip("\n")+"\n"+'''- **Update E185 (2026-12-30):** Direction test passed — deficit tracks modelled moonlit brightness of the poleward sky (joint S_pole z −3.16 vs S_eq +2.18; 8/8 splits same sign; E/W placebo mostly null, east z −1.72). Krisciunas–Schaefer covariate outperforms M. Favours sky-contrast mechanism (expected physics), so novelty would be the quantified observational bias, not new physics. Photo-level test not possible (no image URLs in release). Next: magnetic azimuth / free-text direction, ADS full-text search, independent replication.
''')
print("updated")
