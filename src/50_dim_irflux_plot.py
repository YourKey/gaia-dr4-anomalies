"""Потускнение + ИК-подъём: Gaia DR4 (G/BP/RP), ZTF (30-дневные медианы), NEOWISE (потоки по визитам, отн. уровня до события).
  python3 src/50_dim_irflux_plot.py <source_id> "<title>" <gaia_lc.parquet> <neo_dir> <год_события> out.png"""
import sys, os, glob, pandas as pd, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
S = int(sys.argv[1]); title, lcf, nd, y0, out = sys.argv[2], sys.argv[3], sys.argv[4], float(sys.argv[5]), sys.argv[6]
C = dict(g="#00b894", bp="#257de0", rp="#f47230")
d = pd.read_parquet(lcf); d = d[(d.source_id == S) & ((d.g_obs_time < 1953) | (d.g_obs_time > 1959))].copy(); d["yr"] = 2010 + d.g_obs_time / 365.25
w = pd.concat([pd.read_csv(f) for f in glob.glob(nd + "/part_*.csv")]); w = w[(w.sid == S) & (w.qual_frame > 0)].copy()
w["v"] = ((w.mjd - 56600) // 100).astype(int); sem = lambda x: x.std() / np.sqrt(len(x))
g = w.groupby("v").agg(mjd=("mjd", "median"), n=("mjd", "size"), f1=("w1flux", "mean"), e1=("w1flux", sem), f2=("w2flux", "mean"), e2=("w2flux", sem)); g = g[g.n >= 5]
g["yr"] = 2000 + (g.mjd - 51544.5) / 365.25; p = g.yr < y0 - 0.3
fig, ax = plt.subplots(2, 1, figsize=(10, 7), sharex=True, gridspec_kw=dict(hspace=0.08))
a = ax[0]; q = d.yr < y0 - 0.3
for k, lab in [("bp", "BP"), ("g", "G"), ("rp", "RP")]:
    ok = d[k + "_flux_over_error"] > 10
    a.plot(d.yr[ok], (d[k + "_mag"] - d[k + "_mag"][q & ok].median())[ok], "o", ms=3.5, color=C[k], label=f"Gaia {lab}", alpha=.85)
zf = f"data/ztf_{S}.csv"
if os.path.exists(zf) and os.path.getsize(zf) > 500:
    z = pd.read_csv(zf); z = z[z.catflags == 0]; z["yr"] = 2000 + (z.mjd - 51544.5) / 365.25; z["b"] = (z.mjd // 30)
    for fc, col in [("zg", C["bp"]), ("zr", C["rp"])]:
        s = z[z.filtercode == fc].groupby("b").agg(yr=("yr", "median"), m=("mag", "median"))
        base = s.m[(s.yr > y0 + 2)].median() if (s.yr > y0 + 2).sum() > 3 else s.m.min()
        a.plot(s.yr, s.m - base, "-", color=col, lw=1.2, alpha=.7, label=f"ZTF {fc[1]} (30 d medians)")
lo, hi = a.get_ylim(); a.set_ylim(max(hi, 0.1), max(lo, -0.15)); a.axhline(0, color="#bbb", lw=.8); a.set_ylabel("Δmag"); a.legend(ncol=5, frameon=False, fontsize=8.5, loc="lower right"); a.set_title(title, fontsize=11)
a = ax[1]
for b, col, lab in [("1", "#257de0", "W1 (3.4 µm)"), ("2", "#f47230", "W2 (4.6 µm)")]:
    n = g["f" + b][p].mean(); a.errorbar(g.yr, g["f" + b] / n, g["e" + b] / n, fmt="o", color=col, ms=5, capsize=2, label=lab)
a.axhline(1, color="#bbb", lw=.8); a.set_ylabel("NEOWISE flux / pre-event mean"); a.set_xlabel("Year"); a.legend(frameon=False, loc="upper left", ncol=2)
for a in ax: a.spines[["top", "right"]].set_visible(False)
ax[0].set_xlim(2013.7, 2026.2 if os.path.exists(zf) else 2024.8)
fig.savefig(out, dpi=130, bbox_inches="tight"); print(out)
