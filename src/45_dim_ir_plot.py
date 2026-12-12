"""Оптика Gaia DR4 (+ZTF, если есть) и инфракрасные визиты NEOWISE на одной оси времени.
  python3 src/45_dim_ir_plot.py <source_id> "<title>" out.png [год_от год_до]"""
import sys, os, numpy as np, pandas as pd, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
sid, title, out = int(sys.argv[1]), sys.argv[2], sys.argv[3]
C = dict(g="#1a1a1a", bp="#257de0", rp="#f47230", w1="#00b894", w2="#f2a600")
l = pd.read_parquet("data/allsky_lc.parquet"); l = l[l.source_id == sid].copy(); l["yr"] = 2010 + l.g_obs_time / 365.25
w = pd.read_csv(f"data/neowise_{sid}.csv"); w = w[w.qual_frame > 0]; w["v"] = ((w.mjd - w.mjd.min()) // 100).astype(int)
se = lambda x: 1.4826 * (x - x.median()).abs().median() / np.sqrt(len(x))
g = w.groupby("v").agg(mjd=("mjd", "median"), w1=("w1mpro", "median"), e1=("w1mpro", se), w2=("w2mpro", "median"), e2=("w2mpro", se))
g["yr"] = 2000 + (g.mjd - 51544.5) / 365.25
fig, ax = plt.subplots(2, 1, figsize=(9, 6.2), sharex=True, gridspec_kw=dict(hspace=0.08))
a = ax[0]
for b, lab in (("bp", "Gaia BP"), ("rp", "Gaia RP")):
    a.plot(l.yr, l[b + "_mag"] - l[b + "_mag"].median(), ".", ms=3, color=C[b], alpha=.6, label=lab)
a.plot(l.yr, l.g_mag - l.g_mag.median(), "o", ms=4, color=C["g"], label="Gaia G")
zf = f"data/ztf_{sid}.csv"
if os.path.exists(zf) and os.path.getsize(zf) > 200:
    z = pd.read_csv(zf); z["yr"] = 2000 + (z.mjd - 51544.5) / 365.25
    for f, col in (("zg", C["bp"]), ("zr", C["rp"])):
        q = z[z.filtercode == f]
        if len(q) > 20:
            q = q.assign(b=(q.mjd // 30)); m = q.groupby("b").agg(yr=("yr", "median"), mag=("mag", "median"))
            a.plot(m.yr, m.mag - np.median(m.mag[m.yr > m.yr.max() - 3]), "s", ms=4, mfc="none", color=col, label=f"ZTF {f[1]} (30-day medians)")
a.invert_yaxis(); a.set_ylabel("optical Δ mag"); a.legend(fontsize=8, ncol=5, frameon=False, loc="lower left"); a.grid(alpha=.25); a.set_title(title, fontsize=11, loc="left")
a = ax[1]; quiet = g[g.yr < g.yr.min() + 3] if len(sys.argv) < 7 else g[(g.yr < float(sys.argv[6]))]
for b, lab in (("1", "NEOWISE W1 (3.4 µm)"), ("2", "NEOWISE W2 (4.6 µm)")):
    a.errorbar(g.yr, g["w" + b] - quiet["w" + b].median(), g["e" + b], fmt="o-", ms=5, lw=1, color=C["w" + b], label=lab)
a.axhline(0, color="#888", lw=.6); a.invert_yaxis(); a.set_ylabel("infrared Δ mag"); a.set_xlabel("year"); a.legend(fontsize=8, frameon=False); a.grid(alpha=.25)
if len(sys.argv) > 5: a.set_xlim(float(sys.argv[4]), float(sys.argv[5]))
fig.savefig(out, dpi=140, bbox_inches="tight")
