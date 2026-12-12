"""Кривые блеска Gaia DR4 кандидатов-белых карликов: python3 src/36_wd_cands_plot.py вход.parquet выход.png"""
import sys, pandas as pd, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
d = pd.read_parquet(sys.argv[1]); ids = sorted(d.source_id.unique()); n = len(ids)
nc = 2 if n > 1 else 1; nr = (n + nc - 1) // nc
fig, ax = plt.subplots(nr, nc, figsize=(7 * nc, 2.9 * nr), squeeze=False)
for a, i in zip(ax.flat, ids):
    w = d[d.source_id == i].sort_values("g_obs_time"); yr = 2010 + w.g_obs_time / 365.25
    for c, col, lab in [("bp_mag", "#257de0", "BP"), ("rp_mag", "#f47230", "RP"), ("g_mag", "#222222", "G")]:
        v = w[c] - np.nanmedian(w[c]); a.plot(yr, v, "o" if c == "g_mag" else ".", ms=4 if c == "g_mag" else 3, color=col, alpha=1 if c == "g_mag" else .45, label=lab)
    g = w.g_mag - np.nanmedian(w.g_mag); a.set_ylim(max(g.max() * 1.3, 0.05), min(g.min() * 1.3, -0.03))
    a.set_title(f"{i}   G = {np.nanmedian(w.g_mag):.2f}", fontsize=9, loc="left"); a.grid(alpha=.25); a.set_ylabel("Δ mag")
ax.flat[0].legend(fontsize=7, ncol=3, frameon=False)
for a in ax.flat[n:]: a.axis("off")
fig.tight_layout(); fig.savefig(sys.argv[2], dpi=110)
