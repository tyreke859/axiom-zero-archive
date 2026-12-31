#!/usr/bin/env python3
import json,gzip,glob,pickle,os,difflib
from collections import Counter,defaultdict
import numpy as np

R='/workspace/axiom-zero/'
O=R+'notes/cycle150/'
AAS='ACDEFGHIKLMNPQRSTVWY'
T3='ALA CYS ASP GLU PHE GLY HIS ILE LYS LEU MET ASN PRO GLN ARG SER THR VAL TRP TYR'.split()
M3=dict(zip(T3,AAS)); M3['MSE']='M'
TRI=np.triu_indices(20,1)
BANDS={'d1':[1],'d2-5':[2,3,4,5],'d6-12':list(range(6,13))}

def segments(labels):
    n=len(labels)
    seg=np.zeros(n,dtype=int)
    for i in range(1,n):
        seg[i]=seg[i-1]+(labels[i]!=labels[i-1])
    st=np.zeros(n,int); en=np.zeros(n,int)
    i=0
    while i<n:
        j=i
        while j+1<n and seg[j+1]==seg[i]: j+=1
        for k in range(i,j+1):
            st[k]=k-i;en[k]=j-k
        i=j+1
    return seg,st,en

def parse():
    meta={m['rcsb_id']:m for m in json.load(open(O+'pdb_meta.json')) if m}
    out=[]; seen=set(); stats=Counter()
    for p in sorted(glob.glob(O+'pdb/*.json.gz')):
        d=json.load(gzip.open(p,'rt'))
        m=meta[d['id']]
        seq="".join((m['entity_poly']['pdbx_seq_one_letter_code_can'] or '').split())
        if not seq or seq in seen:
            stats['duplicate_or_empty']+=1;continue
        seen.add(seq)
        chain=d['chain']
        obs=[];keys=[]
        used=set()
        for line in d['lines']:
            if line.startswith('ATOM'):
                line=line.ljust(80)
                key=(line[22:26],line[26])
                if key in used:continue
                used.add(key)
                obs.append(M3.get(line[17:20], 'X'));keys.append(key)
        if len(obs)<50:
            stats['short_observed']+=1;continue
        sm=difflib.SequenceMatcher(None,seq,''.join(obs),autojunk=False)
        obs_to_seq={}
        for a,b,size in sm.get_matching_blocks():
            for k in range(size):obs_to_seq[b+k]=a+k
        if len(obs_to_seq)<0.8*len(obs):
            stats['bad_alignment']+=1;continue
        keyidx={k:i for i,k in enumerate(keys)}
        labels=['C']*len(seq)
        annotated=0
        for line in d['lines']:
            line=line.ljust(80)
            typ=None
            if line.startswith('HELIX') and line[19]==chain:
                typ='H';a=(line[21:25],line[25]);b=(line[33:37],line[37])
            elif line.startswith('SHEET') and line[21]==chain:
                typ='E';a=(line[22:26],line[26]);b=(line[33:37],line[37])
            if typ:
                if a in keyidx and b in keyidx:
                    ia,ib=keyidx[a],keyidx[b]
                    if ia in obs_to_seq and ib in obs_to_seq:
                        sa,sb=obs_to_seq[ia],obs_to_seq[ib]
                        if 0<=sb-sa<200:
                            for k in range(sa,sb+1): labels[k]=typ
                            annotated+=1
                else:stats['unmapped_annotation']+=1
        if annotated==0:
            stats['no_structure']+=1;continue
        seg,st,en=segments(labels)
        valid=np.zeros(len(seq),bool)
        valid[list(obs_to_seq.values())]=True
        aa=np.array([AAS.index(c) if c in AAS else -1 for c in seq])
        valid &= aa>=0
        valid[:10]=False;valid[-10:]=False
        orgs=m.get('rcsb_entity_source_organism') or []
        org=orgs[0].get('ncbi_scientific_name') if orgs else None
        out.append(dict(id=d['id'],aa=aa,labels=np.array(labels),seg=seg,st=st,en=en,valid=valid,org=org))
    stats['retained']=len(out)
    return out,dict(stats)

def asym(N):
    N=np.asarray(N,dtype=float)
    return ((N-N.T)/max(N.sum(),1e-12))[TRI]

def corr(a,b):
    return float(np.corrcoef(a,b)[0,1])

def proj(pred,obs):
    return float(np.dot(pred,obs)/np.dot(obs,obs))

def fit_model(data,K,context_fns,alphas):
    # Hierarchical empirical emission model; first context is global.
    counts=[defaultdict(lambda:np.zeros(K)) for _ in context_fns]
    for s in data:
        for i,a in enumerate(s['x']):
            if not s['valid'][i]:continue
            for c,f in zip(counts,context_fns):
                c[f(s,i)][a]+=1
    cache={}
    def get(s,i):
        key=tuple(f(s,i) for f in context_fns)
        if key in cache:return cache[key]
        p=np.ones(K)/K
        for lev,c in enumerate(counts):
            n=c.get(key[lev])
            if n is not None:
                al=alphas[lev]
                p=(n+al*p)/(n.sum()+al)
        cache[key]=p
        return p
    return get

def expected(data,get,bands=BANDS):
    K=None
    sums={}
    for s in data:
        P=np.array([get(s,i) for i in range(len(s['x']))])
        if K is None:
            K=P.shape[1]
            sums={b:np.zeros((K,K)) for b in bands}
        v=s['valid']
        for b,ds in bands.items():
            for d in ds:
                if len(P)<=d:continue
                ok=v[:-d]&v[d:]
                sums[b]+=P[:-d][ok].T@P[d:][ok]
    return sums

def observed(data,K,bands=BANDS,split=False):
    if not split:
        sums={b:np.zeros((K,K)) for b in bands}
    else:
        sums={c:{b:np.zeros((K,K)) for b in bands} for c in ['within_H','within_E','within_C','cross','within']}
    for s in data:
        x=s['x'];v=s['valid']
        for b,ds in bands.items():
            for d in ds:
                if len(x)<=d:continue
                ok=v[:-d]&v[d:]
                a=x[:-d];bb=x[d:]
                if not split:
                    sums[b]+=np.bincount(a[ok]*K+bb[ok],minlength=K*K).reshape(K,K)
                else:
                    same=s['seg'][:-d]==s['seg'][d:]
                    masks={'cross':ok&~same,'within':ok&same}
                    if 'labels' in s:
                        for t in 'HEC':
                            masks['within_'+t]=ok&same&(s['labels'][:-d]==t)
                    for c,m in masks.items():
                        sums[c][b]+=np.bincount(a[m]*K+bb[m],minlength=K*K).reshape(K,K)
    return sums

def f_global(s,i):return 0
def f_state(s,i):return str(s['labels'][i])
def f_start(s,i):return (str(s['labels'][i]),min(int(s['st'][i]),4))
def f_both(s,i):return (str(s['labels'][i]),min(int(s['st'][i]),4),min(int(s['en'][i]),4))

def main():
    data,stats=parse()
    print(stats)
    for s in data:s['x']=s['aa']
    data=sorted(data,key=lambda s:s['id'])
    train=data[::2];test=data[1::2]
    counts=pickle.load(open(R+'notes/cycle149/counts.pkl','rb'))
    ref={b:np.mean([asym(counts[sp]['counts']['+0'][b]) for sp in counts],axis=0) for b in BANDS}
    obs=observed(test,20)
    split=observed(test,20,split=True)
    state=fit_model(train,20,[f_global,f_state],[1,20])
    struct=fit_model(train,20,[f_global,f_state,f_both],[1,20,30])
    ps=expected(test,state);pb=expected(test,struct)

    # Control: shuffle the structural context vectors within each chain,
    # preserving composition-context association only by destroying order later.
    rng=np.random.default_rng(150)
    rev=[]
    for s in test:
        q=dict(s)
        for k in ['x','labels','seg','st','en','valid']:q[k]=s[k][::-1]
        # Reverse structural coordinates themselves: swap start/end distances,
        # i.e. mirror the structure and retain original residue? 
        rev.append(q)
    # Mirror control: apply learned emissions to structures whose start and end are exchanged.
    def mirror_get(s,i):
        return struct_mirror(s,i)
    struct_mirror_cache={}
    def struct_mirror(s,i):
        q=dict(s)
        q['st']=s['st'];q['en']=s['en']
        return struct({'labels':np.array([s['labels'][i]]),'st':np.array([s['en'][i]]),'en':np.array([s['st'][i]])},0)

    # A simpler model trained label: estimate directional contribution by boundary proximity.
    result={'stats':stats,'n_train':len(train),'n_test':len(test),
            'residues':int(sum(s['valid'].sum() for s in data)),
            'organisms':len(set(s['org'] for s in data)), 'bands':{}}
    mirror=expected(test,mirror_get)
    for b in BANDS:
        o=asym(obs[b]);p=asym(pb[b]);p0=asym(ps[b]);r=ref[b]
        row=dict(obs_vs_ref=corr(o,r),state_vs_obs=corr(p0,o),state_vs_ref=corr(p0,r),
                 struct_vs_obs=corr(p,o),struct_vs_ref=corr(p,r),
                 projection_struct_on_obs=proj(p,o),projection_struct_on_ref=proj(p,r),
                 mirror_vs_obs=corr(asym(mirror[b]),o),classes={})
        total=obs[b].sum()
        for c in ['within_H','within_E','within_C','cross','within']:
            N=split[c][b]
            if N.sum()==0:continue
            v=asym(N)
            contrib=((N-N.T)/total)[TRI]
            row['classes'][c]=dict(pair_fraction=float(N.sum()/total),
                contribution_to_ref=proj(contrib,r),
                correlation_with_ref=corr(v,r))
        result['bands'][b]=row
    # Per proteome and per lag, for a more detailed check.
    result['per_species']={b:{sp:corr(asym(pb[b]),asym(counts[sp]['counts']['+0'][b])) for sp in counts} for b in BANDS}
    lags={str(d):[d] for d in range(1,21)}
    ol=observed(test,20,lags);pl=expected(test,struct,lags)
    result['lags']={d:dict(corr=corr(asym(pl[d]),asym(ol[d])),projection=proj(asym(pl[d]),asym(ol[d]))) for d in lags}
    json.dump(result,open(O+'proteins.json','w'),indent=2)
    pickle.dump(dict(obs=obs,pb=pb,ps=ps,ref=ref,split=split),open(O+'protein_arrays.pkl','wb'))
    pickle.dump(data,open(O+'protein_data.pkl','wb'))
    print(json.dumps(result,indent=1))

if __name__=='__main__':main()
