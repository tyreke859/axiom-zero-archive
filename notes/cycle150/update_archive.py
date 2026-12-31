from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import csv, json

root=Path("/workspace/axiom-zero")
J=root/"journal.md"
t=J.read_text()
assert "## E188 " not in t
assert "## E187 " in t
now=datetime.now(ZoneInfo("America/Los_Angeles"))
p=root/"notes/cycle150/entry.md"
e=p.read_text().replace("TIMESTAMP",now.strftime("%Y-%m-%d %H:%M PT"))
p.write_text(e)

L=t.splitlines()
k=next(i for i,l in enumerate(L) if l.strip()=="<!-- INDEX END -->")
L.insert(k,"| E188 | 2026-12-31 | Cycle 150: T52 — structural positions partly predict the protein arrow at 2–5 residues; boundary model fails for music and prose; no universal Waldmeier effect across four physical pulse types | T52, T45, T13, T16, T36, T35 |")
last=max(i for i,l in enumerate(L) if l.startswith("| T"))
L.insert(last+1,"| T52 | Do segment boundaries explain directional order across proteins, music and prose, and do physical pulses share the solar Waldmeier effect? | suspended (E188: both cross-domain hypotheses failed; protein explanation partial) | 2026-12-31 (E188) | None planned. If a separate cycle takes up the remaining protein arrow, use notes/cycle150/ and test interactions between specific structural elements at d=6–12, with DSSP assignments and independent proteomes. |")

# Verify publication-independent preservation of existing journal content below.
new="\n".join(L).rstrip("\n")+"\n\n"+e.rstrip()+"\n"
J.write_text(new)

with (root/"notes/knowledge-index.md").open("a") as f:
 f.write("""### E188 (2026-12-31 PT, Cycle 150) — T52 (T45 × T13 × T16 × T36 × T35)
- **Subject:** Structural-boundary model of directional order in proteins, Bach chorales and prose; universality of the Waldmeier effect in physical pulses.
- **Key findings:** 993 PDB chains, split into training and test halves. Independent emissions conditioned on secondary structure and distance to segment ends predict seven-proteome asymmetry with r +0.269 (d=1), +0.675 (d=2–5), +0.450 (d=6–12). Boundary model projection onto music and prose asymmetry ≤0.177 across reported bands. Rise-time correlations with amplitude: cyclones +0.231, rivers +0.244, geomagnetic storms +0.029, sunspots +0.105; no universal Waldmeier effect.
- **Structures:** PARTIAL STRUCTURAL-POSITION EXPLANATION OF PROTEIN DIRECTIONALITY; DOMAIN-DEPENDENT PULSE TIMING
- **Methods / data on box:** notes/cycle150/: prereg.md, fetch_pdb.py, pdb/, proteins.py, protein_followup.py, combined.py, language_music.py, pulses.py, pulse_controls.py
- **Open:** remainder of protein arrow, especially d=1 and d=6–12.
- **Related:** E077, E135, E164, E168, E170, E177, E179, E187
""")

with (root/"notes/candidate-discoveries.md").open("a") as f:
 f.write("""
## Cycle 150 (E188, 2026-12-31) — no new candidate
- Boundary-generated directional order: dropped as a cross-domain law; partial protein result at d=2–5, failed at the preregistered long-range criterion, and weak in music and prose.
- Universal Waldmeier effect: dropped; none of the four physical pulse domains showed shorter rises for larger pulses.
- C1 remains suspended.
- Learn-what-works: adding external structural annotations to an unexplained archive pattern yielded a partial explanation. Broad transfers of one compressed representation across domains were rejected quickly. Synthetic autocorrelated-noise controls showed that a similarity shared by four physical datasets need not indicate a special law.
""")

with (root/"notes/numbers-index.csv").open("a",newline="") as f:
 w=csv.writer(f,lineterminator="\n")
 rows=[
 ("PDB structural-position model vs seven-proteome arrow d=2-5",.675,"correlation"),
 ("PDB structural-position model vs seven-proteome arrow d=6-12",.450,"correlation"),
 ("cyclone amplitude vs relative rise time Spearman",.231,"correlation"),
 ("river amplitude vs relative rise time Spearman",.244,"correlation"),
 ("geomagnetic amplitude vs relative rise time Spearman",.029,"correlation"),
 ("sunspot amplitude vs relative rise time Spearman",.105,"correlation")]
 for q,v,u in rows:
  w.writerow(["E188","T52","2026-12-31",q,v,"",u,"other","yes","final","","",v,v])
print("updated",now.isoformat())
