
import pathlib,subprocess
root=pathlib.Path('/workspace/axiom-zero'); J=root/'journal.md'
title=(root/'notes/cycle67/title.txt').read_text().strip()
short=(root/'notes/cycle67/short.txt').read_text().strip()
import shutil; shutil.copy(J, root/'notes/cycle67/journal.bak')
out=subprocess.run(['python3','tools/new_entry.py',short,'--thread','T26','--cycle','67'],cwd=root,capture_output=True,text=True); print(out.stdout,out.stderr)
txt=J.read_text()
i=txt.rfind('\n### E105')
assert i>0
txt=txt[:i]+'\n### E105: '+title+'\n'+(root/'notes/cycle67/entry.md').read_text()
row_start=txt.index('\n| T26 |'); row_end=txt.index('\n',row_start+1)
row=txt[row_start+1:row_end]; parts=row.split('|')
assert parts[1].strip()=='T26'
new_next="**Cycle 67 (E105, notes/cycle67/h261.py):** H26.1 retired — beam τ by detected particle: p 888.1±2.0 vs e 877.2±4.1 (2.4σ, perm P 0.05 = floor) but 0.65σ without J-PARC, and confounded with normalisation. aCORN HASSAN21→WIETFELDT24 λ shift (−1.2796→−1.2712) = a vs a0 recoil-order mapping (2.3% in a, 0.0084 in λ ≈ 11 s τ-equiv.) — the a→λ mapping is a lever of the size of the 3.0σ A-vs-a gap. PDG 2026: τ 878.3±0.4 (MUSEDINOVIC 25), λ table unchanged, J-PARC absent. Nab a, BL2, UCNτ+, τSPECT: nothing new found. Next (unordered): H26.5 aSPECT radiative/recoil treatment vs Glück 2023/Seng 2024; H26.2 J-PARC pressure table; why J-PARC absent from PDG 2026; read Caylor 2025 (BL2 H₂). Earlier: "
parts[4]=' 2026-11-29 (E103–E105) '
parts[5]=' '+new_next+parts[5].strip()+' '
txt=txt[:row_start+1]+'|'.join(parts)+txt[row_end:]
J.write_text(txt)
print(txt[row_start+1:row_start+300])
print(txt[-400:])
