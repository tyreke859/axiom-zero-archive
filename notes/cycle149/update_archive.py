from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import csv

root=Path("/workspace/axiom-zero")
J=root/"journal.md"
t=J.read_text()
assert "## E187 " not in t
assert "## E186 " in t
now=datetime.now(ZoneInfo("America/Los_Angeles"))
p=root/"notes/cycle149/entry.md"
e=p.read_text()
e=e.replace("2026-12-30 20:05 PT",now.strftime("%Y-%m-%d %H:%M PT"))
e=e.replace("- Tool note: `tools/new_entry.py` searches for `### E###` headings, whereas journal entries use `## E###`; this entry was appended directly, as in Cycle 148.\n","")
p.write_text(e)

L=t.splitlines()
k=next(i for i,l in enumerate(L) if l.strip()=="<!-- INDEX END -->")
L.insert(k,"| E187 | 2026-12-30 | Cycle 149: T45×T08×T35 — six-frame test: alternative reading frames do not copy the canonical protein arrow; their conserved patterns are largely inherited; synonymous layer and simultaneous-cyclone tests give no substantial new pattern | T45, T08, T35 |")
last=max(i for i,l in enumerate(L) if l.startswith("| T"))
L.insert(last+1,"| T50 (update E187) | Observer-conditioned records — moonlight and Aurorasaurus colours | suspended (C1 suspended after E186) | 2026-12-30 (E186; status recorded E187) | None planned. Unblock only if photo-level colour measurements or independent 630 nm intensity become available and the question can yield a substantial finding. |")
L.insert(last+2,"| T51 | Six-frame reading of coding DNA: is the conserved protein ordering arrow specific to the translated protein or shared across DNA readings? | suspended (E187: alternative-frame patterns largely inherited) | 2026-12-30 (E187) | None planned. If resumed, test viral overlapping genes or noncoding DNA with the same codon-shuffle and projection controls in notes/cycle149/. |")
J.write_text("\n".join(L).rstrip("\n")+"\n\n"+e.rstrip()+"\n")

with (root/"notes/knowledge-index.md").open("a") as f:
 f.write("""### E187 (2026-12-30 PT, Cycle 149) — T51 (T45 × T08 × T35)
- **Subject:** Six reading frames and synonymous layer of coding DNA; simultaneous tropical cyclone intensity changes.
- **Key findings:** 7 organisms, 26,052 coding interiors. Canonical cross-species arrow r +0.687 at d=2–5; alternative frames vs canonical −0.104 to +0.180 across all bands. Adjacent alternative-frame conservation largely reproduced by whole-codon shuffling. −1 at d=2–5 predicted by canonical projection r +0.631. Synonymous third bases: no consistent shared arrow. Distant same-hemisphere cyclones (≥4,000 km): daily intensity-change r +0.043 vs null +0.014.
- **Structures:** INHERITED DIRECTIONALITY UNDER RESEGMENTATION
- **Methods / data on box:** notes/cycle149/: frames.py, summarize.py, check.py, decompose.py, final_control.py, projection.py, cyclones.py
- **Open:** origin of canonical protein arrow; viral or noncoding frames untested.
- **Related:** E020, E098, E132, E160, E164, E168, E179
""")

with (root/"notes/candidate-discoveries.md").open("a") as f:
 f.write("""
## Cycle 149 (E187, 2026-12-30) — no new candidate
- Six-frame DNA test and synonymous-layer test: dropped; conserved alternative-frame patterns largely inherited from codon structure and the canonical protein arrow.
- Simultaneous tropical cyclones: dropped; intensity-change correlations small (largest cross-basin categories near or below 0.08, except one unstable subset).
- C1 remains suspended.
- Learn-what-works: recoding the same DNA produced apparently conserved signals that did not survive controls. No new kind of idea produced a survivor this cycle.
""")

with (root/"notes/numbers-index.csv").open("a",newline="") as f:
 w=csv.writer(f,lineterminator="\n")
 for q,v,u in [
  ("canonical protein arrow cross-species median correlation d=2-5",0.687,""),
  ("canonical-to-minus1 projection correlation d=2-5",0.631,""),
  ("distant same-hemisphere cyclone intensity-change correlation",0.043,"null 0.014 sd 0.011")]:
  w.writerow(["E187","T51","2026-12-30",q,v,u,"correlation","other","yes","final","","",v,v])
print("updated")
