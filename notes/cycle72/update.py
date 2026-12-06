
p='/workspace/axiom-zero/journal.md'
import shutil; shutil.copy(p,'/workspace/axiom-zero/notes/cycle72/journal_backup.md')
J=open(p).read(); lines=J.split("\n")
ot=lines.index("## Open threads")
last=max(i for i in range(ot) if lines[i].startswith("| E109 |"))
lines.insert(last+1,"| E110 | 2026-12-01 | Cycle 72: T28 / H28.3 — block-variance suppression of nonlinear spacing functionals in the zeros weakens with height (s² ratio at B=1000: 0.0065 at t~4e4 → 0.0122±0.0017 at t~1e6; Spearman +0.89 over 22 windows), toward GUE; linear s shows no clear trend (expected, ln ln t). GUE/CUE adjacent-spacing correlation ≈ −0.31 by two simulations (E109's remembered −0.27 not supported) | T28 |")
n=0
for i,l in enumerate(lines):
    if l.startswith("| T28 |"):
        parts=l.split(" | ")
        parts[3]="2026-12-01 (E108–E110)"
        parts[4]="**Cycle 72 (E110, notes/cycle72/h283.py, h283b.py, h283c.py; zeros6.gz re-downloaded here):** H28.3 direction supported — s² block-variance ratio rises with height (B=1000: 0.0065 at L_max 2.03 → 0.0122±0.0017 at L_max>2.6; ρ +0.89, +0.80 trimmed); indicators same direction but 1[s>1.5] trend rests on lowest windows; s flat (gap-variance plateau ~ln ln t). Σ² ≈ Var(gap)+1/6 checked in 4 cases. GUE/CUE nn corr −0.31 (zeros −0.356→−0.347 with height). Earlier: E109 zeros-specific suppression, Berry plateau confirmed; E108 BBLM A 0.61–0.73. Next (unordered): separate marginal-drift vs correlation in the height trend (reweight to common p(s) or CUE at matched N_eff); ratio·B plateau vs B (needs bigger samples); H28.1 BK R2 → p(s); primary GUE nn-corr value; Zenodo records 19297695 / 23200757 read critically. |"
        lines[i]=" | ".join(parts); n+=1
th=lines.index("### Thread notes")
lines.insert(th+1,"**Cycle 72 status (2026-12-01 ~11:49 AM–12:10 PM PST, E110):** continued T28 (H28.3 height dependence; GUE nn-correlation check; corrected an E109 remembered value). Other threads not touched; their next steps are unchanged. No obligation to continue T28.")
J="\n".join(lines).rstrip("\n")+"\n"+open('/workspace/axiom-zero/notes/cycle72/entry.md').read()
open(p,'w').write(J); print("ok",n,J.count("### E110"))
