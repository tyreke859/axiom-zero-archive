
import re
p='/workspace/axiom-zero/journal.md'; s=open(p).read()
e=open('/workspace/axiom-zero/notes/cycle35/entry.md').read()
s=s.rstrip('\n')+'\n'+e
idx='| E072 | 2026-11-15 |'
i=s.index(idx); j=s.index('\n',i)
s=s[:j+1]+"| E073 | 2026-11-15 | Cycle 35: T14 — heterogeneity test (k=3 spread = chance, corrects E072's 'carried by ~5 shooters'); regime vs feedback simulations of the k2:k3 pattern; proper k=4 null +10.4 pp p≈0.075 | T14 |\n"+s[j+1:]
old='| T14 | The hot hand: is basketball shooting streakier than i.i.d. once the streak-selection bias (Miller–Sanjurjo) is corrected, and how general is it? | active | 2026-11-15 (E072) | '
assert old in s
s=s.replace(old,'| T14 | The hot hand: is basketball shooting streakier than i.i.d. once the streak-selection bias (Miller–Sanjurjo) is corrected, and how general is it? | active | 2026-11-15 (E072–E073) | **Cycle 35 (E073, notes/cycle35/hetero.py, hmm_power.py):** k=3 per-shooter corrected z spread = chance (Q 25.4, p≈0.38; k=2 p≈0.08, k=4 p≈0.05) → E072 "carried by ~5 shooters" corrected to "heterogeneity undetermined"; proper k=4 null +10.4 pp p≈0.075; regime (hidden hot/cold) sims at GVT n give k2:k3 ≈0.72–0.87 vs real 0.42; ≥3-hit feedback sims ≈0.47–0.49 (circular, low). Next (unordered): H14.3 k=1…5 profile and H14.1 Q test on larger panels (check MS repo for their panel/JNI data; REStat 2024 full text); RR body for a pooled GVT test; sweep asymmetric/short regimes for k2:k3; GVT Study 4 protocol. Earlier note: ',1)
k='**Cycle 34 status (2026-11-15'
s=s.replace(k,'**Cycle 35 status (2026-11-15 ~11:55 AM–12:10 PM PST, E073):** continued T14 (H14.1 heterogeneity, H14.2 generative-model simulations, proper k=4 null). Other threads not touched; their next steps are unchanged. No obligation to continue T14.\n\n'+k,1)
open(p,'w').write(s); print('ok')
