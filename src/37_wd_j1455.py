"""Белый карлик SDSS J1455+1753 (Gaia DR4 1188363918331170048): событие 2016 года по Gaia и
спокойный блеск по ZTF в 2018-2025 гг. -> figures/wd_j1455.png"""
import pandas as pd, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
S = 1188363918331170048
w = pd.read_parquet("data/wdc_lc2.parquet"); w = w[w.source_id == S].sort_values("g_obs_time"); w["yr"] = 2010 + w.g_obs_time / 365.25
z = pd.read_csv(f"data/ztf_{S}.csv"); z["yr"] = 2000 + (z.mjd - 51544.5) / 365.25
fig, (a, b) = plt.subplots(1, 2, figsize=(12, 3.8), gridspec_kw={"width_ratios": [2.2, 1]})
for f, col, lab in [("zg", "#00b894", "ZTF g"), ("zr", "#f47230", "ZTF r")]:
    g = z[z.filtercode == f]; a.plot(g.yr, g.mag - g.mag.median(), ".", ms=2.5, color=col, alpha=.35, label=lab)
dg = w.g_mag - w.g_mag.median()
a.plot(w.yr, dg, "o", ms=4.5, color="#257de0", label="Gaia G", zorder=5)
a.set_ylim(0.3, -0.12); a.set_xlabel("year"); a.set_ylabel("dimming, mag"); a.legend(frameon=False, ncol=3, fontsize=8, loc="lower right")
a.set_title("SDSS J1455+1753: ten years of data", loc="left", fontsize=10); a.grid(alpha=.25)
e = w[(w.yr > 2015.6) & (w.yr < 2016.8)]
for c, col, lab in [("bp_mag", "#00b894", "BP"), ("rp_mag", "#f47230", "RP")]:
    b.plot(e.yr, e[c] - w[c].median(), ".", ms=6, color=col, alpha=.7, label=lab)
b.plot(e.yr, e.g_mag - w.g_mag.median(), "o-", ms=5, lw=.8, color="#257de0", label="G")
b.set_ylim(0.3, -0.12); b.set_xlabel("year"); b.legend(frameon=False, fontsize=8, loc="lower right"); b.grid(alpha=.25)
b.set_title("The 2016 event", loc="left", fontsize=10)
fig.tight_layout(); fig.savefig("figures/wd_j1455.png", dpi=120)
# цвет события
x = dg.values; base = (w.yr < 2015.9) | (w.yr > 2016.6)
for c in ["bp_mag", "rp_mag"]:
    y = (w[c] - w[c][base].median()).values; ok = np.isfinite(y) & (np.abs(y - x) < 0.15)
    k = np.sum(x[ok] * y[ok]) / np.sum(x[ok] ** 2); rng = np.random.default_rng(0)
    bs = [np.sum(x[ok][i] * y[ok][i]) / np.sum(x[ok][i] ** 2) for i in (rng.integers(0, ok.sum(), ok.sum()) for _ in range(3000))]
    print(c, "наклон к G %.2f ± %.2f" % (k, np.std(bs)))
