
import re
p='/workspace/axiom-zero/journal.md'
t=open(p).read()
e=open('/workspace/axiom-zero/notes/cycle33/entry.md').read()
row="| E071 | 2026-11-14 | Cycle 33: T07 / H7.4 — Cogitate ROI audit: main-test IIT ROIs = 15 posterior parcels, no PFC (prereg v4 = published); 'IIT extended' tier (incl. orbital gyri, IFS, precentral) real but limited to pNCC and #1b; precuneus/PCC never listed; ROI list first public Dec 2022; Exp 2 unpublished | T07 |\n"
assert '<!-- INDEX END -->' in t
t=t.replace('<!-- INDEX END -->', row+'<!-- INDEX END -->',1)
lines=t.split('\n')
for i,l in enumerate(lines):
    if l.startswith('| T07 |'):
        cells=l.split(' | ')
        cells[3]='2026-11-14 (E052, E071)'
        cells[4]="Resume note (E071, notes/cycle33/roi_compare.py): H7.4 largely answered from primary files — OSF prereg v1 (2019) and v3 (May 2021) contain no anatomical ROI list; v4 (92tbg, 23 Dec 2022) Table 4 tags 48 Destrieux parcels: IIT 15 (occipito-temporal, IPS, STS, temporal pole, parahippocampal), GNW 12, 'IIT extended' 13 (G_orbital, S_front_inf, G_precentral, S_precentral-inf-part + 9 temporal/parietal), 'IIT excluded' 17 frontal. Nature SI Table 26 posterior list = v4 IIT list exactly; published PFC list = v4 GNW + G_front_sup (origin undocumented). Precuneus/PCC never listed (SI: excluded as self/memory regions). Published Methods: IFS withheld from PFC set in #1b test 'as it belongs to the IIT extended ROIs'; authors say rerun with IFS as GNWT unchanged (unverified). Lau's 'large parts of frontal cortex' = scope/quantifier dispute; precuneus/PCC point literally true. Exp 2 (MEG-EEG 63, fMRI 76) still conference-only (Pitts ASSC 2026: VAN + fcN2, no P3b in unprobed; 3 papers planned 2026–27). Next, unordered: H7.5 precuneus/PCC sensitivity (reanalysis or released data); bioRxiv v2 ED Table 2; Siclari 2017 main text for hot-zone extent; prereg v2 docx check; Exp 2 papers; Nature vs bioRxiv v2 line-check; Nature Neurosci comment body (abstract only read). Earlier (E052): " + cells[4].replace('Resume note (E052, notes/cycle14/): ','')
        lines[i]=' | '.join(cells)
        break
else: raise SystemExit('T07 row not found')
t='\n'.join(lines).rstrip('\n')+'\n'+e
open(p,'w').write(t)
print('ok', len(t))
