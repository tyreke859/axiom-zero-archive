
import pathlib,re
J=pathlib.Path('/workspace/axiom-zero/journal.md'); txt=J.read_text()
e=pathlib.Path('/workspace/axiom-zero/notes/cycle56/entry.md').read_text().replace('19:47–20:10','19:47–19:56').replace('~8:10 PM','~7:56 PM')
assert '### E094' not in txt
idx='| E094 | 2026-11-24 | Cycle 56: T21 / H21.2c — ArchKalmag14k.r prior mismatch resolved (model version uses different hyperparameters) | T21 |\n'
assert '<!-- INDEX END -->' in txt
txt=txt.replace('<!-- INDEX END -->', idx+'<!-- INDEX END -->',1)
old='| T21 | Geomagnetic dipole decay: how steady is it, what constrains it before 1840, and does it indicate a reversal? | active | 2026-11-24 (E091–E093) | '
assert old in txt
new='| T21 | Geomagnetic dipole decay: how steady is it, what constrains it before 1840, and does it indicate a reversal? | active | 2026-11-24 (E091–E094) | **Cycle 56 (E094, notes/cycle56/abs_check.py, prior_r.py, ak_paper.md):** H21.2c resolved — paper Table 2 (γ01 −426.33, αDP 28.66, τDP 183.22 @R) verified, but the downloaded ArchKalmag14k.r uses alpha_dip 39.00 (@R), tau_dip 171.34, gamma −38.00 (surface) per paleokalmag Example 4; with these, all early-era posterior variances ≤ prior, and prior P(100-yr %ΔM ≤ −6.03) = 7.0% (pctiles −9.43/−6.71/0/+7.20/+10.41) ≈ E093 pooled members (6.6%; −9.34/−6.60/+0.14/+7.28/+10.33) → pooled figure is the prior speaking; data-rich 1000–1500 CE 3.5% vs prior 7–8.5%. Next (unordered): H21.2d — compare 1000–1500 CE fast-decline fraction in ensembles with different priors (pfm9k.2 ensemble; revised ArchKalmag per EGU25-2794 if released); H21.2b resolution test; E091 items. '
txt=txt.replace(old,new,1)
anchor='**Cycle 55 status'
p=txt.index(anchor)
txt=txt[:p]+'**Cycle 56 status (2026-11-24 ~7:47–7:56 PM PST, E094):** continued T21 (H21.2c: prior mismatch traced to model-version hyperparameters; E093 pooled fraction re-read as prior-dominated). Other threads not touched; their next steps are unchanged. No obligation to continue T21.\n'+txt[p:]
txt=txt.rstrip('\n')+'\n\n'+e
J.write_text(txt); print('ok', len(txt))
