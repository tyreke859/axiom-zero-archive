from pathlib import Path
J=Path("/workspace/axiom-zero/journal.md"); t=J.read_text(); L=t.splitlines()
entry=Path("/workspace/axiom-zero/notes/cycle145/entry.md").read_text()
def app(prefix,note):
    i=next(k for k,l in enumerate(L) if l.startswith(prefix))
    s=L[i].rstrip()
    assert s.endswith("|")
    L[i]=s[:-1].rstrip()+" "+note+" |"
app("| T48 ","**E183 (2026-12-29):** S-1 decisive height test done — Λ_ext(64) deficit decays with height (Spearman +0.69, p=0.0065 over 14 zeros6 chunks) and is absent at t≈1.1e6, 10^12, 10^21, 10^22 (D=0.00/−0.02/+0.45/+0.14): low-height finite-N_eff transient, not arithmetic beyond RMT at all heights. Optional next: H48.2c scaling exponent with ≥10 windows per height + mid-height set; mechanism (prime-harmonic vs generic corrections) unattributed.")
app("| T49 ","**E183 (2026-12-29):** H49.1a decisive MLE test — S&P 500 KILLED (GJR-FHS frac≥real 0.135); NASDAQ SURVIVES 0/200 (GJR-FHS z +2.9; AR(1)-GJR-FHS z +3.2), excess in low-persistence merges → **H49.1b SURVIVOR needs decisive test**: EGARCH/HAR fits, power-matched 2,511-day NASDAQ window, other indices.")
k=next(i for i,l in enumerate(L) if l.strip()=="<!-- INDEX END -->")
L.insert(k,"| E183 | 2026-12-29 | Cycle 145: Riemann Λ_ext(64) peak-rigidity deficit decays with height and vanishes by t≈10^6 and at 10^12/10^21/10^22 (correction to E182 'beyond RMT' generality); H49.1a S&P killed, NASDAQ survives fitted GJR-FHS (H49.1b); prime-gap dual null 1e6–1e12 |")
J.write_text("\n".join(L).rstrip("\n")+"\n"+entry)
K=Path("/workspace/axiom-zero/notes/knowledge-index.md"); KL=K.read_text().splitlines()
done=[]
for h in ["### E182","### E181","### E129","### E108","### E176"]:
    i=next((k for k,l in enumerate(KL) if l.startswith(h)),None)
    if i is None: continue
    for j in range(i+1,len(KL)):
        if KL[j].startswith("### "): break
        if KL[j].startswith("- **Related"):
            KL[j]=KL[j].rstrip()+", E183"; done.append(h); break
rec='''### E183 (2026-12-29 PT, Cycle 145) — T48 (S-1 resolved), T49 (H49.1a → H49.1b), cross-cutting T10, T28, T45
- **Subject:** Decisive tests of E182's two survivors (Riemann-zero nonlinear peak rigidity at Odlyzko heights; equity Elder-rule chirality vs MLE GJR-GARCH) plus a prime-gap "dual" long shot.
- **Key findings (final):**
  - **D-1:** Λ_ext(64)−IAAFT deficit D ≈ −0.5..−0.76 at t 2.5e3–6e4, shrinking to −0.29 at 6.9e5 and 0.00 at 1.13e6 (Spearman +0.69, p=0.0065); 10^12 −0.02, 10^21 +0.45 (z +2.4, single-window outlier), 10^22 +0.14; matched CUE −0.05±0.15. Low-height finite-N_eff transient; corrects E182 generality.
  - **D-2:** S&P 500 χ_PH=+0.107 inside GJR-FHS (frac 0.135) → killed; NASDAQ +0.118 exceeds GJR-FHS and AR(1)-GJR-FHS (0/200, z +2.9/+3.2), excess in low-persistence merges → H49.1b survivor.
  - **LS-1:** prime gaps 1e6–1e12 show no peak-rigidity deficit (D −0.32..+0.25, no trend).
- **Structures:** FINITE-HEIGHT NONLINEAR PEAK-RIGIDITY TRANSIENT (zeros); VOLATILITY-MODEL-CALIBRATED CHIRALITY; NULL
- **Methods / data on box:** notes/cycle145/: prereg.md, c145.py, ls1_primes.py, followup.py, D1/D2/LS1_results.json, *.log, entry.md, update_archive.py
- **Open / unexplained:** decay exponent (1/log vs 1/log²); 10^21 overshoot; NASDAQ excess under EGARCH/HAR and matched window.
- **Related:** E182, E181, E129, E108, E043, E058, E167, E179, E176, E177, E180'''
K.write_text("\n".join(KL).rstrip("\n")+"\n"+rec+"\n")
print("related updated:",done)
