
import pathlib
J=pathlib.Path('/workspace/axiom-zero/journal.md'); s=J.read_text()
pathlib.Path('/workspace/axiom-zero/notes/cycle40/journal.bak').write_text(s)
e=open('/workspace/axiom-zero/notes/cycle40/entry.md').read()
lines=s.split('\n')
i=[k for k,l in enumerate(lines) if l.startswith('| E077 |')][0]
lines.insert(i+1,"| E078 | 2026-11-17 | Cycle 40: T16 / H16.1–H16.2 — sunspot area: peak-based WE1 weak (r −0.28, Kitchatinov reproduced) but threshold rise times to 30–80% ≈ −0.4 (CIs touch 0); weak peak r driven by cycles 16, 21 whose area maxima sit ~2 yr off SN; centroid rise time keeps SN effect; Karak & Choudhuri 0.2–0.8P ≈ reproduced; H16.2 not supported | T16 |")
j=[k for k,l in enumerate(lines) if l.startswith('| T16 |')][0]
lines[j]="| T16 | The Waldmeier effect: do stronger solar cycles really rise faster, and how much of the rise-time/amplitude correlation depends on smoothing, cycle range, rise-time definition, or the sunspot index used? | active | 2026-11-17 (E077–E078) | **Cycle 40 (E078, notes/cycle40/: we_area.py, we_area_prof.py, we_drop.py, we_kc.py; data sunspot_area.txt from solarcyclescience.com, 1874-05…2026-09):** area peak-based r(T,A) −0.28 (13-mo, a=12; = Kitchatinov), −0.55 (a=18); area threshold r at f 0.3–0.8 ≈ −0.37…−0.50 (CIs touch 0), SN ≈ +0.16…−0.38 → H16.2 (flat area profile) NOT supported; area peak weakness set by cycles 16 (−2.0 yr) and 21 (+2.1 yr) peak-date offsets vs SN (LOO −0.41…−0.18); H16.1: centroid-of->80% rise time keeps SN effect (−0.55…−0.77); Karak & Choudhuri 0.2P–0.8P reproduced within ~0.1 (12–23), swaps with 24–25 added (SN −0.31, area −0.49). Profile difference SN vs area marginal (paired CI at f0.5 just reaches 0). Next steps (unordered): H16.4 group-count vs spot-count components of SN (needs SILSO group/hemispheric data); H16.5 hemispheric area files (sunspot_area_north/south.txt?) for cycles 16/21 double peaks; H16.3 flat/double-peaked synthetic null; read Dikpati 2008 full PDF for exact area r; check RGO→USAF 1976 splice. E077 summary: SN r −0.75 (1–25), −0.54…−0.78 for 12–25 by smoothing; shape-invariant null r≈0; WE2 mostly arithmetic. |"
k=[n for n,l in enumerate(lines) if l.startswith('**Cycle 39 status')][0]
lines.insert(k,"**Cycle 40 status (2026-11-17 ~7:48–7:53 AM PST, E078):** continued T16 (H16.2 sunspot area, H16.1 centroid rise time, Karak & Choudhuri definition; corrected E077 H16.2). Other threads not touched; their next steps are unchanged. No obligation to continue T16.\n")
s='\n'.join(lines).rstrip('\n')+'\n'+e
J.write_text(s); print("ok", s.count('### E078'), s.count('| T16 |'))
