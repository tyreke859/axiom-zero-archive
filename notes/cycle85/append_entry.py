import pathlib
J=pathlib.Path('/workspace/axiom-zero/journal.md'); txt=J.read_text()
assert '### E123' not in txt
entry=pathlib.Path('/workspace/axiom-zero/notes/cycle85/entry.md').read_text()
idx="| E123 | 2026-12-06 | Cycle 85: T34 — survivor (GMST Haar H_above → acceleration) fails a long-memory null (38% of linear+ARFIMA d 0.36 sims ≥ obs), E122 corrected; Riemann zeros' counting residual has Haar slope ≈ −1 (GUE ≈ 0, shuffled +0.5) with crossover fixed in t units (≈4.3) not spacings (5.5→8.5), as Berry's prime cutoff implies; LOD persistence error plateaus ≈0.97 ms beyond 10 yr | T34, T28 |\n"
txt=txt.replace("<!-- INDEX END -->", idx+"<!-- INDEX END -->",1)
lines=txt.split('\n'); i=[k for k,l in enumerate(lines) if l.startswith('| T34 |')][0]
lines[i]=lines[i].replace('| 2026-12-06 (E122) |','| 2026-12-06 (E122–E123) |',1)+" **Cycle 85 (E123, notes/cycle85/):** E122 GMST H_above claim fails long-memory null (corrected). Zeros: Haar slope ≈ −1, crossover fixed in t (4.3) not spacings; T28 link. LOD persistence error plateaus ≈0.97 ms >10 yr (E122 LOD speculation not supported as power law). Next, unordered: H34.3 prime-sum Haar of zeros; H34.4 rescale E110 block sizes to t units; H34.1/H34.2; pre-1962 LOD."
txt='\n'.join(lines)
st="**Cycle 85 status (2026-12-06 ~7:47–8:10 PM PST, E123):** continued T34 (survivor follow-up failed; zeros and LOD long shots); new cross-thread link T28↔T34 recorded as H34.4. Other threads not touched; next steps unchanged. No obligation to continue T34.\n"
txt=txt.replace("### Thread notes\n","### Thread notes\n"+st,1)
txt=txt.rstrip('\n')+'\n\n'+entry
J.write_text(txt)
K=pathlib.Path('/workspace/axiom-zero/notes/knowledge-index.md'); k=K.read_text()
rec="""
### E123 | 2026-12-06 | T34, T28, T18, T32
- **Subject:** T34 survivor follow-up (GMST Haar exponent vs long memory); Haar fluctuation of Riemann zeros' counting residual; LOD forecast-error growth
- **Key findings (final):** linear trend + ARFIMA d 0.2/0.3/0.36/0.45 gives H_above ≥ 0.529 in 61/46/38/27% of sims (E122 inference corrected); zeros δ_n sd 0.332, Haar slope s 30–1000 −0.93 to −1.05 (GUE −0.01, shuffled +0.5); crossover s* 5.54→8.49 zeros (t 4.4e4→1.1e6) = 3.93, then 4.32–4.41 t-units; first F minimum 20.4–21.3 t-units; LOD persistence RMS 0.23 ms (1 yr) → 0.97 ms plateau beyond 10 yr; 5-yr-slope extrapolation worse at all horizons (2.97 ms at 16 yr).
- **Structures:** SCALE LONGMEM NULL UNITS
- **Methods / data on box:** notes/cycle85: prereg.md, s1_fgn.py, lsa_zeros.py, lsa2.py, lsb_lod.py; zeros cycle72/zeros6.gz; E122 loaders notes/cycle84/load.py, haar.py
- **Open / unexplained:** prime-sum Haar (H34.3); t-unit rescaling of E110 (H34.4); lowest-window s* offset; LOD Haar vs plateau tension; H_above fragility.
- **Related:** E122,E109,E110,E111,E108,E119,E120,E090; same thread: E122
"""
k=k.rstrip('\n')+'\n'+rec
k=k.replace("- **Open / unexplained:** Monthly τc for sea ice and storms; longer LOD series.","- **Open / unexplained:** Monthly τc for sea ice and storms; longer LOD series.\n- **Correction (E123):** GMST H_above 0.53 does not discriminate acceleration from linear trend + long memory.\n- **Related (added E123):** E123",1)
for e in ['E109','E110','E111']:
    j=k.find('### '+e+' |')
    if j>=0:
        r=k.find('- **Related:**',j); nl=k.find('\n',r); k=k[:nl]+', E123 (added E123)'+k[nl:]
K.write_text(k); print('ok')
