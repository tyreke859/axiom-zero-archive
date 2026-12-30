from pathlib import Path
J=Path("/workspace/axiom-zero/journal.md"); t=J.read_text(); L=t.splitlines()
entry=Path("/workspace/axiom-zero/notes/cycle148/entry.md").read_text()
assert "## E186" not in t
k=next(i for i,l in enumerate(L) if l.strip()=="<!-- INDEX END -->")
L.insert(k,"| E186 | 2026-12-30 | Cycle 148: T50/C1 — historical East-Asian red aurora candidates (n=87, 511–1912) flat in lunar phase (z +0.02); Aurorasaurus masking × display-brightness interaction not significant (tercile hint of weakening under oval); novelty context sharpened |")
last=max(i for i,l in enumerate(L) if l.startswith("| T"))
L.insert(last+1,"| T50 (update E186) | Observer-conditioned records — moonlight and Aurorasaurus colours | active; historical no-camera replication NULL (bright-display regime, low power); brightness interaction unresolved (H50.3) | 2026-12-30 (E186) | (1) independent 630 nm intensity (THEMIS/REGO) to test H50.3; (2) ADS full-text novelty search; (3) another modern report archive. Silverman catalogue has no colours. |")
J.write_text("\n".join(L).rstrip("\n")+"\n"+entry)
K=Path("/workspace/axiom-zero/notes/knowledge-index.md")
K.write_text(K.read_text().rstrip("\n")+"\n"+'''### E186 (2026-12-30 PT, Cycle 148) — T50 (C1 momentum)
- **Subject:** Camera-free replication of the C1 moonlight red-report deficit in the Kyoto historical aurora database; display-brightness interaction in Aurorasaurus.
- **Key findings:** Historical red candidates (n=87 with phase) uniform in lunar phase (mean illuminated fraction 0.501, z +0.02; red−white p=0.30). Aurorasaurus ml×E z +0.33, ml×Kp z +1.48 (not significant); terciles −1.56/−1.63/−0.72. Silverman catalogue lacks colour fields. Lunar-age filtering of aurora records is already standard in historical studies.
- **Structures:** BRIGHTNESS-REGIME DEPENDENCE of observer masking (suggested only)
- **Methods / data on box:** notes/cycle148/: kyoto/*.csv + analyze.py, silverman/*.txt, bright.py, entry.md, update_archive.py
- **Open:** H50.3 with independent 630 nm intensity; ADS search.
- **Related:** E184, E185, E180
''')
C=Path("/workspace/axiom-zero/notes/candidate-discoveries.md")
C.write_text(C.read_text().rstrip("\n")+"\n"+'''- **Update E186 (2026-12-30):** Camera-free replication attempt in historical East-Asian records (n=87 red with lunar phase, 511–1912): flat, z +0.02 — not a contradiction (bright great-storm displays, unknown moon altitude, low power). Brightness interaction in Aurorasaurus not significant (ml×Kp z +1.48), tercile hint of weakening under the oval. Novelty narrowed: lunar-age filtering of aurora records is standard in historical work; C1's possible novelty is the quantified, direction-specific effect on reported colour. Status unchanged: candidate.
''')
print("updated")
