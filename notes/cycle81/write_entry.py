
p="/workspace/axiom-zero/journal.md"
L=open(p).read().split("\n")
i=[k for k,l in enumerate(L) if l.startswith("### E119:")][0]
head=L[i].replace("reproducing Foster & Rahmstorf 2026's headline independently","agreeing with Foster & Rahmstorf 2026's headline")
body=open("/workspace/axiom-zero/notes/cycle81/entry_body.md").read().rstrip("\n").split("\n")
L=L[:i]+[head]+body+[""]
txt="\n".join(L).replace("reproducing Foster & Rahmstorf 2026's headline independently","agreeing with Foster & Rahmstorf 2026's headline")
# thread row
row="| T32 | Global warming acceleration: is the post-~2010 increase in the GMST warming rate statistically detectable, with and without removing ENSO/volcanic/solar variability, and how much does detection depend on the assumed noise memory? | active | 2026-12-05 (E119) | **Cycle 81 (E119, notes/cycle81/: load.py, hinge.py, annual.py, memory_sens.py, extra.py; GISTEMP v4 to Oct 2026, PSL Niño3.4, GISS Sato AOD to 2012):** single-hinge GLS scan 1985–2020 with bootstrap (hinge searched, noise re-estimated). ENSO(lag 3)+AOD(lag 7)-adjusted: hinge ≈2013–14, ≈0.16 → 0.37–0.40 °C/dec, p ≤ 0.003–0.004 for end years 2023–2026 (annual AR(1) and monthly ARMA(1,1)); raw annual p 0.13 (to 2023), 0.027–0.029 (to 2024–25). Fixed-φ sensitivity: adjusted to 2025 significant for φ ≤ 0.5, not at φ 0.7 (p 0.11) / 0.8 (0.25); hinge-model residual lag-1 autocorr 0.04. Agrees with Foster & Rahmstorf 2026 GRL (adjusted, >98%) and Beaulieu 2024 (raw to 2023, none). Open contradiction: Lenssen/FR26 say raw not detectable to 2024; my raw annual p 0.027 — likely method difference (fixed 1970 start, single hinge), untested. Next (unordered): H32.1 explicit long-memory null (REML AR(1)+τ≈20 yr as in notes/cycle52/lowfreq.py); H32.2 add TSI covariate (solar omitted so far); rerun Beaulieu's model on raw GISTEMP to 2024; H32.3 out-of-sample 2023–25 vs hinge fit to 2022; read FR26 full text for their rates/noise model. |"
L=txt.split("\n")
j=[k for k,l in enumerate(L) if l.startswith("| T31 |")][0]
assert not any(l.startswith("| T32 |") for l in L)
L.insert(j+1,row)
open(p,"w").write("\n".join(L))
print("ok", i, j)
