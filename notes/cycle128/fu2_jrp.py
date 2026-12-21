#!/usr/bin/env python3
"""FU-2 (H45.7 full follow-up): Pre-tonal 4-voice Renaissance polyphony (JRP Josquin/Dufay) vs Bach 370 chorales."""
import glob, math, os, re
import numpy as np
from scipy.stats import wilcoxon

NOTE_BASE = {'c': 0, 'd': 2, 'e': 4, 'f': 5, 'g': 7, 'a': 9, 'b': 11}
TOKEN_RE = re.compile(r'([a-gA-G]+)([#\-n]*)')

def parse_kern_pitch(tok):
    if not tok or tok == '.' or 'r' in tok or tok.startswith('*') or tok.startswith('=') or tok.startswith('!'):
        return None
    # Skip tied continuations ']' or '_'
    if ']' in tok or '_' in tok:
        return None
    # Take first sub-token if chord
    sub = tok.split(' ')[0]
    m = TOKEN_RE.search(sub)
    if not m:
        return None
    letters, acc = m.group(1), m.group(2)
    ch = letters[0]
    if ch.islower():
        octave = 4 + (len(letters) - 1)
    else:
        octave = 3 - (len(letters) - 1)
    pc = NOTE_BASE[ch.lower()]
    for a in acc:
        if a == '#': pc += 1
        elif a == '-': pc -= 1
    return 12 * (octave + 1) + pc

def parse_4voice_krn(path):
    voices = [[], [], [], []]
    n_kern = 0
    kern_cols = []
    with open(path, 'r', encoding='utf-8', errors='ignore') as f:
        for line in f:
            line = line.rstrip('\n')
            if not line: continue
            if line.startswith('**'):
                cols = line.split('\t')
                kern_cols = [i for i, c in enumerate(cols) if c == '**kern']
                n_kern = len(kern_cols)
                if n_kern != 4:
                    return None
                continue
            if n_kern != 4 or line.startswith('!') or line.startswith('*') or line.startswith('='):
                continue
            cols = line.split('\t')
            if len(cols) < max(kern_cols) + 1:
                continue
            for v_idx, c_idx in enumerate(kern_cols):
                p = parse_kern_pitch(cols[c_idx])
                if p is not None:
                    voices[v_idx].append(p)
    if any(len(v) < 20 for v in voices):
        return None
    return voices  # [Bass, Tenor, Alto, Soprano]

def seq_metrics_rank(seq):
    """Frequency-rank S_inc, tau_rev (3-tier or rank-diff), J10 (3-tier cyclic current)."""
    a = np.asarray(seq, dtype=np.int64)
    # Frequency ranks: 0 = most frequent
    vals, counts = np.unique(a, return_counts=True)
    order = np.argsort(-counts)
    rmap = {int(vals[idx]): r for r, idx in enumerate(order)}
    rk = np.array([rmap[int(x)] for x in a], dtype=np.int64)
    d = np.diff(rk)
    n_pos = int(np.sum(d > 0))
    n_neg = int(np.sum(d < 0))
    n = len(d)
    S = (n_pos - n_neg) / (2.0 * n) if n > 0 else 0.0
    z_S = (n_pos - n_neg) / math.sqrt(n_pos + n_neg) if (n_pos + n_neg) > 0 else 0.0
    # 3-tier: top 1/3 ranks (most frequent = 0), mid = 1, rare = 2
    q1, q2 = np.percentile(rk, [33.333, 66.667])
    t = np.where(rk <= q1, 0, np.where(rk <= q2, 1, 2))
    c = np.zeros((3, 3), dtype=np.int64)
    np.add.at(c, (t[:-1], t[1:]), 1)
    cf = int(c[0, 1] + c[1, 2] + c[2, 0])
    cb = int(c[1, 0] + c[2, 1] + c[0, 2])
    J10 = cf - cb
    z_J = J10 / math.sqrt(cf + cb) if (cf + cb) > 0 else 0.0
    # tau_rev: rank correlation / sign of (rk[t+1] - rk[t]) vs (rk[t] - rk[t-1])?
    # In E165, tau_rev = (P(r_{t-1} < r_t < r_{t+1}) - P(r_{t-1} > r_t > r_{t+1}))?
    # Let's check exact E165 definition: S_inc on raw values, plus 3-step monotonicity tau
    m_up = int(np.sum((rk[:-2] < rk[1:-1]) & (rk[1:-1] < rk[2:])))
    m_dn = int(np.sum((rk[:-2] > rk[1:-1]) & (rk[1:-1] > rk[2:])))
    tau = (m_up - m_dn) / len(rk[:-2]) if len(rk) > 2 else 0.0
    z_tau = (m_up - m_dn) / math.sqrt(m_up + m_dn) if (m_up + m_dn) > 0 else 0.0
    return S, z_S, tau, z_tau, J10, z_J

def analyze_corpus(name, files):
    pieces = []
    for p in files:
        v = parse_4voice_krn(p)
        if v is not None:
            pieces.append((os.path.basename(p), v))
    print(f"\n=== {name}: {len(pieces)} valid 4-voice pieces (out of {len(files)} files) ===")
    vnames = ["Bass", "Tenor", "Alto", "Soprano"]
    for vi, vn in enumerate(vnames):
        # 1. Raw pitch height S_pitch (aggregate transitions across pieces, never crossing piece boundary)
        n_pos = n_neg = n_tot = 0
        # 2. Pooled PC(12), Final-transposed SD(12) (final = last Bass note mod 12), and MIDI
        pc_seqs, sd_seqs, midi_seqs = [], [], []
        for fn, v in pieces:
            seq = np.asarray(v[vi], dtype=np.int64)
            d = np.diff(seq)
            n_pos += int(np.sum(d > 0))
            n_neg += int(np.sum(d < 0))
            n_tot += len(d)
            final_pc = v[0][-1] % 12  # Bass final note mod 12
            pc_seqs.append(seq % 12)
            sd_seqs.append((seq - final_pc) % 12)
            midi_seqs.append(seq)

        S_pitch = (n_pos - n_neg) / (2.0 * n_tot)
        z_pitch = (n_pos - n_neg) / math.sqrt(n_pos + n_neg)

        # Global frequency rank for PC(12), SD(12), MIDI across corpus
        def pooled_rank_stats(seqs):
            all_v = np.concatenate(seqs)
            vals, counts = np.unique(all_v, return_counts=True)
            order = np.argsort(-counts)
            rmap = {int(vals[idx]): r for r, idx in enumerate(order)}
            q1, q2 = np.percentile(np.array([rmap[int(x)] for x in all_v]), [33.333, 66.667])
            np_ = nn_ = nt_ = mu_ = md_ = n3_ = 0
            c = np.zeros((3, 3), dtype=np.int64)
            per_piece_S = []
            for s in seqs:
                rk = np.array([rmap[int(x)] for x in s], dtype=np.int64)
                d = np.diff(rk)
                p_ = int(np.sum(d > 0)); n_ = int(np.sum(d < 0))
                np_ += p_; nn_ += n_; nt_ += len(d)
                per_piece_S.append((p_ - n_) / (2.0 * len(d)))
                mu_ += int(np.sum((rk[:-2] < rk[1:-1]) & (rk[1:-1] < rk[2:])))
                md_ += int(np.sum((rk[:-2] > rk[1:-1]) & (rk[1:-1] > rk[2:])))
                n3_ += max(0, len(rk) - 2)
                t = np.where(rk <= q1, 0, np.where(rk <= q2, 1, 2))
                np.add.at(c, (t[:-1], t[1:]), 1)
            S = (np_ - nn_) / (2.0 * nt_)
            zS = (np_ - nn_) / math.sqrt(np_ + nn_)
            tau = (mu_ - md_) / n3_
            ztau = (mu_ - md_) / math.sqrt(mu_ + md_) if (mu_ + md_) > 0 else 0.0
            cf = int(c[0, 1] + c[1, 2] + c[2, 0])
            cb = int(c[1, 0] + c[2, 1] + c[0, 2])
            J = cf - cb
            zJ = J / math.sqrt(cf + cb) if (cf + cb) > 0 else 0.0
            return S, zS, tau, ztau, J, zJ, np.array(per_piece_S)

        S_pc, zS_pc, t_pc, zt_pc, J_pc, zJ_pc, pp_pc = pooled_rank_stats(pc_seqs)
        S_sd, zS_sd, t_sd, zt_sd, J_sd, zJ_sd, pp_sd = pooled_rank_stats(sd_seqs)
        S_mi, zS_mi, t_mi, zt_mi, J_mi, zJ_mi, pp_mi = pooled_rank_stats(midi_seqs)
        w_stat, w_p = wilcoxon(pp_mi - pp_pc)
        print(f"  {vn:7s} (N={n_tot:6,}) | Pitch: S={S_pitch:+.5f} (z={z_pitch:+6.2f}) | "
              f"SD(12): S={S_sd:+.5f} (z={zS_sd:+5.2f}) tau={t_sd:+.5f} (z={zt_sd:+5.2f}) J10={J_sd:+5d} (z={zJ_sd:+5.2f}) | "
              f"PC->MIDI: S {S_pc:+.4f}->{S_mi:+.4f} (Wilcoxon p={w_p:.2e})")

jrp_files = sorted(glob.glob("/workspace/axiom-zero/notes/cycle128/data/jrp/**/*.krn", recursive=True))
bach_files = sorted(glob.glob("/workspace/axiom-zero/notes/cycle127/data/bach370/kern/*.krn"))
analyze_corpus("JRP Renaissance 4-Voice (Josquin + Dufay)", jrp_files)
analyze_corpus("Bach 370 Chorales (Reference Replication)", bach_files)
