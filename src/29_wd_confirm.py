"""Белый карлик 4685207753933299968: Gaia DR4 (G, BP, RP) + независимые DECam и SkyMapper.
Вход: data/main_lc.parquet (28), data/wd_decam_calib.csv (27), data/wd_skymapper.csv (26)
Выход: figures/wd_confirm.png"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np, pandas as pd
SID = 4685207753933299968
g = pd.read_parquet("data/main_lc.parquet"); g = g[g.source_id == SID].sort_values("g_obs_time")
g["yr"] = 2010 + g.g_obs_time / 365.25
quiet = (g.yr < 2015.7) | (g.yr > 2017.5)
fig, ax = plt.subplots(figsize=(10, 4.6))
for col, c, name, ms in (("g_mag", "#257de0", "Gaia G", 4), ("bp_mag", "#00b894", "Gaia BP", 2.5), ("rp_mag", "#f47230", "Gaia RP", 2.5)):
    y = g[col] - g[col][quiet].median()
    ax.plot(g.yr, y, "o", color=c, ms=ms, alpha=1 if ms == 4 else 0.55, mec="none", label=name)
    print(col, "разброс вне события", round(1.4826 * (y[quiet] - y[quiet].median()).abs().median(), 4))
d = pd.read_csv("data/wd_decam_calib.csv")
tgt = {"g": (16.053587, 16.13742, 2016.632), "r": (16.417433, 16.587576, 2016.632), "z": (16.997885, 17.064928, 2019.587)}
for b, (syn, obs, yr) in tgt.items():
    m = d[(d[f"mag_psf_{b}"] < 30) & (d[f"flags_{b}"] == 0)]
    diff = m[f"mag_psf_{b}"] - m[f"{b}_sdss_mag"]; med = diff.median(); mad = 1.4826 * (diff - med).abs().median()
    ex = obs - syn - med
    ax.errorbar([yr], [ex], yerr=[mad], fmt="s", color="#1f1f1f", ms=7, capsize=3, zorder=5,
                label="DECam, 2016 and 2019" if b == "g" else None)
    ax.annotate(f"DECam {b}", (yr, ex), textcoords="offset points", xytext=(9, 4), fontsize=8)
    print(b, round(ex, 3), "+-", round(mad, 3))
s = pd.read_csv("data/wd_skymapper.csv"); s = s[(s.e_mag_psf < 0.02) & (s.flags == 0)]
first = True
for f in "griz":
    q = s[s["filter"] == f]
    if len(q) < 3: continue
    ax.plot(q.year, q.mag_psf - q.mag_psf.median(), "D", color="#8a8a8a", ms=4, mec="none", alpha=0.8,
            label="SkyMapper" if first else None); first = False
ax.axhline(0, color="#c2c2c2", lw=0.8); ax.set_ylim(0.19, -0.09); ax.set_xlim(2014.5, 2022)
ax.set_xlabel("year"); ax.set_ylabel("dimming, mag")
ax.set_title("White dwarf Gaia DR4 4685207753933299968: the 2016 dimming is also seen from the ground", fontsize=10)
ax.legend(fontsize=8, frameon=False, loc="upper right", ncol=2); ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig("figures/wd_confirm.png", dpi=130)
e = g[(g.yr > 2016.5) & (g.yr < 2016.8)]
print(e[["yr", "g_mag", "bp_mag", "rp_mag"]].round(3).to_string()); print("база", g.g_mag[quiet].median(), g.bp_mag[quiet].median(), g.rp_mag[quiet].median())
