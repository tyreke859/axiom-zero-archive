"""T08: genetic-code error minimisation. Reproduce Haig&Hurst 1991 (MS) and Freeland&Hurst 1998 (weighted MS),
then probe sensitivity to cost function and to the 'distance to optimum'. Run: ../../.venv/bin/python gc_ms.py"""
import numpy as np, itertools, sys
B='UCAG'
aa_by_codon=("FFLLSSSSYY**CC*W" "LLLLPPPPHHQQRRRR" "IIIMTTTTNNKKSSRR" "VVVVAAAADDEEGGGG")
codons=[a+b+c for a in B for b in B for c in B]
code=dict(zip(codons,aa_by_codon))
# Woese et al. polar requirement, as tabulated in Woese, Olsen, Ibba & Soll 2000 MMBR Table 1 (PMC98992)
PR=dict(F=5.0,S=7.5,Y=5.4,C=4.8,W=5.2,L=4.9,P=6.6,H=8.4,R=9.1,Q=8.6,I=4.9,T=6.6,N=10.0,K=10.1,M=5.3,V=5.6,A=7.0,D=13.0,E=12.5,G=7.9)
# Kyte-Doolittle hydropathy, Biopython ProtParamData.kd
KD={"A": 1.8, "R": -4.5, "N": -3.5, "D": -3.5, "C": 2.5,"Q": -3.5, "E": -3.5, "G": -0.4, "H": -3.2, "I": 4.5,
    "L": 3.8, "K": -3.9, "M": 1.9, "F": 2.8, "P": -1.6,"S": -0.8, "T": -0.7, "W": -0.9, "Y": -1.3, "V": 4.2}
AAS=sorted(PR)  # 20 amino acids = 20 blocks
pur=set('AG')
def is_ts(x,y): return (x in pur)==(y in pur)
# weights: FH98 (via arXiv 2510.10871 Table 1): pos1 ts1 tv.5; pos2 ts.5 tv.1; pos3 ts1 tv1
W_FH={(0,True):1,(0,False):.5,(1,True):.5,(1,False):.1,(2,True):1,(2,False):1}
def pair_matrix(weights=None,positions=(0,1,2)):
    """C[i,j] = summed weight of ordered single-base changes from block i to block j (stops excluded)."""
    C=np.zeros((20,20)); tot=0
    for c in codons:
        a=code[c]
        if a=='*': continue
        for p in positions:
            for b in B:
                if b==c[p]: continue
                d=c[:p]+b+c[p+1:]; a2=code[d]
                if a2=='*': continue
                w=1 if weights is None else weights[(p,is_ts(c[p],b))]
                C[AAS.index(a),AAS.index(a2)]+=w; tot+=w
    return C/tot
def ms(C,x):  # x: (...,20) property value assigned to each block
    x=np.asarray(x,float); d=x[...,:,None]-x[...,None,:]
    return (C*d**2).sum(axis=(-1,-2))
def ms_abs(C,x):
    x=np.asarray(x,float); d=x[...,:,None]-x[...,None,:]
    return (C*np.abs(d)).sum(axis=(-1,-2))
def null_sample(C,prop,N,rng,f=ms,chunk=200000):
    v=np.array([prop[a] for a in AAS]); out=[]
    for s in range(0,N,chunk):
        n=min(chunk,N-s); perm=np.argsort(rng.random((n,20)),axis=1)
        out.append(f(C,v[perm]))
    return np.concatenate(out)
if __name__=='__main__':
    rng=np.random.default_rng(20261101)
    N=int(sys.argv[1]) if len(sys.argv)>1 else 1_000_000
    for name,prop in [('PR',PR),('KD',KD)]:
        v=np.array([prop[a] for a in AAS])
        print(name,'natural MS1,MS2,MS3,MS0 =',[round(float(ms(pair_matrix(positions=(p,)),v)),2) for p in (0,1,2)],round(float(ms(pair_matrix(),v)),2))
    for label,Wt in [('unweighted',None),('FH98-weighted',W_FH)]:
        C=pair_matrix(Wt)
        for name,prop in [('PR',PR),('KD',KD)]:
            for fn,f in [('sq',ms),('abs',ms_abs)]:
                v=np.array([prop[a] for a in AAS]); nat=f(C,v); s=null_sample(C,prop,N,rng,f)
                k=int((s<nat).sum()); z=(nat-s.mean())/s.std()
                print(f'{label:14s} {name} {fn}: natural={nat:.4f} null mean={s.mean():.4f} sd={s.std():.4f} z={z:.2f}  better={k}/{N} (p={k/N:.2e})')
