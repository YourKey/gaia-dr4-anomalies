"""График многолетнего затмения красного карлика Gaia DR4 2241990009599974656.

Три независимых источника: Gaia DR4 (G), наземный обзор ZTF (полосы g, r, i)
и инфракрасный спутник NEOWISE (W1, 3,4 мкм). Всё приведено к уровню 2015–2018 годов.
Вход: data/smooth_lightcurves.parquet, data/ztf_<id>.csv, data/neowise_<id>.csv
Выход: figures/fading_dwarf.png
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

SID = 2241990009599974656
import io, os, requests
RA, DEC = 292.02670, 63.27972
lc = pd.read_parquet("data/main_lc.parquet")  # готовит src/28_ephot_local.py
if not os.path.exists(f"data/ztf_{SID}.csv"):
    r = requests.get("https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves",
                     params={"POS": f"CIRCLE {RA} {DEC} 0.0006", "FORMAT": "csv", "BAD_CATFLAGS_MASK": 32768}, timeout=300)
    t = pd.read_csv(io.StringIO(r.text)); t["yr"] = 2000 + (t.mjd - 51544.5) / 365.25
    t.to_csv(f"data/ztf_{SID}.csv", index=False)
if not os.path.exists(f"data/neowise_{SID}.csv"):
    q = (f"SELECT ra,dec,mjd,w1mpro,w1sigmpro,w2mpro,w2sigmpro FROM neowiser_p1bs_psd "
         f"WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{RA},{DEC},0.0012))=1")
    r = requests.post("https://irsa.ipac.caltech.edu/TAP/sync", data={"QUERY": q, "FORMAT": "csv"}, timeout=600)
    t = pd.read_csv(io.StringIO(r.text)); t["yr"] = 2000 + (t.mjd - 51544.5) / 365.25
    t.to_csv(f"data/neowise_{SID}.csv", index=False)
g = lc[lc.source_id == SID].sort_values("g_obs_time")
g = g.assign(yr=2010 + g.g_obs_time / 365.25)
z = pd.read_csv(f"data/ztf_{SID}.csv")
w = pd.read_csv(f"data/neowise_{SID}.csv")

fig, ax = plt.subplots(figsize=(10, 4.6))
base = g.g_mag[g.yr < 2018].median()
ax.plot(g.yr, g.g_mag - base, "o", color="#257de0", ms=3.5, label="Gaia G")
series = (("zg", "#00b894", "ZTF g"), ("zr", "#f47230", "ZTF r"), ("zi", "#f2a600", "ZTF i"))
for code, col, name in series:
    s = z[z.filtercode == code].copy()
    s["bin"] = (s.yr * 12).round() / 12  # медиана по месяцам
    m = s.groupby("bin").mag.agg(["median", "size"])
    m = m[m["size"] >= 3]
    first = m["median"].iloc[:3].min()
    # привязка: в начале 2018 года Gaia уже показывает небольшое ослабление
    off = np.interp(m.index[0], g.yr, g.g_mag - base)
    ax.plot(m.index, m["median"] - first + off, "-", color=col, lw=2, label=name)
ps = pd.read_csv("data/dwarf_ps1.csv")  # Pan-STARRS DR2, отдельные измерения 2009-2014
for f, col in (("r", "#f47230"), ("i", "#f2a600"), ("g", "#00b894")):
    q = ps[ps.f == f]
    ax.plot(q.year, q.mag - q.mag.median(), "D", color=col, ms=3, alpha=0.75, mec="none",
            label="Pan-STARRS (g, r, i)" if f == "r" else None)
w["bin"] = (w.yr * 2).round() / 2
wm = w[w.w1mpro.notna()].groupby("bin").w1mpro.median()
ax.plot(wm.index, wm - wm[(wm.index >= 2015) & (wm.index < 2018)].median(), "s-", color="#8a8a8a", ms=4, lw=1.2,
        label="NEOWISE, 3.4 µm")
ax.invert_yaxis()
ax.axhline(0, color="#c2c2c2", lw=0.8)
ax.set_xlabel("year")
ax.set_ylabel("dimming, mag")
ax.set_title("M dwarf Gaia DR4 2241990009599974656: five flat years, then an eight-year eclipse", fontsize=10)
ax.legend(fontsize=8, frameon=False, loc="lower left")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig("figures/fading_dwarf.png", dpi=130)
print(g[["yr", "g_mag", "bp_mag", "rp_mag"]].iloc[::8].round(3).to_string())
