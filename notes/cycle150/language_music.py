#!/usr/bin/env python3
import sys,glob,re,json,pickle
from collections import Counter,defaultdict
import numpy as np
sys.path.insert(0,'/workspace/axiom-zero/notes/cycle150')
from proteins import fit_model,expected,observed,BANDS,R,O,corr

def av(N):
    N=np.asarray(N,float)
    t=np.triu_indices(N.shape[0],1)
    return ((N-N.T)/max(N.sum(),1))[t]

def make(x,ph):
    x=np.asarray(x,int);ph=np.asarray(ph,int)
    n=len(x)
    st=np.zeros(n,int);en=np.zeros(n,int)
    for i in range(1,n):
        st[i]=0 if ph[i]!=ph[i-1] else st[i-1]+1
    for i in range(n-2,-1,-1):
        en[i]=0 if ph[i]!=ph[i+1] else en[i+1]+1
    return dict(x=x,seg=ph,labels=np.array(['H']*n),st=st,en=en,valid=np.ones(n,bool))

NOTE={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def music():
    out=[]
    for p in sorted(glob.glob(R+'notes/cycle127/data/bach370/kern/*.krn')):
        tonic=None
        voices=[[] for _ in range(4)]
        phases=[0]*4
        for line in open(p,encoding='utf8'):
            if line.startswith('!'):continue
            fs=line.rstrip('\n').split('\t')
            if len(fs)!=4:
                fs=line.rstrip().split('\t')
            if len(fs)!=4:
                # No spine splits expected in this collection; skip unexpected lines.
                if any(f.startswith('*') and ('^' in f or f=='*v') for f in fs):
                    raise ValueError('spine split '+p)
                continue
            for f in fs:
                mt=re.fullmatch(r'\*([A-Ga-g])([#-]*):',f)
                if mt:
                    tonic=(NOTE[mt.group(1).upper()]+mt.group(2).count('#')-mt.group(2).count('-'))%12
            if fs[0].startswith(('=','*')):continue
            for v,f in enumerate(fs):
                if f in ('.','') or tonic is None:continue
                f=f.split(' ')[0]
                if 'r' in f or 'q' in f:continue
                mn=re.search(r'([A-Ga-g]+)',f)
                if not mn:continue
                acc=f[mn.end():]
                ac=re.match(r'[#-]*',acc).group()
                pitch=(NOTE[mn.group()[0].upper()]+ac.count('#')-ac.count('-')-tonic)%12
                voices[v].append((pitch,phases[v]))
                if ';' in f:phases[v]+=1
        for v in range(4):
            if len(voices[v])>20:
                s=make([a for a,b in voices[v]],[b for a,b in voices[v]])
                s['group']=p;s['voice']=v
                out.append(s)
    return out

def prose(files):
    books=[]
    NL=chr(10)
    for p in files:
        txt=open(p,encoding='utf8',errors='replace').read()
        a=txt.find('*** START OF')
        if a>=0: txt=txt[txt.find(NL,a)+1:]
        b=txt.find('*** END OF')
        if b>=0: txt=txt[:b]
        txt=txt[:1000000].replace(NL+NL,'. ')
        sentences=[]
        for se in re.split(r'[.!?]+',txt):
            ws=re.findall(r"[^\W\d_]+",se.lower(),flags=re.UNICODE)
            if len(ws)>=3: sentences.append(ws)
        books.append(sentences)
    return books

def encode(books,trainidx):
    c=Counter()
    for i in trainidx:
        for s in books[i]: c.update(s)
    # 20 most frequent words separate; remaining words grouped by frequency rank.
    words={w:i for i,(w,_) in enumerate(c.most_common())}
    def code(w):
        r=words.get(w,10**9)
        if r<12:return r
        if r<30:return 12
        if r<100:return 13
        if r<300:return 14
        if r<1000:return 15
        if r<3000:return 16
        return 17
    out=[]
    for book in books:
        x=[];ph=[]
        for j,s in enumerate(book):
            x.extend(code(w) for w in s);ph.extend([j]*len(s))
        out.append(make(x,ph))
    return out

def f0(s,i):return 0
def f1(s,i):
    def b(n):
        if n<8:return int(n)
        if n<12:return 8
        if n<20:return 9
        return 10
    return (b(s['st'][i]),b(s['en'][i]))

def evaluate(name,train,test,K):
    model=fit_model(train,K,[f0,f1],[1,30])
    obs=observed(test,K); pred=expected(test,model)
    tro=observed(train,K)
    split=observed(test,K,split=True)
    res={'train_symbols':int(sum(len(s['x']) for s in train)),
         'test_symbols':int(sum(len(s['x']) for s in test)),'bands':{}}
    for b in BANDS:
        o=av(obs[b]);p=av(pred[b]);t=av(tro[b])
        row={'model_vs_test':corr(p,o),'train_vs_test':corr(t,o),
             'residual_fraction':float(np.sum((o-p)**2)/np.sum(o**2)),
             'explained_projection':float(np.dot(p,o)/np.dot(o,o))}
        for c in ['within','cross']:
            N=split[c][b]
            row[c+'_pair_fraction']=float(N.sum()/obs[b].sum())
            row[c+'_correlation']=corr(av(N),o) if N.sum()>0 and np.std(av(N))>0 else None
        res['bands'][b]=row
    print(name,json.dumps(res),flush=True)
    return res

def main():
    results={}
    mu=music()
    groups=sorted(set(s['group'] for s in mu))
    tr=set(groups[::2])
    results['bach']=evaluate('bach',[s for s in mu if s['group'] in tr],[s for s in mu if s['group'] not in tr],12)
    by=defaultdict(list)
    for p in sorted(glob.glob(R+'notes/cycle126/data/books/*.txt')):
        by[p.split('/')[-1].split('_')[0]].append(p)
    en=sorted(glob.glob(R+'notes/cycle119/pg*.txt'))
    by['en']=en
    for lang,files in sorted(by.items()):
        files=list(dict.fromkeys(files))
        if len(files)<2:continue
        books=prose(files)
        ti=list(range(0,len(files),2)); vi=list(range(1,len(files),2))
        enc=encode(books,ti)
        results[lang]=evaluate(lang,[enc[i] for i in ti],[enc[i] for i in vi],18)
        results[lang]['books']=[p.replace(R,'') for p in files]
    json.dump(results,open(O+'language_music.json','w'),indent=2)

if __name__=='__main__':main()
