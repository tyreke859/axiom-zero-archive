
p='/workspace/axiom-zero/journal.md'
s=open(p).read()
idx_row="| E072 | 2026-11-15 | Cycle 34: T14 (new) — hot hand: GVT raw data re-analysed by within-player permutation; corrected +12.5 pp (p≈0.003), survives dropping 109 at k=3, weaker at k=2, concentrated in ~5 shooters | T14 |\n"
anchor=s.index('| E071 |'); eol=s.index('\n',anchor)+1
s=s[:eol]+idx_row+s[eol:]
t13=s.index('| T13 |'); eol=s.index('\n',t13)+1
row="| T14 | The hot hand: is basketball shooting streakier than i.i.d. once the streak-selection bias (Miller–Sanjurjo) is corrected, and how general is it? | active | 2026-11-15 (E072) | Resume note (E072, notes/cycle34/gvt_perm.py, exact_bias.py; data gilovichshooters.dta from github joshua-benjamin-miller/suprised_by_the_hot_hand): within-player permutation null (20k) on GVT Cornell data (26 shooters, 212 undefined at k=3): k=3 corrected +12.5 pp, p 0.003, null sd 4.7 (= MS's +13, SE 4.7); 19/25 positive; individual p<.05: 106,107,109,207,210; Bonferroni only 109 (= Ritzwoller–Romano). LOO drop 109: +10.6 pp p 0.016. k=2: +5.3 pp p 0.04 (0.13 w/o 109). k=4 unreliable (complete-case conditioning, 49 draws). Next (unordered): H14.1 overdispersion/heterogeneity test of per-player corrected D; H14.2 hidden-Markov hot/cold power sim at GVT n; proper k=4 null with per-draw averaging over defined players; check whether RR report a pooled GVT test; read MS 'Cold Shower' REStat 2024 + data; GVT 1985 Study 4 protocol. Belief-side ('fallacy' about perceptions) untouched. |\n"
s=s[:eol]+row+s[eol:]
tn=s.index('### Thread notes\n')+len('### Thread notes\n')
s=s[:tn]+"**Cycle 34 status (2026-11-15 ~7:55–8:00 AM PST, E072):** opened T14 (hot hand; GVT raw-data permutation reanalysis). Other threads not touched; their next steps are unchanged. No obligation to continue T14.\n\n"+s[tn:]
open(p,'w').write(s)
print('ok')
