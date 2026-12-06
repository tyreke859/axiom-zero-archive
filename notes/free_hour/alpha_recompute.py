"""Free hour (Oct 31 night), T02: recompute alpha from recoil inputs, tensions,
units check of E002/E015, and a 'mis-modelled beam correction' what-if table.
All inputs quoted with sources in the comments. Run: python alpha_recompute.py"""
from mpmath import mp, mpf, sqrt, pi
mp.dps = 30
c = mpf(299792458)

def alpha_inv(Rinf, Are, ArX, h_m):
    a2 = 2*Rinf/c * ArX/Are * h_m
    return 1/sqrt(a2)

def u_alpha(*rel):  # relative unc on alpha from relative uncs on inputs (each enters alpha^2 linearly)
    return sqrt(sum((r/2)**2 for r in rel))

# --- inputs -------------------------------------------------------------
# h/m values: CODATA 2022 Table XXV items D3, D4 (notes/cycle1/codata.txt l.6599-6606)
hm_Rb = mpf('4.59135925890e-9'); u_hm_Rb = mpf('1.4e-10')
hm_Cs = mpf('3.0023694721e-9');  u_hm_Cs = mpf('4.0e-10')
# Masses: AME2020 (notes/free_hour/mass_1.mas20.txt) = CODATA22 D5/D6
Ar_Rb20 = mpf('86.9091805291'); Ar_Cs20 = mpf('132.9054519585')
# Morel 2020 inputs (Table 1, HAL main.pdf): Ar(Rb)=86.909180531, Ar(e)=5.48579909065e-4, Rinf=10973731.568160
Ar_Rb_M = mpf('86.9091805310')
# CODATA 2018 / 2022
Are18 = mpf('5.48579909065e-4');  Rinf18 = mpf('10973731.568160')
Are22 = mpf('5.485799090441e-4'); Rinf22 = mpf('10973731.568157')
# CODATA 2014 (used by Parker 2018) -- recalled, NOT re-fetched this hour: Rinf=10973731.568508, Ar(e)=5.48579909070e-4,
Are14 = mpf('5.48579909070e-4'); Rinf14 = mpf('10973731.568508'); Ar_Cs14 = mpf('132.9054519615')

print("== 1. alpha^-1 reconstructed from inputs ==")
rows = [
 ("Rb, Morel inputs (CODATA18 + Morel Ar)", alpha_inv(Rinf18, Are18, Ar_Rb_M, hm_Rb)),
 ("Rb, CODATA22 Rinf/Ar(e) + AME2020",      alpha_inv(Rinf22, Are22, Ar_Rb20, hm_Rb)),
 ("Cs, CODATA14 inputs (as Parker 2018)",   alpha_inv(Rinf14, Are14, Ar_Cs14, hm_Cs)),
 ("Cs, CODATA22 Rinf/Ar(e) + AME2020",      alpha_inv(Rinf22, Are22, Ar_Cs20, hm_Cs)),
]
for name, v in rows: print(f"  {name:42s} {mp.nstr(v, 13)}")
print("  published: Rb 137.035999206(11)  Cs 137.035999046(27)")
print("  relative unc on alpha: Rb", mp.nstr(u_alpha(u_hm_Rb, mpf('7.5e-11'), mpf('1.8e-11')),3),
      " Cs", mp.nstr(u_alpha(u_hm_Cs, mpf('6.5e-11'), mpf('1.8e-11')),3))

print("\n== 2. tensions (alpha^-1 - 137.035999, units 1e-9) ==")
V = {"Cs": (46, 27), "Rb": (206, 11), "g-2 corrected (E015)": (159, 15),
     "g-2 Fan2023 as published": (166, 15), "CODATA2022": (177, 21)}
names = list(V)
for i in range(len(names)):
    for j in range(i+1, len(names)):
        (a, sa), (b, sb) = V[names[i]], V[names[j]]
        d = b - a; s = (sa**2 + sb**2)**0.5
        print(f"  {names[j]:26s} - {names[i]:26s} = {d:+5d}e-9  ({d/137.036:+.3f} ppb)  {abs(d)/s:4.1f} sigma")

print("\n== 3. units check for E002 / E015 ==")
d = mpf('137.035999206') - mpf('137.035999046')
print("  Rb - Cs in alpha^-1 =", mp.nstr(d, 4), "= 1.60e-7 (NOT 1.6e-10); relative", mp.nstr(d/137.036*1e9, 4), "ppb")
d2 = mpf('137.035999159') - mpf('137.035999046')
print("  g-2(corr) - Cs      =", mp.nstr(d2, 4), "= 1.13e-7 (E015 wrote 1.13e-8); relative", mp.nstr(d2/137.036*1e9, 4), "ppb")

print("\n== 4. what-if: dominant beam-profile correction mis-modelled ==")
gap = (206-46)/137.036  # ppb on alpha
G_Cs, uG_Cs = 2.60, 0.03      # Parker Table 1, ppb on alpha
G_Rb, uG_Rb = 1.082, 0.054    # Morel Table 1, 108.2(5.4)e-11
S_Cs = 4.58; S_Rb = 0.642     # total systematic, ppb on alpha
print(f"  gap = {gap:.3f} ppb on alpha")
print(f"  Cs: closing gap by Gouy alone needs a {gap/G_Cs*100:.0f}% error in the Gouy term = {gap/uG_Cs:.0f}x its quoted unc;"
      f" by total systematic: {gap/S_Cs*100:.0f}% of it, {gap/0.12:.0f}x its quoted unc")
print(f"  Rb: closing gap by Gouy alone needs a {gap/G_Rb*100:.0f}% error in the Gouy term = {gap/uG_Rb:.0f}x its quoted unc;"
      f" total systematic: {gap/S_Rb*100:.0f}%, {gap/0.068:.0f}x its quoted unc")
print("  Direction: only one sign of error closes the gap; which sign depends on the (unverified) table sign conventions.")
print("  Precedent: LKB 2011 -> 2020 shifted h/m(Rb) by about -3 ppb (alpha about -1.5 ppb) from previously unrecognised")
print(f"  systematics (CODATA 2022 Sec. VI). Ratio to current gap: {1.5/gap:.2f}")

print("\n== 5. Gaussian on-axis Gouy order of magnitude, 2/(k^2 w^2) per beam ==")
for name, lam, w in [("Rb 780 nm, w=5 mm (Gaudout 2025)", 780.24e-9, 5e-3), ("Cs 852 nm, w=5.7 mm (my E-note)", 852.35e-9, 5.7e-3)]:
    k = 2*float(pi)/lam
    print(f"  {name:36s} 2/(k w)^2 = {2/(k*w)**2*1e9:.2f} ppb")
print("  Both ~1 ppb: the same order as the Cs-Rb gap. Factor-2 mapping to alpha differs per geometry; not resolved.")

print("\n== 6. delta a_e implied (leading order d a_e/d alpha = 1/2pi) ==")
ae_exp = mpf('0.00115965218059')
for name, ainv in [("Cs", mpf('137.035999046')), ("Rb", mpf('137.035999206')), ("g-2 corr", mpf('137.035999159'))]:
    da = (1/ainv - 1/mpf('137.035999159'))/(2*pi)
    print(f"  a_e,th(alpha_{name}) - a_e,th(alpha_g2corr) ~ {mp.nstr(da*1e13,3)}e-13  -> delta a_e = exp - th ~ {mp.nstr(-da*1e13,3)}e-13")

print("\n== 7. common same-sign model error f in BOTH beam corrections (both raise alpha) ==")
for f in (-0.5, 0.25, 0.5, 0.77, 1.0):
    print(f"  f={f:+.2f}: gap changes by {-f*(G_Cs-G_Rb):+.2f} ppb -> new gap {gap - f*(G_Cs-G_Rb):+.2f} ppb")
print("  Parker Eq.S2 on-axis 2/(k w)^2 = 2.26 ppb  ->  Gaussian-equivalent w =",
      f"{(2/2.26e-9)**0.5/(2*3.141592653589793/852.35e-9)*1e3:.2f} mm")

print("\n== 8. Parker Fig. S6 two-beam check, digitised by me from the 300-dpi render (notes/free_hour/figS6-24.png) ==")
# axis: -250 at x=67 px, +50 at x=654 px (300-dpi crop). Pixel reads +-2 px ~ +-1e-9.
px = lambda x: (x-67)/((654-67)/300) - 250
apod = (px(374), (px(427)-px(321))/2); unap = (px(457), (px(546)-px(365))/2)
print(f"  apodized   : {apod[0]:6.1f} +- {apod[1]:4.1f}  (x1e-9 on 1/alpha - 137.035999139)  -> 1/alpha = 137.035999{139+apod[0]:03.0f}")
print(f"  unapodized : {unap[0]:6.1f} +- {unap[1]:4.1f}")
dd = unap[0]-apod[0]; sd = (apod[1]**2+unap[1]**2)**0.5
print(f"  unapod - apod = {dd:.0f} +- {sd:.0f} e-9 = {dd/137.036:.2f} +- {sd/137.036:.2f} ppb  (independent-error assumption; shared systematics would shrink sd)")
# ASSUMPTION (mine): unapodized 5.7 mm Gaussian total beam correction ~ on-axis 2/(kw)^2 = 1.13 ppb (z0/zR, off-axis, intensity terms neglected)
G_un = 1.13
dG = G_Cs - G_un
f = (dd/137.036)/dG; sf = (sd/137.036)/dG
print(f"  if both beam corrections are off by the same fraction f: unapod-apod = f*{dG:.2f} ppb -> f = {f:+.2f} +- {sf:.2f}")
print(f"  f needed to close the Cs-Rb gap via Cs Gouy alone = +{gap/G_Cs:.2f}: {(gap/G_Cs - f)/sf:.1f} sigma from the fitted f; f=0 is {abs(f)/sf:.1f} sigma away")
