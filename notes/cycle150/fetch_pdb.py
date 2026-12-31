#!/usr/bin/env python3
import json, urllib.request, concurrent.futures, os, time, gzip

ROOT='/workspace/axiom-zero/notes/cycle150/'
ids=json.load(open(ROOT+'ids.json'))['result_set']
ids=[x['identifier'] for x in ids]

def gql(q):
    req=urllib.request.Request('https://data.rcsb.org/graphql',data=json.dumps({'query':q}).encode(),headers={'Content-Type':'application/json'})
    with urllib.request.urlopen(req,timeout=60) as r:
        return json.load(r)

meta=ROOT+'pdb_meta.json'
if not os.path.exists(meta):
    allm=[]
    for i in range(0,len(ids),100):
        batch=json.dumps(ids[i:i+100])
        q='''{ polymer_entities(entity_ids: %s) {
          rcsb_id
          entity_poly { pdbx_seq_one_letter_code_can }
          rcsb_polymer_entity_container_identifiers { auth_asym_ids asym_ids entry_id }
          rcsb_entity_source_organism { ncbi_scientific_name }
        }}''' % batch
        d=gql(q)
        if 'errors' in d:
            print(d['errors'][:2],flush=True)
        allm.extend(d['data']['polymer_entities'])
    json.dump(allm,open(meta,'w'))
else:
    allm=json.load(open(meta))
print('metadata',len(allm),flush=True)

OUT=ROOT+'pdb/'
os.makedirs(OUT,exist_ok=True)

def fetch(m):
    if not m: return 0
    ident=m['rcsb_id']
    path=OUT+ident+'.json.gz'
    if os.path.exists(path): return 1
    cont=m['rcsb_polymer_entity_container_identifiers']
    entry=cont['entry_id']
    chains=cont.get('auth_asym_ids') or []
    if not chains: return 0
    try:
        for chain in chains[:1]:
            if len(chain)!=1: return 0
        chain=chains[0]
        url=f'https://files.rcsb.org/download/{entry}.pdb'
        with urllib.request.urlopen(url,timeout=40) as r:
            txt=r.read().decode('utf8','replace')
        keep=[]
        seen=set()
        for line in txt.splitlines():
            rec=line[:6]
            if rec in ('HELIX ','SHEET '):
                keep.append(line)
            elif rec=='ATOM  ' and line[12:16].strip()=='CA' and line[21:22]==chain:
                keep.append(line[:27])
            elif rec=='ENDMDL':
                break
        with gzip.open(path,'wt') as f:
            json.dump({'id':ident,'entry':entry,'chain':chain,'lines':keep},f)
        return 1
    except Exception as e:
        return 0

ok=0
with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
    for i,v in enumerate(ex.map(fetch,allm)):
        ok+=v
        if (i+1)%100==0: print(i+1,ok,flush=True)
print('done',ok,flush=True)
