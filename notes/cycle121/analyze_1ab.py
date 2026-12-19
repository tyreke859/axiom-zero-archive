#!/usr/bin/env python3
"""Analyze Experiment 1A (5-adic, 7-adic, 2-adic 3n+-1) and 1B (3-adic high-P) + phase drift."""
import math, numpy as np

def parse_out(path):
    records, cur = [], None
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line.startswith("META "):
                kv = dict(x.split("=") for x in line.split()[1:])
                cur = {k: (float(v) if '.' in v else int(v)) for k, v in kv.items()}
                cur["harms"] = {}
                records.append(cur)
            elif line.startswith("HARM ") and cur is not None:
                kv = dict(x.split("=") for x in line.split()[1:])
                cur["harms"][int(kv["k"])] = {x: float(kv[x]) for x in ("A", "C", "S", "phase", "snr")}
    return records

if __name__ == "__main__":
    for label, path in [("EXP 1A", "/workspace/axiom-zero/notes/cycle121/exp1a.out"),
                        ("EXP 1B", "/workspace/axiom-zero/notes/cycle121/exp1b.out")]:
        recs = parse_out(path)
        print(f"=== {label}: {len(recs)} runs ===")
        for r in recs:
            hs = " ".join(f"k{k}={v['A']:.3f}({v['snr']:.1f})" for k, v in sorted(r["harms"].items()))
            print(f"map={r['map']} P={int(r['P']):3d} noise={r['mc_noise']:.3f} | {hs}")
