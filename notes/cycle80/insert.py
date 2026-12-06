
import pathlib,re
J=pathlib.Path('/workspace/axiom-zero/journal.md'); t=J.read_text()
e=pathlib.Path('/workspace/axiom-zero/notes/cycle80/entry.md').read_text()
assert '### E118' not in t
title='Cycle 80: T31 — league heterogeneity (RE) and permitted-crowd windows vs fully closed matches'
t=t.replace('<!-- INDEX END -->', f'| E118 | 2026-12-05 | {title} | T31 |\n<!-- INDEX END -->',1)
lines=t.split('\n')
i=[k for k,l in enumerate(lines) if l.startswith('| T31 |')][0]
lines[i]='| T31 | Football home advantage without crowds: how much of home advantage (goals, cards) disappeared in 2020–21 closed-door matches, and what does the split say about mechanisms? | active | 2026-12-05 (E117–E118) | **Cycle 80 (E118, notes/cycle80/h313.py, h312_windows.py, h314_control.py):** DL random effects GD −0.116±0.034, τ 0.068, Q 15.1/9 df (p≈0.09; above all 7 placebo seasons, Q 2.8–11.3); cards homogeneous (−0.269±0.027, τ 0). Permitted-crowd windows (DE 18 Sep–1 Nov, IT 19 Sep–25 Oct, FR 21 Aug–29 Oct 2020; EN Dec 2020 & 17–31 May 2021; ES 15–31 May 2021; dates from news, E4) vs closed: GD +0.045±0.075 (n584) vs −0.136±0.029 (n3333), diff +0.18±0.08; cards diff +0.13±0.085. EN/ES closed same early span −0.20±0.09 (H31.4 timing artefact not supported). Window set is a mixture (PMC9261922: only 363 matches with fans, mean 2,937). Reds gap +0.032→+0.014→+0.021 (composition differs). Next (unordered): per-match attendance for H31.2′ (fans>0 vs 0); H31.1 dose; separate league from window (e.g. within-league window vs later closed months, already partly in h312); McCarrick dominance model. E117 results unchanged. |'
k=[k for k,l in enumerate(lines) if l.strip()=='### Thread notes'][0]
lines.insert(k+1,'**Cycle 80 status (2026-12-05 ~11:48 AM–12:10 PM PST, E118):** continued T31 (H31.3 random-effects heterogeneity; permitted-crowd windows vs closed, with an England/Spain timing control; red cards). Other threads not touched; their next steps are unchanged. No obligation to continue T31.')
t='\n'.join(lines).rstrip('\n')+'\n\n'+e
J.write_text(t); print('done', t.count('### E118'))
