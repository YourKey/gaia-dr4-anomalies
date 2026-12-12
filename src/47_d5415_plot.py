"""Gaia 5415437921806122880: резкое потускнение 2016 г. и стойкий ИК-подъём. Gaia DR4 + SkyMapper DR4 + NEOWISE (потоки, контрольная звезда).
  python3 src/47_d5415_plot.py -> out/d5415.png"""
import pandas as pd, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
S = 5415437921806122880
C = dict(g="#00b894", bp="#257de0", rp="#f47230", w1="#257de0", w2="#f47230", ctl="#9aa0a6")
lc = pd.read_parquet("data/allsky_lc.parquet"); d = lc[lc.source_id == S].copy()
d = d[(d.g_obs_time < 1953) | (d.g_obs_time > 1959)]; d["yr"] = 2010 + d.g_obs_time / 365.25
q = d.yr < 2016.1
def visits(f, ra0, dec0):
    w = pd.read_csv(f); w = w[(np.hypot((w.ra - ra0) * np.cos(np.radians(dec0)), w.dec - dec0) * 3600 < 3) & (w.qual_frame > 0)].copy()
    w["v"] = ((w.mjd - w.mjd.min()) // 100).astype(int); sem = lambda x: x.std() / np.sqrt(len(x))
    g = w.groupby("v").agg(mjd=("mjd", "median"), f1=("w1flux", "mean"), e1=("w1flux", sem), f2=("w2flux", "mean"), e2=("w2flux", sem))
    g["yr"] = 2000 + (g.mjd - 51544.5) / 365.25; p = g.yr < 2016.1
    for b in "12":
        n = g["f" + b][p].mean(); g["r" + b] = g["f" + b] / n; g["s" + b] = g["e" + b] / n
    return g
t = visits(f"data/neowise_full_{S}.csv", 152.402166, -43.375075); c = visits("data/neowise_full_ctrl5415.csv", 152.399463, -43.371779)
sm = pd.read_csv(f"data/skymapper_{S}.csv"); sm["filter"] = sm["filter"].str.strip(); sm = sm[sm["filter"].isin(list("gri")) & (sm["flags"] == 0)]
fig, ax = plt.subplots(3, 1, figsize=(10, 9.5), sharex=True, gridspec_kw=dict(height_ratios=[1.3, 0.8, 1.1], hspace=0.08))
a = ax[0]
for k, lab in [("bp", "BP"), ("g", "G"), ("rp", "RP")]:
    a.plot(d.yr, d[k + "_mag"] - d[k + "_mag"][q].median(), "o", ms=3.5, color=C[k], label=f"Gaia {lab}", alpha=.85)
a.set_ylim(1.08, -0.15); a.axhline(0, color="#bbb", lw=.8); a.set_ylabel("Δmag (Gaia DR4)"); a.legend(ncol=3, frameon=False, loc="lower right")
a.set_title("Gaia DR4 5415437921806122880 (K0 V, 1.2 kpc): abrupt dimming in 2016 and lasting mid-infrared brightening", fontsize=11)
a = ax[1]
for k, col in [("g", C["bp"]), ("r", C["g"]), ("i", C["rp"])]:
    s = sm[sm["filter"] == k]; base = s.mag_psf[s.yr < 2016.1]; base = np.average(base, weights=1 / s.e_mag_psf[s.yr < 2016.1] ** 2)
    a.errorbar(s.yr, s.mag_psf - base, s.e_mag_psf, fmt="s", ms=4.5, color=col, label=f"SkyMapper {k}", capsize=2)
a.invert_yaxis(); a.axhline(0, color="#bbb", lw=.8); a.set_ylabel("Δmag (SkyMapper DR4)"); a.legend(ncol=3, frameon=False, loc="lower left")
a = ax[2]
a.errorbar(c.yr, c.r2, c.s2, fmt="x", color=C["ctl"], ms=5, lw=.8, label="comparison star 15″ away, W2")
a.errorbar(t.yr, t.r1, t.s1, fmt="o", color=C["w1"], ms=5, capsize=2, label="W1 (3.4 µm)")
a.errorbar(t.yr, t.r2, t.s2, fmt="o", color=C["w2"], ms=5, capsize=2, label="W2 (4.6 µm)")
a.axhline(1, color="#bbb", lw=.8); a.set_ylabel("NEOWISE flux / pre-2016 mean"); a.set_xlabel("Year"); a.legend(frameon=False, loc="upper left", ncol=3, fontsize=9)
for a in ax:
    a.axvline(2016.187, color="#888", ls=":", lw=1); a.spines[["top", "right"]].set_visible(False)
ax[0].set_xlim(2013.7, 2024.8)
fig.savefig("out/d5415.png", dpi=130, bbox_inches="tight")
# температура и светимость пыли
p = ~(t.yr < 2016.1); x1, x2 = t.r1[p].mean() - 1, t.r2[p].mean() - 1
print("избыток W1 %.3f±%.3f  W2 %.3f±%.3f" % (x1, t.r1[p].std() / np.sqrt(p.sum()), x2, t.r2[p].std() / np.sqrt(p.sum())))
B = lambda lam, T: 1 / lam ** 3 / (np.exp(14388 / lam / T) - 1)
Ts = 5150; rat = x2 / x1 * B(4.6, Ts) / B(3.4, Ts)
Tg = np.arange(400, 2000, 5.); Td = Tg[np.argmin(abs(B(4.6, Tg) / B(3.4, Tg) - rat))]
frac = x2 * B(4.6, Ts) / B(4.6, Td) * (Td / Ts) ** 4
print("T пыли ≈ %d K, L_пыли/L* ≈ %.3f" % (Td, frac))
