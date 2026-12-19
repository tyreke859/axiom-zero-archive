#!/usr/bin/env python3
"""LS-2: Global earthquake inter-event spectral rigidity F(L) (raw vs space-time declustered)."""
import csv, glob, math
from datetime import datetime
import numpy as np

def haversine_km(lat1, lon1, lat2, lon2):
    R = 6371.0
    dlat, dlon = math.radians(lat2 - lat1), math.radians(lon2 - lon1)
    a = math.sin(dlat/2)**2 + math.cos(math.radians(lat1))*math.cos(math.radians(lat2))*math.sin(dlon/2)**2
    return 2 * R * math.asin(min(1.0, math.sqrt(a)))

def fano_curve(times, Ls=(0.5, 1.0, 2.0, 5.0, 10.0, 20.0)):
    ts = np.sort(np.asarray(times, dtype=np.float64))
    u = (ts - ts[0]) * (len(ts) - 1) / (ts[-1] - ts[0])
    out = {}
    for L in Ls:
        n_win = int(u[-1] // L)
        counts, _ = np.histogram(u, bins=np.arange(n_win + 1) * L)
        out[L] = float(np.var(counts, ddof=1) / np.mean(counts))
    return out

if __name__ == "__main__":
    events = []
    for path in sorted(glob.glob("/workspace/axiom-zero/notes/cycle100/glob_*.csv")):
        with open(path) as f:
            for row in csv.DictReader(f):
                try:
                    t = datetime.fromisoformat(row["time"].replace("Z", "+00:00")).timestamp() / 86400.0
                    events.append((t, float(row["latitude"]), float(row["longitude"]), float(row["mag"])))
                except: pass
    events.sort(key=lambda e: e[0])
    mainshocks, window = [], []
    for ev in events:
        t, lat, lon, mag = ev
        window = [w for w in window if t - w[0] <= 30.0]
        is_after = any(w[3] >= mag and abs(lat - w[1]) < 2.2 and haversine_km(lat, lon, w[1], w[2]) <= 200.0 for w in window)
        window.append(ev)
        if not is_after: mainshocks.append(ev)
    print("Raw F(L):", {L: round(v, 3) for L, v in fano_curve([e[0] for e in events]).items()})
    print("Declustered F(L):", {L: round(v, 3) for L, v in fano_curve([e[0] for e in mainshocks]).items()})
