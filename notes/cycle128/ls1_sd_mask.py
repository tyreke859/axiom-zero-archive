#!/usr/bin/env python3
"""LS-1 (H45.6 closure): Non-SD Bacteroides thetaiotaomicron & 4-mer Shine-Dalgarno masking."""
import math, random
from collections import Counter, defaultdict
import numpy as np

CODON_TABLE = {
    'TTT':'F','TTC':'F','TTA':'L','TTG':'L','CTT':'L','CTC':'L','CTA':'L','CTG':'L',
    'ATT':'I','ATC':'I','ATA':'I','ATG':'M','GTT':'V','GTC':'V','GTA':'V','GTG':'V',
    'TCT':'S','TCC':'S','TCA':'S','TCG':'S','AGT':'S','AGC':'S','CCT':'P','CCC':'P',
    'CCA':'P','CCG':'P','ACT':'T','ACC':'T','ACA':'T','ACG':'T','GCT':'A','GCC':'A',
    'GCA':'A','GCG':'A','TAT':'Y','TAC':'Y','TAA':'*','TAG':'*','TGA':'*','CAT':'H',
    'CAC':'H','CAA':'Q','CAG':'Q','AAT':'N','AAC':'N','AAA':'K','AAG':'K','GAT':'D',
    'GAC':'D','GAA':'E','GAG':'E','TGT':'C','TGC':'C','TGG':'W','CGT':'R','CGC':'R',
    'CGA':'R','CGG':'R','AGA':'R','AGG':'R','GGT':'G','GGC':'G','GGA':'G','GGG':'G',
}
SD_4MERS = ("GGAG", "GAGG", "AGGA", "GGGA")

def load_cds(path, max_genes=None):
    genes = []
    seq = []
    with open(path) as f:
        for line in f:
            if line.startswith('>'):
                if seq:
                    s = "".join(seq).upper()
                    if len(s) % 3 == 0 and len(s) >= 150:
                        codons = [s[i:i+3] for i in range(0, len(s), 3)]
                        if all(c in CODON_TABLE for c in codons):
                            # Strip 30 N-term and 10 C-term codons (same as Cycle 127)
                            interior = codons[30:-10]
                            if len(interior) >= 20 and all(CODON_TABLE[c] != '*' for c in interior):
                                genes.append(interior)
                seq = []
            else:
                seq.append(line.strip())
    if seq:
        s = "".join(seq).upper()
        if len(s) % 3 == 0 and len(s) >= 150:
            codons = [s[i:i+3] for i in range(0, len(s), 3)]
            if all(c in CODON_TABLE for c in codons):
                interior = codons[30:-10]
                if len(interior) >= 20 and all(CODON_TABLE[c] != '*' for c in interior):
                    genes.append(interior)
    if max_genes and len(genes) > max_genes:
        rng = random.Random(128)
        genes = rng.sample(genes, max_genes)
    return genes

def has_sd(c1, c2):
    hex6 = c1 + c2
    return any(m in hex6 for m in SD_4MERS)

def analyze_genome(name, path, max_genes=None):
    genes = load_cds(path, max_genes)
    # Global codon frequency rank
    cnt = Counter()
    for g in genes:
        cnt.update(g)
    rank = {c: i for i, (c, _) in enumerate(cnt.most_common())}

    # Pair counts
    pairs = Counter()
    for g in genes:
        for i in range(len(g) - 1):
            pairs[(g[i], g[i+1])] += 1

    def S_from_pairs(pair_dict, filter_fn=None):
        np_ = nn_ = nt_ = 0
        for (c1, c2), k in pair_dict.items():
            if filter_fn and not filter_fn(c1, c2):
                continue
            r1, r2 = rank[c1], rank[c2]
            if r2 > r1: np_ += k
            elif r2 < r1: nn_ += k
            nt_ += k
        S = (np_ - nn_) / (2.0 * nt_) if nt_ > 0 else 0.0
        z = (np_ - nn_) / math.sqrt(np_ + nn_) if (np_ + nn_) > 0 else 0.0
        return S, z, nt_

    # Specific pairs
    def pair_asym(a, b):
        ab, ba = pairs[(a, b)], pairs[(b, a)]
        z = (ab - ba) / math.sqrt(ab + ba) if (ab + ba) > 0 else 0.0
        ratio = ab / ba if ba > 0 else float('inf')
        return ab, ba, ratio, z

    gaa_gag = pair_asym('GAA', 'GAG')
    ggc_ggg = pair_asym('GGC', 'GGG')
    gga_ggg = pair_asym('GGA', 'GGG')
    ctg_ttg = pair_asym('CTG', 'TTG')

    S_all, z_all, n_all = S_from_pairs(pairs)
    S_all_nosd, z_all_nosd, n_all_nosd = S_from_pairs(pairs, lambda a, b: not has_sd(a, b))
    S_same, z_same, n_same = S_from_pairs(pairs, lambda a, b: CODON_TABLE[a] == CODON_TABLE[b])
    S_same_nosd, z_same_nosd, n_same_nosd = S_from_pairs(pairs, lambda a, b: CODON_TABLE[a] == CODON_TABLE[b] and not has_sd(a, b))

    # 3-1 dinucleotide-preserving null WITH AND WITHOUT SD masking (20 perms)
    rng = random.Random(12801)
    null_S, null_S_nosd = [], []
    # Pre-bucket per gene by (AA_i, b1_i, b1_{i+1})? Wait: preserving 3-1 dinucleotide means
    # shuffling codons within (AA_i, b1_{i+1})? No, exact 3-1 preservation requires b3_i fixed or
    # shuffling within (AA_i, b1_i, b3_i) — wait: in Cycle 127, buckets were (AA_i, b1_i, b1_{i+1})?
    # No! If b3_i changes, the 3-1 junction (b3_i, b1_{i+1}) changes UNLESS b1_{i+1} is the same for all swapped slots!
    # Yes! Swapping two positions i, j with the same (AA, b1_next) preserves the multiset of (b3, b1_next) pairs AND b1_i is preserved if same AA (except Leu/Arg/Ser where b1 can vary, so bucket by (AA_i, b1_i, b1_{i+1}) preserves EVERY 3-1 junction (b3_i, b1_{i+1}) AND (b3_{i-1}, b1_i) EXACTLY!).
    for _ in range(10):
        np_ = nn_ = nt_ = 0
        np2 = nn2 = nt2 = 0
        for g in genes:
            L = len(g)
            buckets = defaultdict(list)
            for i in range(L - 1):
                buckets[(CODON_TABLE[g[i]], g[i][0], g[i+1][0])].append(i)
            g2 = list(g)
            for idxs in buckets.values():
                if len(idxs) > 1:
                    vals = [g[i] for i in idxs]
                    rng.shuffle(vals)
                    for i, v in zip(idxs, vals):
                        g2[i] = v
            for i in range(L - 1):
                c1, c2 = g2[i], g2[i+1]
                r1, r2 = rank[c1], rank[c2]
                if r2 > r1: np_ += 1
                elif r2 < r1: nn_ += 1
                nt_ += 1
                if not has_sd(c1, c2):
                    if r2 > r1: np2 += 1
                    elif r2 < r1: nn2 += 1
                    nt2 += 1
        null_S.append((np_ - nn_) / (2.0 * nt_))
        null_S_nosd.append((np2 - nn2) / (2.0 * nt2))

    z31 = (S_all - np.mean(null_S)) / np.std(null_S, ddof=1)
    z31_nosd = (S_all_nosd - np.mean(null_S_nosd)) / np.std(null_S_nosd, ddof=1)

    print(f"\n=== {name} (n_genes={len(genes):,}, n_pairs={n_all:,}) ===")
    print(f"  GAA->GAG vs GAG->GAA: {gaa_gag[0]:,} vs {gaa_gag[1]:,} (ratio={gaa_gag[2]:.2f}, z={gaa_gag[3]:+.2f})")
    print(f"  GGC->GGG vs GGG->GGC: {ggc_ggg[0]:,} vs {ggc_ggg[1]:,} (ratio={ggc_ggg[2]:.2f}, z={ggc_ggg[3]:+.2f})")
    print(f"  GGA->GGG vs GGG->GGA: {gga_ggg[0]:,} vs {gga_ggg[1]:,} (ratio={gga_ggg[2]:.2f}, z={gga_ggg[3]:+.2f})")
    print(f"  CTG->TTG vs TTG->CTG: {ctg_ttg[0]:,} vs {ctg_ttg[1]:,} (ratio={ctg_ttg[2]:.2f}, z={ctg_ttg[3]:+.2f})")
    print(f"  Same-AA: raw S={S_same:+.5f} (z={z_same:+.2f}, n={n_same:,}) | SD-masked S={S_same_nosd:+.5f} (z={z_same_nosd:+.2f}, n={n_same_nosd:,})")
    print(f"  All pairs: raw S={S_all:+.5f} (z31={z31:+.2f}) | SD-masked S={S_all_nosd:+.5f} (z31_nosd={z31_nosd:+.2f}, masked={(1-n_all_nosd/n_all)*100:.2f}%)")

genomes = [
    ("E. coli K-12 (SD+ Gram-)", "/workspace/axiom-zero/notes/cycle126/data/ecoli_cds.fna", None),
    ("B. thetaiotaomicron (NON-SD Bacteroidetes)", "/workspace/axiom-zero/notes/cycle128/data/btheta_cds.fna", None),
    ("B. subtilis 168 (SD+ Gram+)", "/workspace/axiom-zero/notes/cycle127/data/bsubtilis_cds.fna", None),
    ("M. jannaschii (Archaea)", "/workspace/axiom-zero/notes/cycle127/data/mjannaschii_cds.fna", None),
    ("H. volcanii (Archaea)", "/workspace/axiom-zero/notes/cycle127/data/hvolcanii_cds.fna", None),
    ("H. sapiens (Eukarya, 3000 genes)", "/workspace/axiom-zero/notes/cycle127/data/hsapiens_ccds.fna", 3000),
]
for nm, pth, mg in genomes:
    analyze_genome(nm, pth, mg)
