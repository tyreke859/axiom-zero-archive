
import pathlib,re,subprocess
root=pathlib.Path('/workspace/axiom-zero'); J=root/'journal.md'
title=(root/'notes/cycle66/title.txt').read_text().strip()
short="Cycle 66: T26 — τ–λ constant re-derived from Ft: 5172.3 ± 3.1 s (Czarnecki ±1.1 outdated); post-2018 Ft/RC updates move λ-route τ ≤ 0.5 s, A-vs-a split (≈878.5 vs ≈889.5) unchanged; aSPECT 2024 λ 1.2668 confirmed"
out=subprocess.run(['python3','tools/new_entry.py',short,'--thread','T26','--cycle','66'],cwd=root,capture_output=True,text=True); print(out.stdout,out.stderr)
txt=J.read_text()
i=txt.rfind('\n### E104')
assert i>0
txt=txt[:i]+'\n### E104: '+title+'\n'+(root/'notes/cycle66/entry.md').read_text()
# thread row
row_start=txt.index('\n| T26 |')
row_end=txt.index('\n',row_start+1)
row=txt[row_start+1:row_end]
cells=row.split(' | ')
new_next="**Cycle 66 (E104, notes/cycle66/constant.py):** τ–λ constant C = 2Ft/(ln2·f·(1+δ′_R,n)) = 5172.3 ± 3.1 s (HT2020, δ_NS-dominated; Czarnecki ±1.1 outdated), Cao 2025 LD update +1.3 s; λ-route τ predictions move ≤0.5 s → C is not a lever; aSPECT 2024 |λ| 1.2668 confirmed (PDG 2025 still BECK 20). Next (unordered): H26.1 particle-type tabulation + permutation test; H26.2 INSPIRE 3187398 body / J-PARC pressure table; H26.4 Nab first a result; BL2/UCNτ+/τSPECT 2026 status; recoil-order a→λ corrections (WIETFELDT 24). Earlier: "
assert row.startswith('| T26 |')
parts=row.split('|')
# parts: ['', ' T26 ', ' Q ', ' status ', ' last ', ' next ', '']
parts[4]=' 2026-11-29 (E103–E104) '
parts[5]=' '+new_next+parts[5].strip()+' '
txt=txt[:row_start+1]+'|'.join(parts)+txt[row_end:]
J.write_text(txt)
print(txt[row_start+1:row_start+400])
