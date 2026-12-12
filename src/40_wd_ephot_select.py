"""Отбор плавных потускнений среди белых карликов по кривым из data/wd_ephot (те же критерии, что по vari_summary).
  python3 src/40_wd_ephot_select.py  -> data/wd_ephot_stats.csv, data/wd_ephot_cands.csv"""
import glob, numpy as np, pandas as pd
d = pd.concat([pd.read_parquet(f) for f in glob.glob("data/wd_ephot/*.parquet")], ignore_index=True)
d = d[np.isfinite(d.g_mag) & (d.g_flux_over_error > 10)]
d = d[(d.g_obs_time < 1953) | (d.g_obs_time > 1959)]   # сбой 2015,35: 30–60 % измерений всех звёзд занижены
rows = []
for sid, g in d.groupby("source_id"):
    g = g.sort_values("g_obs_time"); m = g.g_mag.values; n = len(m)
    if n < 30: continue
    med = np.median(m); sig = 1.4826 * np.median(np.abs(m - med)); sd = m.std()
    # отбрасываем одиночные выбросы: «провал» считаем по медиане трёх соседних точек
    r3 = pd.Series(m).rolling(3, center=True, min_periods=2).median().values
    rows.append(dict(source_id=sid, n=n, dur=g.g_obs_time.max() - g.g_obs_time.min(), med=med, sig=sig, sd=sd,
                     abbe=np.sum(np.diff(m) ** 2) / (2 * (n - 1) * sd ** 2) if sd > 0 else np.nan,
                     skew=np.mean((m - med) ** 3) / sd ** 3 if sd > 0 else np.nan,
                     dip=m.max() - med, bri=med - m.min(), dip3=np.nanmax(r3) - med, bri3=med - np.nanmin(r3),
                     t_dip=g.g_obs_time.values[np.nanargmax(r3)]))
s = pd.DataFrame(rows)
w = pd.read_csv("data/wd_200pc.csv"); s = s.merge(w, on="source_id", how="left")
s.to_csv("data/wd_ephot_stats.csv", index=False)
c = s[(s.n >= 40) & (s.abbe < 0.7) & (s["skew"] > 1) & (s.dip > 0.04) & (s.dip > 6 * s.sig) & (s.bri < 5 * s.sig + 0.01)]
c = c.assign(year=2010 + c.t_dip / 365.25).sort_values("abbe")
c.to_csv("data/wd_ephot_cands.csv", index=False)
print(len(s), "объектов со статистикой;", len(c), "кандидатов")
pd.set_option("display.width", 250)
print(c[["source_id", "n", "abbe", "skew", "dip", "dip3", "sig", "year", "phot_g_mean_mag", "ra", "dec"]].to_string(index=False))
