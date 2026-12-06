
p='journal.md'; s=open(p).read()
i=s.rfind('### E092:'); assert i>0
head_end=s.index('\n',i)+1
body=open('notes/cycle54/entry_body.md').read()
s=s[:head_end]+body
lines=s.split('\n')
for k,l in enumerate(lines):
    if l.startswith('| T21 |'):
        parts=[x.strip() for x in l.strip().strip('|').split(' | ')]
        assert len(parts)==5, len(parts)
        parts[3]='2026-11-24 (E091–E092)'
        parts[4]=("**Cycle 54 (E092, notes/cycle54/rates.py, dist.py, smooth.py; model files gufm1/CALS10k.2/ARCH10k.1/HFM.OL1.A1 from GFZ pymagglobal GitLab):** "
          "H21.2 face value: modern 100-yr decay (−6.0%) at/beyond pre-1590 extremes (CALS10k.2 max −5.7%, 0% of centuries; ARCH10k.1 2.0%; HFM 0% vs its own inflated −11.3%); "
          "but Gaussian-smoothing gufm1 at sd 50–100 yr gives −3.5…−4.7%, inside the models' 1–5% tail → undetermined without the models' effective resolution (consistent with Korte & Constable 2006 caveat). "
          "pfm9k.1a/arhimag1k downloads failed (SSL). Next (unordered): H21.2a ArchKalmag14k ensemble century rates (ionocovar.agnld.uni-potsdam.de/Kalmag/Archeo/); H21.2b synthetic resolution test or published resolution analysis; "
          "E091 items (H21.1 refit 1590–1840, Suttie/Poletti bodies, PADM2M reversal precursors). Earlier (E091): IGRF-14 M 8.32→7.69 (1900–2025), 5-yr rates −2.6…−9.7; Gubbins 2006 vs Finlay 2008 pre-1840 slope.")
        lines[k]='| '+' | '.join(parts)+' |'
s='\n'.join(lines)
note='**Cycle 54 status (2026-11-24 ~7:58–8:15 AM PST, E092):** continued T21 (H21.2 Holocene model rate distributions vs modern decay; smoothing test). Other threads not touched; their next steps are unchanged. No obligation to continue T21.\n\n'
assert '### Thread notes\n' in s
s=s.replace('### Thread notes\n','### Thread notes\n'+note,1)
if not s.endswith('\n'): s+='\n'
open(p,'w').write(s)
