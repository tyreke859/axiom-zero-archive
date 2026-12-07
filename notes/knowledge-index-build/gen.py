import pickle,json,re,math,random,csv,collections,itertools,os,datetime
exec(open('/tmp/kx/build/minor.py').read())
RR,meta,N=pickle.load(open('/tmp/kx/build/data.pkl','rb'))
rows,D,Dc,pairs,rp,tp,chits,exprs,res=pickle.load(open('/tmp/kx/build/an.pkl','rb'))
paths=json.load(open('/tmp/kx/paths.json'))
J=open('/workspace/axiom-zero/journal.md').read()
ids=sorted(RR)
assert ids==sorted(meta), 'record/meta mismatch'
esc=lambda s:str(s).replace('|','\\|').replace('\n',' ')
def fmt(v):
    if v==0: return '0'
    a=abs(v)
    if a<1e-3 or a>=1e5: return f'{v:.3g}'
    return f'{v:.4g}'
thr={e:meta[e][1] for e in ids}
def rowdesc(r):
    u=r['unc']; 
    return f"{r['entry']} ({r['thread']}) {esc(r['quantity'])} = {fmt(r['value'])}"+(f" [{esc(u)}]" if u else '')+f" {esc(r['units'])}"
# ---------- structures
TAGDEF=collections.OrderedDict([
('POWER','power law / heavy tail / Zipf-type scaling (incl. claims later weakened)'),
('LONGMEM','long memory / 1/f / slow variance / autocorrelation that changes a null'),
('WINDOW','result depends on the fit window, baseline period or start/end year'),
('SPEC','result depends on analysis specification (controls, estimator, model, threshold)'),
('SELECT','detection / selection / sampling artifact (threshold, catalogue, who gets counted)'),
('NULL','null or mostly-null result (no effect distinguished from the stated null)'),
('PERIOD','periodicity / phase / cycle / harmonic structure'),
('SCALE','scale dependence (behaviour changes with size, window length, or crossover)'),
('SYSCORR','systematic-error budget or model-dependent correction dominates the headline number'),
('CLUSTER','temporal clustering / burstiness / aftershock-type dependence'),
('HETERO','heterogeneity between units (species, shooters, leagues) depends on variance model'),
('CHANGE','trend / rate-change / acceleration detection'),
('MIMIC','a simple process reproduces a signature usually taken as evidence for a mechanism'),
])
tagents=collections.defaultdict(list)
for e in ids:
    for t in RR[e][2].split(): tagents[t].append(e)
# ---------- build md
L=[]
W=L.append
today='2026-12-06'
W(f"# Knowledge index: cross-reference of every journal entry\n")
W(f"**Entries indexed: {len(ids)} ({ids[0]}-{ids[-1]}).** Built {today} from `/workspace/axiom-zero/journal.md` (journal not modified). Machine-readable numbers: `notes/numbers-index.csv` ({len(N)} rows).\n")
W("**Epistemic status of this file.** This index is a *reading aid*, not a research result. Per-entry records are condensed from the journal; numbers are copied as the journal states them, using the final status after later corrections (the correcting entry is named). Structure tags, the 'Minor similarities and differences', the 'Numerical near-matches' and the 'Constant near-matches' sections are all **unassessed**: they are observations to test, not findings. The statistics here show that most numerical coincidences are what chance produces for numbers of this kind. Items marked *derived by this index* are not stated in the journal. Entries read in condensed form (not every line re-verified against raw data files); where an entry's figure matters, open the entry.\n")
W("## How to use\n")
W("- Each cycle: read this file *before* cross-referencing; then open the entries it points to. It does not replace the journal.\n- Append one record per new entry at the bottom of the 'Records' section (same fields), add its rows to `numbers-index.csv`, add its tags to the 'Recurring structures' table, and add any new similarities/near-matches you notice to the sections above.\n- You may add related-entry links to old records. Never delete or rewrite old records or rows; if a number is corrected, add a correction note and a new row (status column) rather than overwriting.\n- Nothing here is ranked or scored. Appearing in a list is not evidence of a link.\n- Chance baselines are in the near-match sections. Check them before treating a coincidence as interesting.\n")
W("## Recurring structures\n")
W("Tags were assigned by hand while reading each entry (a tag means the structure was encountered or tested in that entry, including when the result was null). Counts are numbers of entries; 'threads' = distinct primary threads.\n")
W("| Structure | Meaning | Entries | Threads | Entry IDs |\n|---|---|---|---|---|")
for t,dfn in TAGDEF.items():
    es=tagents[t]; ths=sorted({thr[e] for e in es})
    W(f"| {t} | {dfn} | {len(es)} | {len(ths)} | {', '.join(es)} |")
W("\nThread overlaps by tag (threads listing): "+'; '.join(f"{t}: {', '.join(sorted({thr[e] for e in tagents[t]}))}" for t in TAGDEF)+"\n")
W("## Minor similarities and differences (unassessed)\n")
W("Recorded without an importance filter, as requested. Each item was checked against the cited entries for the quoted numbers only; whether any item means something is **unassessed**. Some of these are definitional, some are plain label collisions (same number, unrelated quantity). Add to the list freely.\n")
W("| # | Kind | Item | Entries |\n|---|---|---|---|")
for i,(k,t,es) in enumerate(M,1):
    W(f"| S{i:02d} | {k} | {esc(t)} | {es.replace(',',', ')} |")
W("")
# ---------- near-matches
nb=res
W("## Numerical near-matches (unassessed)\n")
W(f"**What is compared.** Dimensionless values (exponents, ratios, fractions, correlations; p-values and counts excluded) from `numbers-index.csv`, pool = {res['nD']} values from {len({r['thread'] for r in D})} threads. Only pairs from *different threads* are listed. A pair is listed if the values differ by ≤5% (relative to the larger absolute value) or if the stated uncertainty/range intervals overlap (ranges are taken as stated; a wide range makes many overlaps, and ranges that include ~0 overlap with anything small). Signs are ignored. Nothing is filtered by plausibility.\n")
W("**Chance baseline (read this first).**\n")
W(f"- Cross-thread pairs available: {res['tot']} (all) / {res['tot_c']} (core values 0.01-100). Observed pairs within 5%: **{res['n5']}** (all within the core range), i.e. {res['n5']/res['tot_c']*100:.1f}% of core pairs; plus {res['nov']} pairs listed only because of interval overlap (no 5% match).")
W(f"- Expected within-5% pair counts for random numbers (500 Monte-Carlo draws each, core pool of {res['nDc']} values with the same thread labels): log-uniform on 0.01-100: **{res['b4'][0]:.0f} ± {res['b4'][1]:.0f}**; lognormal fitted to the core values: **{res['b1'][0]:.0f} ± {res['b1'][1]:.0f}**; values resampled from the observed set with 10% jitter: **{res['b2'][0]:.0f} ± {res['b2'][1]:.0f}**; observed values with thread labels shuffled: **{res['b3'][0]:.0f} ± {res['b3'][1]:.0f}**. (Lognormal fitted to all 131 values, which include tiny numbers, gives {res['base_ln'][0]:.0f} ± {res['base_ln'][1]:.0f}; that model is a poor description.)")
W(f"- Reading: the observed count ({res['n5']}) is above the smooth random models (80-164) but at or *below* the two baselines that preserve how the real values cluster (≈255). The real numbers cluster near 0.3-2 (typical exponents, ratios, correlations), so many different subjects share nearby values by construction. The label-shuffle baseline says that scrambling which subject a value belongs to gives the same number of matches: **cross-subject matches at this level are what the value distribution alone produces.** Individual pairs therefore carry little information unless the quantities are of the same kind and the value is precise.")
W(f"- Rule of thumb for later cycles: with ≈125 numbers in the pool, expect ≈{res['b3'][0]/res['tot_c']*100:.1f}% of cross-thread pairs (≈{res['b3'][0]/res['nDc']*2:.1f} matches per value) to be within 5% by chance. Update this when the pool grows.")
W("- An interval-overlap match has no simple baseline here; the 188 overlap-only pairs below are dominated by wide stated ranges (133 of them differ by ≤15% in central value; the remainder differ more).\n")
# within 5% table
p5=sorted([p for p in pairs if p[0]<=0.05],key=lambda p:min(abs(p[2]['value']),abs(p[3]['value'])))
W(f"### Pairs within 5% ({len(p5)}), sorted by value (unassessed)\n")
W("| value | Entry A (thread) quantity = value [stated unc/range] units | Entry B | Δ% | also interval-overlap |\n|---|---|---|---|---|")
for rel,ov,a,b in p5:
    W(f"| {fmt((abs(a['value'])+abs(b['value']))/2)} | {rowdesc(a)} | {rowdesc(b)} | {rel*100:.1f} | {'yes' if ov else 'no'} |")
W("")
po=sorted([p for p in pairs if p[0]>0.05],key=lambda p:p[0])
W(f"### Pairs matching only by interval overlap ({len(po)}), sorted by central-value difference (unassessed)\n")
W("| Entry A | Entry B | central Δ% |\n|---|---|---|")
for rel,ov,a,b in po:
    W(f"| {rowdesc(a)} | {rowdesc(b)} | {rel*100:.0f} |")
W("")
# rates
Rt=[r for r in rows if r['uf'] is not None and r['uf']!=0]
W("### Rates of change: unit-free comparison (unassessed)\n")
W(f"Raw rates (mm/yr, ppm/decade, °C/decade, events/yr, ...) cannot be compared across subjects because the units are arbitrary. `numbers-index.csv` has {sum(1 for r in rows if r['type']=='rate')} rate rows; {len(Rt)} rows (rates and a few ratios) have a unit-free form (ratio post/pre, or fractional change per year/century relative to a stated base) with the conversion written next to it. Many rates (e.g. temperature-anomaly slopes, extent trends) have no natural base, so no unit-free value is given. Raw rates with unit-free forms where available:\n")
W("| Entry (thread) | rate | unit-free value | conversion |\n|---|---|---|---|")
for r in Rt:
    W(f"| {r['entry']} ({r['thread']}) | {esc(r['quantity'])} {fmt(r['value'])} {esc(r['units'])} | {fmt(r['uf'])} | {esc(r['ufn'])} |")
rv=[(abs(a['uf']),abs(b['uf']),a,b) for a,b in itertools.combinations(Rt,2) if a['thread']!=b['thread']]
close=sorted([(abs(x-y)/max(x,y),a,b) for x,y,a,b in rv if abs(x-y)/max(x,y)<=0.25],key=lambda t:t[0])
W(f"\n**Rate near-matches.** Within 5%: **{res['rn']}** of {res['rtot']} cross-thread pairs (pool {res['nR']} unit-free values). Chance baseline (lognormal, same spread): {res['rbase'][0]:.2f} ± {res['rbase'][1]:.2f} matches, so zero is expected; the pool is too small to say much. The user's illustrative case (continental drift speed vs galactic motion speed) has no counterpart in the journal: no plate-motion or galactic-motion quantity is indexed. Closest pairs (within 25%, unassessed, listed for completeness):\n")
W("| Δ% | A | B |\n|---|---|---|")
for d,a,b in close:
    W(f"| {d*100:.0f} | {a['entry']} {esc(a['quantity'])} unit-free {fmt(a['uf'])} | {b['entry']} {esc(b['quantity'])} unit-free {fmt(b['uf'])} |")
W("")
# timescales
unit_yr={'yr':1,'s':1/31557600,'month':1/12}
Ts=[(r,abs(r['value'])*unit_yr[r['units']]) for r in rows if r['type']=='timescale' and r['units'] in unit_yr]
W("### Timescales (converted to years; unassessed)\n")
W(f"Pool: {len(Ts)} timescale values. Within 5% across threads: **{res['tn']}** of {res['ttot']} pairs (chance baseline {res['tbase'][0]:.2f} ± {res['tbase'][1]:.2f}). Closest cross-thread pairs within 25%:\n")
W("| Entry A | Entry B | years A | years B | Δ% |\n|---|---|---|---|---|")
tc=[]
for (a,x),(b,y) in itertools.combinations(Ts,2):
    if a['thread']!=b['thread'] and abs(x-y)/max(x,y)<=0.25: tc.append((abs(x-y)/max(x,y),a,b,x,y))
for d,a,b,x,y in sorted(tc,key=lambda t:t[0]):
    W(f"| {a['entry']} {esc(a['quantity'])} | {b['entry']} {esc(b['quantity'])} | {fmt(x)} | {fmt(y)} | {d*100:.0f} |")
W("\nAll timescale values (years): "+'; '.join(f"{a['entry']} {esc(a['quantity'])} = {fmt(x)}" for a,x in sorted(Ts,key=lambda t:t[1]))+"\n")
# ---------- constants
W("## Constant near-matches (unassessed)\n")
W(f"**Expression list ({res['nconst']} distinct values):** constants 1, π, π², e, ln 2, ln 3, ln 10, golden ratio φ, √2, √3, Euler γ, 6/π², 1/π, each multiplied by 1/4, 1/3, 1/2, 2/3, 3/4, 1, 4/3, 3/2, 2, 3, 4 (duplicates by value removed). **Tolerance 1%** relative. Pool: the same dimensionless values as above ({res['nD']}; {res['nDc']} in 0.01-100).\n")
W("**Chance baseline.** Fraction of the log axis within 1% of at least one of the 143 expressions is roughly 20-30% across 0.1-10 (there are many expressions near 0.5-3).")
W(f"- Observed: **{res['chit']} of {res['nD']}** values lie within 1% of at least one expression ({res['cons_real']} of {res['nDc']} in the 0.01-100 range).")
W(f"- Random sets of {res['nDc']} numbers against the same list (500 draws): log-uniform 0.01-100: **{res['cb4'][0]:.0f} ± {res['cb4'][1]:.0f}**; lognormal fitted to the core values: **{res['cb1'][0]:.0f} ± {res['cb1'][1]:.0f}**; observed values with 10% jitter: **{res['cb2'][0]:.0f} ± {res['cb2'][1]:.0f}**. (Lognormal fitted to all 131 values: {res['cbase'][0]:.0f} ± {res['cbase'][1]:.0f}, a poor model.)")
W("- Reading: the observed count matches the baselines that follow the value distribution (≈60-65) and is above only the log-uniform baseline (≈32), again because real values sit in the crowded 0.3-3 range where the expression list is dense. **No excess over chance is demonstrated.**\n")
DEF={('E048','Beggs-Plenz slope'):'theory value 3/2 (mean-field branching); the entry compares estimates to it',('E048','critical GW exponent alpha_hat'):'finite-sample estimate of the theory value 3/2',('E048','log-log slope sigma=0.95'):'finite-window estimate; theory 3/2 at σ=1 only',('E055','lifetime slope k=1'):'theory value (3/2 for k=1)',('E055','lifetime slope k=2'):'theory value (2 for k=2)',('E062','Berger-Hill bound ratio'):'closed form 3/π from the k=1 Fourier term (E062 states 3/π ≈ 0.955)',('E077','Waldmeier r(T,A) cycles 1-25'):'3/4 here is the Kleiber exponent hypothesis in E029-E038, not a constant; label collision'}
def isdef(r):
    for (e,q),n in DEF.items():
        if r['entry']==e and r['quantity'].startswith(q): return n
    return ''
W("### Hits within 1% (unassessed; 'definitional' rows are set by theory/closed form, not coincidences)\n")
W("| Entry (thread) | quantity | value | nearest expression | Δ% | other hits in 1% | note |\n|---|---|---|---|---|---|---|")
for r,h in chits:
    b=min(h,key=lambda x:x[2]); oth=', '.join(f"{n} ({d*100:.2f}%)" for n,ev,d in h if n!=b[0])
    W(f"| {r['entry']} ({r['thread']}) | {esc(r['quantity'])} | {fmt(r['value'])} | {b[0]} = {b[1]:.4f} | {b[2]*100:.2f} | {oth} | {'definitional: '+isdef(r) if isdef(r) else 'unassessed'} |")
# tighter tolerances
def hitsT(v,tol): return [n for n,ev in exprs.items() if abs(v-ev)/ev<=tol]
vc=[abs(r['value']) for r in Dc]
random.seed(7)
mu=math.log(res['mu']);sd=res['sd_ln']
W("\n### Tighter tolerances (counts)\n")
W("| tolerance | observed values hitting | lognormal-core baseline | jittered-resample baseline |\n|---|---|---|---|")
for tol in (0.003,0.001):
    ob=sum(1 for v in vc if hitsT(v,tol))
    b1=[sum(1 for _ in vc if hitsT(math.exp(random.gauss(mu,sd)),tol)) for _ in range(300)]
    b2=[sum(1 for v in vc if hitsT(random.choice(vc)*math.exp(random.gauss(0,0.1)),tol)) for _ in range(300)]
    ms=lambda x:(sum(x)/len(x),(sum((y-sum(x)/len(x))**2 for y in x)/len(x))**.5)
    W(f"| {tol*100:.1f}% | {ob} | {ms(b1)[0]:.1f} ± {ms(b1)[1]:.1f} | {ms(b2)[0]:.1f} ± {ms(b2)[1]:.1f} |")
    if tol==0.001: ob001=[ (r['entry'],r['quantity'],r['value']) for r in Dc if hitsT(abs(r['value']),tol)]
W("\nValues within 0.1%: "+'; '.join(f"{e} {esc(q)} = {fmt(v)}" for e,q,v in ob001)+". Of these, E062 0.955 (=3/π), E048 -1.5, E055 -1.5 and -2 are theory-set or closed-form (definitional). The others are empirical values quoted to 2-4 significant digits (e.g. 0.52, 2.6, 1.36), so a 'hit' at 0.1% is within their own rounding and carries no weight. At 0.1% the observed count (11) is within about 1.5 sd of the baselines (≈7 ± 2.6) and falls to 4 if the definitional ones are removed.\n")
# other dimensionless rows not in D (type other)
ex=[r for r in rows if r['type']=='other' and r['units'] in('dimensionless','ratio') and r['value']!=0]
W("### Dimensionless 'other' values (not in the baseline pool; unassessed)\n")
W("| Entry | quantity | value | hits within 1% |\n|---|---|---|---|")
for r in ex:
    h=hitsT(abs(r['value']),0.01)
    if h: W(f"| {r['entry']} ({r['thread']}) | {esc(r['quantity'])} | {fmt(r['value'])} | {', '.join(h)} {('(stated closed form: '+esc(r['unc'])+')') if r['unc'].startswith('=') else ''} |")
W("\nNote: BBLM Λ = 1.573151 (E108) is 0.15% from π/2 = 1.570796 (derived by this index; listed above as 1/2·π). Λ is defined by prime sums in the paper; any link to π/2 would be numerology unless derived. E062's 2π² row is a closed-form coefficient (definitional). Other rows here have no stated closed form.\n")
# ---------- correction chains
W("## Correction chains (final status)\n")
W("Entries whose record contains a correction or retraction, with the correcting entry where the journal names one. Read these before quoting an old number.\n")
W("| Entry | Correction note (from record) | Related |\n|---|---|---|")
for e in ids:
    f=RR[e][1]
    m=[s for s in re.split(r'(?<=[.;])\s+',f) if re.search(r'correct|retract|revis|supersed|later|erratum|wrong',s,re.I)]
    if m: W(f"| {e} | {esc(' '.join(m)[:420])} | {esc(RR[e][5][:100])} |")
W("")
# ---------- threads
W("## Thread glossary\n")
th=collections.OrderedDict()
for e in ids: th.setdefault(thr[e],[]).append(e)
W("| Thread | Subject (first entry's record) | Entries |\n|---|---|---|")
for t,es in sorted(th.items()):
    W(f"| {t} | {esc(RR[es[0]][0][4:] if RR[es[0]][0].startswith(t) else RR[es[0]][0])} | {', '.join(es)} |")
W("")
# ---------- records
cited=collections.defaultdict(set)
for e in ids:
    for x in re.findall(r'E\d{3}',RR[e][5]):
        if x!=e: cited[x].add(e)
W("## Records\n")
W("Fields: ID, date, thread(s), subject; Key findings (final status; corrections named); Structures; Methods/data on box (verified to exist unless marked); Open/unexplained; Related.\n")
def pathblock(e):
    p=paths.get(e,{'ok':[],'missing':[]}); d=collections.OrderedDict()
    for x in p['ok']:
        dd=os.path.dirname(x) or '.'; d.setdefault(dd,[]).append(os.path.basename(x))
    s='; '.join(f"`{k}/`: "+', '.join(v) if k!='.' else ', '.join(v) for k,v in d.items())
    if p['missing']: s+=f" | not found on box: {', '.join('`'+m+'`' for m in p['missing'])}"
    return s
for e in ids:
    subj,find,tags,meth,opn,rel=RR[e]
    ths=[]
    for t in meta[e][2]:
        if t not in ths: ths.append(t)
    same=[x for x in th[thr[e]] if x!=e]
    W(f"### {e} | {meta[e][0]} | {', '.join(ths)}")
    W(f"- **Subject:** {subj}")
    W(f"- **Key findings (final):** {find}")
    W(f"- **Structures:** {tags if tags else 'none tagged'}")
    note=" (journal text cites `data/problems.yaml` and `data/statistics_history.csv`; on the box these are `data/erdos_problems.yaml` and `data/erdos_stats_history.csv`)" if e=='E006' else ''
    W(f"- **Methods / data on box:** {meth}{note}"+(f" Verified present: {pathblock(e)}" if paths.get(e,{}).get('ok') or paths.get(e,{}).get('missing') else ''))
    W(f"- **Open / unexplained:** {opn if opn else 'none recorded'}")
    W(f"- **Related:** {rel}"+(f"; same thread: {', '.join(same)}" if same else '')+(f"; cited by: {', '.join(sorted(cited[e]))}" if cited[e] else ''))
    W("")
open('/workspace/axiom-zero/notes/knowledge-index.md','w').write('\n'.join(L))
# ---------- CSV
DL=lambda r: 'yes' if (r[5] in('exponent','ratio','fraction','corr') or r[4] in('dimensionless','ratio','fraction','correlation')) else 'no'
with open('/workspace/axiom-zero/notes/numbers-index.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['entry','thread','entry_date','quantity','value','uncertainty_or_range','units','type','dimensionless','final_status_after_corrections','unit_free_value','unit_free_conversion_note','range_lo','range_hi'])
    for r in rows:
        uf=r['uf']; ufn=r['ufn']
        if r['type']=='rate' and uf is None and not ufn: ufn='no natural base stated in journal; not converted'
        w.writerow([r['entry'],r['thread'],meta[r['entry']][0],r['quantity'],r['value'],r['unc'],r['units'],r['type'],'yes' if (r['type'] in('exponent','ratio','fraction','corr') or r['units'] in('dimensionless','ratio','fraction','correlation')) else 'no',r['status'],'' if uf is None else uf,ufn,r['lo'],r['hi']])
print('ok',len(L),len(rows))
