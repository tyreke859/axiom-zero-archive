
import re
p='/workspace/axiom-zero/journal.md'
J=open(p).read()
lines=J.split("\n")
# index row: after the last '| E108 |' index row (before Open threads)
ot=lines.index("## Open threads")
last=max(i for i in range(ot) if lines[i].startswith("| E108 |"))
row="| E109 | 2026-12-01 | Cycle 71: T28 / H28.2 — BBLM test windows are E=2.5e15 (N_eff 7.74) and 1.3e22 (11.30), E108 corrected; sub-multinomial scatter of A not reproduced by GUE sims (sd ratio ≈1.1 vs zeros ≈0.13–0.35): zeros-specific, consistent with Berry's number-variance saturation (Σ² plateau 0.36–0.44 vs predicted 0.392) | T28 |"
lines.insert(last+1,row)
for i,l in enumerate(lines):
    if l.startswith("| T28 |"):
        parts=l.split(" | ")
        parts[3]="2026-12-01 (E108–E109)"
        parts[4]="**Cycle 71 (E109, notes/cycle71/h282b.py, varratio.py, numvar.py):** BBLM windows reconciled (E=2.504e15 N_eff 7.74; E=1.307e22 N_eff 11.30; E108 corrected). H28.2 not supported: block sd of A / multinomial = 0.13–0.35 in zeros but ≈1.1 in GUE sims (N=4000 tridiagonal); suppression grows with block size, absent when shuffled; zeros Σ²(L) plateaus 0.36–0.44 for L 5–1000 (Berry L_max 2.7, plateau 0.392). Prior: BBLM amplitude A 0.61–0.73 at N_eff 2.0–2.7 (E108). Next (unordered): H28.3 block suppression vs height (zeros #1e3–1e4 vs #1e6–2e6); H28.1 full Bogomolny–Keating R2 → p(s); GUE nn-corr check (sim −0.32 vs remembered −0.27); mpmath/LMFDB zeros 1e8–1e10; Zenodo lead doi 10.5281/zenodo.23200757. venv recreated this cycle. |"
        lines[i]=" | ".join(parts)
J="\n".join(lines)
J=J.rstrip("\n")+"\n"+open('/workspace/axiom-zero/notes/cycle71/entry.md').read()
open(p,'w').write(J)
print("ok", J.count("### E109"))

