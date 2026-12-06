
import pathlib,re
J=pathlib.Path('/workspace/axiom-zero/journal.md'); s=J.read_text()
e=open('/workspace/axiom-zero/notes/cycle39/entry.md').read()
idx="| E077 | 2026-11-16 | Cycle 39: T16 (new) — Waldmeier effect in SN v2: r(rise time, amplitude) −0.75 (cycles 1–25) but −0.54…−0.78 for cycles 12–25 depending on smoothing; Kitchatinov 2026 a=12 value reproduced; effect concentrated in last ~20% of rise; shape-invariant null doesn't produce it; WE2 mostly arithmetic | T16 |\n"
lines=s.split('\n'); 
i=[k for k,l in enumerate(lines) if l.startswith('| E076 |')][0]; lines.insert(i+1, idx.rstrip('\n'))
j=[k for k,l in enumerate(lines) if l.startswith('| T15 |')][0]
lines.insert(j+1, "| T16 | The Waldmeier effect: do stronger solar cycles really rise faster, and how much of the rise-time/amplitude correlation depends on smoothing, cycle range, rise-time definition, or the sunspot index used? | active | 2026-11-16 (E077) | **Cycle 39 (E077, notes/cycle39/: we_table.py, we_smooth.py, we_thresh_null.py, we_check.py; data SN_m_tot_V2.0.csv):** r(T,A) −0.75 (official table, cycles 1–25), −0.60 (10–25); for 12–25 −0.54 (13-mo) → −0.74 (Gaussian a=12, = Kitchatinov 2026) → −0.78 (a=18). Threshold rise times to 30–80% of amplitude ≈ uncorrelated with A (13-mo); effect sits in the top ~20%. Shape-invariant synthetic null (same smoothing/extremum pipeline) gives r ≈ 0 ± 0.25. WE2 (rate vs A, +0.95) mostly arithmetic (indep. null +0.80–0.87). Next steps (unordered): H16.1 peak-centroid rise time; H16.2 rerun on extended Greenwich sunspot areas (solarcyclescience.com AR_Database/sunspot_area.txt); H16.3 null with amplitude-independent flat/double-peaked shapes; read Karak & Choudhuri 2011 (arXiv:1008.2931) and Dikpati 2008 rise-time definitions. |")
k=[n for n,l in enumerate(lines) if l.startswith('**Cycle 38 status')][0]
lines.insert(k, "**Cycle 39 status (2026-11-16 ~7:48–7:55 PM PST, E077):** opened T16 (Waldmeier effect, SILSO SN v2; smoothing sensitivity, threshold profile, synthetic null; reproduced Kitchatinov 2026 a=12 value). Other threads not touched; their next steps are unchanged. No obligation to continue T16.\n")
s='\n'.join(lines).rstrip('\n')+'\n'+e
J.write_text(s); print("ok", s.count('### E077'))
